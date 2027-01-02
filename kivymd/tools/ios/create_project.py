"""
Script creates an iOS project with kivyforge
============================================

.. versionadded:: 2.0.1

.. seealso::

    `kivyforge <https://github.com/ElliotGarbus/kivyforge>`_

.. rubric:: Automatically set up a KivyMD project for iOS builds via kivyforge.

This utility prepares a project directory for building a KivyMD application on
iOS using `kivyforge`. It checks the macOS toolchain, installs `kivyforge` if
it is missing, builds `materialyoucolor` iOS wheels when needed, resolves
KivyMD from PyPI or a GitHub branch, generates `pyproject.toml` and a minimal
`src/main.py`, locks and builds the iOS project, and opens it in Xcode.

Project creation
----------------

Template command::

    kivymd.create_ios_project \\
        project_dir

Example command::

    kivymd.create_ios_project \\
        ~/Projects/MyiOSApp

This command will create a project in `~/Projects/MyiOSApp` using the default
`master` branch of KivyMD, Kivy `>=3.0.0.dev0,<4`, and a generated Bundle ID
(`com.example.myiosapp`).

.. note::
    iOS builds require macOS with full Xcode installed, Xcode Command Line
    Tools configured, the iOS SDK installed, and `git` available on `PATH`.
    If `kivyforge` is not installed yet, either `uv` or `pipx` must be
    available.

Specifying Kivy version
-----------------------

Use the `--kivy` option to set an exact Kivy version, a PEP 440 version
specifier, or a full dependency requirement in `pyproject.toml`:

Template command::

    kivymd.create_ios_project \\
        project_dir \\
        --kivy version_or_specifier

Example command (exact version)::

    kivymd.create_ios_project \\
        ~/Projects/MyiOSApp \\
        --kivy 3.0.0.dev0

Example command (version range)::

    kivymd.create_ios_project \\
        ~/Projects/MyiOSApp \\
        --kivy ">=3.0.0.dev0,<4"

If `--kivy` is omitted, `kivy>=3.0.0.dev0,<4` is written to
`[project].dependencies`. Plain version values (for example, `3.0.0.dev0`) are
automatically converted to `kivy==3.0.0.dev0`.

Specifying KivyMD version or branch
-----------------------------------

Use the `--kivymd` option to choose a KivyMD version published on PyPI or a
branch from the KivyMD GitHub repository:

Template command::

    kivymd.create_ios_project \\
        project_dir \\
        --kivymd version_or_branch

Example command (PyPI version)::

    kivymd.create_ios_project \\
        ~/Projects/MyiOSApp \\
        --kivymd 2.0.1

Example command (GitHub branch)::

    kivymd.create_ios_project \\
        ~/Projects/MyiOSApp \\
        --kivymd fix/kivy-3.0-migration

When a matching version exists on PyPI, it is added directly to
`pyproject.toml` and any stale local `src/kivymd` copy is removed. Otherwise,
the value is treated as a GitHub branch name: the repository is cloned or
updated in `~/Projects/Dev/ios-wheel-build/KivyMD` and `kivymd/` is copied
into `src/kivymd`.

Specifying a Bundle ID
----------------------

Template command::

    kivymd.create_ios_project \\
        project_dir \\
        --bundle-id com.yourcompany.myapp

Example command::

    kivymd.create_ios_project \\
        ~/Projects/MyiOSApp \\
        --kivymd master \\
        --bundle-id com.mycompany.myiosapp

If `--bundle-id` is omitted, the Bundle ID is generated automatically from the
project directory name using the `com.example` prefix.

Adding extra dependencies
-------------------------

Any positional arguments passed after `project_dir` are appended to
`[project].dependencies` in `pyproject.toml`:

Template command::

    kivymd.create_ios_project \\
        project_dir \\
        --kivymd version_or_branch \\
        extra_dep1 extra_dep2

Example command::

    kivymd.create_ios_project \\
        ~/Projects/MyiOSApp \\
        --kivymd master \\
        requests pillow

.. note::
    If `wheels/` does not contain a `materialyoucolor-*.whl` file, the script
    automatically clones `materialyoucolor-python` into
    `~/Projects/Dev/ios-wheel-build/` and builds iOS wheels for
    `arm64_iphoneos` and `arm64_iphonesimulator` using `cibuildwheel`.

Others command line arguments
=============================

Required Arguments
------------------

- project_dir
  - path to the project directory that will be created or updated

Optional arguments
------------------

- --kivy
  - Kivy version (for example, `3.0.0.dev0`), PEP 440 specifier (for example,
    `">=3.0.0.dev0,<4"` or `"==2.3.1"`), or full dependency string (for
    example, `"kivy>=3.0.0.dev0,<4"`). Defaults to `>=3.0.0.dev0,<4`

- --kivymd
  - KivyMD version from PyPI (for example, `1.2.0`) or a GitHub branch name
    (for example, `master` or `fix/kivy-3.0-migration`). Defaults to `master`

- --bundle-id
  - full iOS Bundle ID (for example, `com.yourcompany.myapp`). If not
    provided, it is generated as `com.example.<sanitized_project_name>`

- extra_deps
  - one or more additional Python packages to include in
    `[project].dependencies` in `pyproject.toml`

.. warning:: This command only supports macOS with full Xcode and the iOS SDK
    installed. Xcode Command Line Tools alone are not sufficient for building
    iOS applications.
"""

import argparse
import os
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from kivy.logger import Logger

KIVYMD_REPO_URL = "https://github.com/kivymd/KivyMD.git"
DEFAULT_KIVY_SPEC = ">=3.0.0.dev0,<4"
DEFAULT_KIVYMD_REF = "master"


def run(cmd, cwd=None, check=True):
    Logger.info(f"KivyMD: {' '.join(cmd)}")

    return subprocess.run(cmd, cwd=cwd, check=check)


def check_system_deps() -> None:
    """Check required macOS system tools for iOS builds."""

    if sys.platform != "darwin":
        Logger.error("KivyMD: iOS builds are only supported on macOS.")

        sys.exit(1)

    if not shutil.which("git"):
        Logger.error(
            "KivyMD: git not found. Install it via Homebrew or Xcode "
            "Command Line Tools."
        )

        sys.exit(1)

    clt = subprocess.run(
        ["xcode-select", "-p"],
        capture_output=True,
        text=True,
        check=False,
    )

    if clt.returncode != 0:
        Logger.error(
            "KivyMD: Xcode Command Line Tools not found. Run: xcode-select "
            "--install"
        )

        sys.exit(1)

    xcode = subprocess.run(
        ["xcodebuild", "-version"],
        capture_output=True,
        text=True,
        check=False,
    )

    if xcode.returncode != 0:
        Logger.error(
            "KivyMD: Full Xcode is not installed or not selected. "
            "Install Xcode from the App Store and run: "
            "sudo xcode-select -s /Applications/Xcode.app/Contents/Developer"
        )

        sys.exit(1)

    ios_sdk = subprocess.run(
        ["xcrun", "--sdk", "iphoneos", "--show-sdk-path"],
        capture_output=True,
        text=True,
        check=False,
    )

    if ios_sdk.returncode != 0:
        Logger.error(
            "KivyMD: iOS SDK not found. Open Xcode -> Settings -> Components "
            "and install the iOS platform."
        )

        sys.exit(1)

    Logger.info(
        f"KivyMD: System dependencies OK ({xcode.stdout.splitlines()[0]})"
    )


def ensure_kivyforge():
    if shutil.which("kivyforge"):
        try:
            out = subprocess.run(
                ["kivyforge", "--version"],
                capture_output=True,
                text=True,
                check=False,
            )
            version = out.stdout.strip() or out.stderr.strip() or "unknown"
        except Exception:
            version = "unknown"

        Logger.info(f"KivyMD: kivyforge version: {version}")

        return

    Logger.info("KivyMD: kivyforge not found, installing...")

    if shutil.which("uv"):
        run(["uv", "tool", "install", "kivyforge"])
        local_bin = Path.home() / ".local" / "bin"

        if local_bin.is_dir() and str(local_bin) not in os.environ.get(
            "PATH", ""
        ):
            os.environ["PATH"] = f"{local_bin}:{os.environ.get('PATH', '')}"
    elif shutil.which("pipx"):
        run(["pipx", "install", "kivyforge"])
    else:
        Logger.error("KivyMD: Neither uv nor pipx was found.")

        sys.exit(1)

    if not shutil.which("kivyforge"):
        Logger.error("KivyMD: kivyforge not found in PATH after installation.")

        sys.exit(1)

    Logger.info("KivyMD: kivyforge installed")


def make_bundle_id(project_name: str, org_prefix: str = "com.example") -> str:
    safe = re.sub(r"[^a-z0-9-]", "-", project_name.lower())
    safe = re.sub(r"-+", "-", safe).strip("-")

    return f"{org_prefix}.{safe or 'app'}"


def normalize_kivy_spec(raw: str) -> str:
    """Normalize a Kivy version or PEP 440 specifier into a dependency string."""

    spec = raw.strip()

    if not spec:
        return f"kivy{DEFAULT_KIVY_SPEC}"

    if re.match(r"^kivy(?:\[|\s*[<>=!~]|$)", spec, re.IGNORECASE):
        return spec

    if spec[0] in "<>=!~":
        return f"kivy{spec}"

    return f"kivy=={spec}"


def normalize_path(raw: str) -> Path:
    p = Path(os.path.expanduser(raw)).resolve()
    home = Path.home()
    parts = p.parts
    home_parts = home.parts

    if len(parts) > len(home_parts) and parts[: len(home_parts)] == home_parts:
        rest = parts[len(home_parts) :]

        if len(rest) >= 2 and rest[0] == "Users" and rest[1] == home.name:
            p = home.joinpath(*rest[2:])

    return p


def build_materialyoucolor_wheels(target_wheels_dir: Path) -> None:
    """Build iOS wheels for materialyoucolor using cibuildwheel."""

    build_dir = Path.home() / "Projects" / "Dev" / "ios-wheel-build"
    repo_dir = build_dir / "materialyoucolor-python"
    build_dir.mkdir(parents=True, exist_ok=True)

    if not repo_dir.exists():
        run(
            [
                "git",
                "clone",
                "--recurse-submodules",
                "https://github.com/T-Dynamos/materialyoucolor-python.git",
            ],
            cwd=build_dir,
        )

    venv_dir = repo_dir / "venv"

    if not venv_dir.exists():
        run([sys.executable, "-m", "venv", str(venv_dir)])

    venv_python = venv_dir / "bin" / "python"
    run(
        [
            str(venv_python),
            "-m",
            "pip",
            "install",
            "--upgrade",
            "pip",
            "cibuildwheel",
        ],
        cwd=repo_dir,
    )

    env = os.environ.copy()
    env["CIBW_PLATFORM"] = "ios"
    env["CIBW_ARCHS_IOS"] = "arm64_iphoneos arm64_iphonesimulator"
    env["CIBW_BUILD"] = "cp315-*"
    env["CIBW_ENVIRONMENT"] = "IPHONEOS_DEPLOYMENT_TARGET=16.0"

    wh_dir = repo_dir / "wheelhouse"
    wh_dir.mkdir(exist_ok=True)

    Logger.info("KivyMD: Building materialyoucolor for iOS via cibuildwheel...")

    subprocess.run(
        [str(venv_python), "-m", "cibuildwheel", "--output-dir", str(wh_dir)],
        cwd=repo_dir,
        env=env,
        check=True,
    )

    for whl in wh_dir.glob("*.whl"):
        dst = target_wheels_dir / whl.name

        if not dst.exists():
            shutil.copy2(whl, dst)
            Logger.info(f"KivyMD: Copied wheel: {whl.name}")


def is_pypi_version_available(version: str) -> bool:
    """Check whether the specified kivymd version is available on PyPI."""

    # Quick filter to avoid network calls for branch names like
    # "fix/kivy-3.0-migration".
    if not re.fullmatch(
        r"\d+(?:\.\d+)*(?:(?:a|b|rc)\d+)?(?:\.post\d+)?(?:\.dev\d+)?",
        version,
        re.IGNORECASE,
    ):
        return False

    encoded = urllib.parse.quote(version, safe="")
    url = f"https://pypi.org/pypi/kivymd/{encoded}/json"
    req = urllib.request.Request(url, method="HEAD")

    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status == 200
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return False

        # Fall back to GET in case the server does not support HEAD.
        try:
            with urllib.request.urlopen(url, timeout=10) as resp:
                return resp.status == 200
        except urllib.error.URLError:
            return False
    except urllib.error.URLError:
        return False


def extract_kivymd_version(root: Path) -> str | None:
    """Try to determine the KivyMD version from kivymd/__init__.py."""

    init_py = root / "kivymd" / "__init__.py"

    if init_py.exists():
        text = init_py.read_text(encoding="utf-8", errors="ignore")
        match = re.search(r"__version__\s*=\s*['\"]([^'\"]+)['\"]", text)

        if match:
            return match.group(1)

    pyproject = root / "pyproject.toml"

    if pyproject.exists():
        text = pyproject.read_text(encoding="utf-8", errors="ignore")
        match = re.search(
            r'^\s*version\s*=\s*["\']([^"\']+)["\']', text, re.MULTILINE
        )

        if match:
            return match.group(1)

    return None


def copy_kivymd_from_git(project_dir: Path, branch: str) -> str:
    """
    Clone/update the specified KivyMD branch and copy the package into src/.
    """

    src_root = Path.home() / "Projects" / "Dev" / "ios-wheel-build" / "KivyMD"
    src_root.parent.mkdir(parents=True, exist_ok=True)

    if not src_root.exists():
        Logger.info(f"KivyMD: Cloning KivyMD (branch {branch})...")
        run(
            [
                "git",
                "clone",
                "--branch",
                branch,
                KIVYMD_REPO_URL,
            ],
            cwd=src_root.parent,
        )
    else:
        Logger.info(f"KivyMD: Updating KivyMD from Git (branch {branch})...")
        run(["git", "fetch", "origin", branch], cwd=src_root)
        run(["git", "checkout", "-B", branch, "FETCH_HEAD"], cwd=src_root)

    src_pkg = src_root / "kivymd"
    dst_pkg = project_dir / "src" / "kivymd"

    if dst_pkg.exists():
        shutil.rmtree(dst_pkg)

    shutil.copytree(src_pkg, dst_pkg)

    Logger.info(f"KivyMD: KivyMD (branch {branch}) copied to {dst_pkg}")

    version = extract_kivymd_version(src_root)
    pkg_spec = f"kivymd=={version}" if version else "kivymd"

    Logger.info(f"KivyMD: Dependency in pyproject.toml: {pkg_spec}")

    return pkg_spec


def resolve_kivymd(project_dir: Path, kivymd_ref: str) -> str:
    """
    Resolve KivyMD source: PyPI (if the version is available) or Git branch.
    """

    Logger.info(f"KivyMD: Checking KivyMD: {kivymd_ref}")

    if is_pypi_version_available(kivymd_ref):
        Logger.info(
            f"KivyMD: Version {kivymd_ref} found on PyPI — "
            f"will be installed from PyPI"
        )

        dst_pkg = project_dir / "src" / "kivymd"

        if dst_pkg.exists():
            shutil.rmtree(dst_pkg)

            Logger.info(f"KivyMD: Removed local copy {dst_pkg}")

        return f"kivymd=={kivymd_ref}"

    Logger.info(f"KivyMD: Using Git branch: {kivymd_ref}")

    return copy_kivymd_from_git(project_dir, kivymd_ref)


def write_pyproject(
    project_dir: Path,
    project_name: str,
    bundle_id: str,
    extra_deps: list[str],
    wheels_has_files: bool,
    kivymd_spec: str,
    kivy_spec: str = f"kivy{DEFAULT_KIVY_SPEC}",
) -> None:
    """Generate pyproject.toml."""

    deps = [
        kivy_spec,
        "materialyoucolor>=3.0.3",
        "exceptiongroup",
        "asyncgui",
        "asynckivy",
        kivymd_spec,
        "materialshapes",
    ]
    deps.extend(extra_deps)
    deps_lines = "\n".join(f'    "{d}",' for d in deps)

    find_links_line = 'find_links = ["wheels"]\n' if wheels_has_files else ""
    content = f"""[project]
name = "{project_name}"
version = "0.1.0"
requires-python = ">=3.14"
dependencies = [
{deps_lines}
]

[tool.kivy]
app_dir = "src"
entry_point = "main"

[tool.kivy.ios]
schema_version = 1
bundle_id = "{bundle_id}"
extra_index_urls = [
    "https://elliotgarbus.github.io/kivy-mobile-wheels/simple/"
]
{find_links_line}
[tool.kivy.ios.python]
version = "3.15.0"
"""
    (project_dir / "pyproject.toml").write_text(content, encoding="utf-8")
    Logger.info("KivyMD: pyproject.toml created")


def write_main_py(project_dir: Path) -> None:
    main_py = project_dir / "src" / "main.py"

    if main_py.exists():
        Logger.info("KivyMD: src/main.py already exists, skipping")

        return

    main_py.write_text(
        """from kivymd.app import MDApp
from kivymd.uix.label import MDLabel


class TestKivyMDApp(MDApp):
    def build(self):
        return MDLabel(
            text="KivyMD",
            halign="center",
        )


if __name__ == "__main__":
    TestKivyMDApp().run()
""",
        encoding="utf-8",
    )

    Logger.info("KivyMD: src/main.py created (minimal KivyMD test app)")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Automatic KivyMD project setup for iOS builds via kivyforge."
    )

    parser.add_argument(
        "--bundle-id",
        default=None,
        help="Full iOS Bundle ID (e.g., com.yourcompany.myapp).",
    )
    parser.add_argument(
        "project_dir",
        help="Path to the project",
    )
    parser.add_argument(
        "--kivy",
        default=DEFAULT_KIVY_SPEC,
        help=(
            "Kivy version (e.g., 3.0.0.dev0), PEP 440 specifier "
            "(e.g., '>=3.0.0.dev0,<4' or '==2.3.1'), or full dependency string. "
            "Default: %(default)s"
        ),
    )
    parser.add_argument(
        "--kivymd",
        default=DEFAULT_KIVYMD_REF,
        help=(
            "KivyMD version from PyPI (e.g., 1.2.0) or GitHub branch "
            "(e.g., master or fix/kivy-3.0-migration). Default: %(default)s"
        ),
    )
    parser.add_argument(
        "extra_deps",
        nargs="*",
        help="Extra dependencies for pyproject.toml",
    )

    return parser.parse_args()


def main() -> None:
    args = parse_args()

    project_dir = normalize_path(args.project_dir)
    kivy_spec = normalize_kivy_spec(args.kivy)
    kivymd_ref = args.kivymd.strip()
    extra_deps = args.extra_deps

    project_name = project_dir.name
    bundle_id = args.bundle_id or make_bundle_id(project_name)

    Logger.info(f"KivyMD: Project path: {project_dir}")
    Logger.info(f"KivyMD: Project name: {project_name}")
    Logger.info(f"KivyMD: Bundle ID: {bundle_id}")
    Logger.info(f"KivyMD: Kivy specifier: {kivy_spec}")
    Logger.info(f"KivyMD: KivyMD (version/branch): {kivymd_ref}")
    Logger.info(
        f"KivyMD: Extra dependencies: "
        f"{', '.join(extra_deps) if extra_deps else '(none)'}"
    )

    check_system_deps()
    ensure_kivyforge()

    (project_dir / "src").mkdir(parents=True, exist_ok=True)
    wheels_dir = project_dir / "wheels"
    wheels_dir.mkdir(parents=True, exist_ok=True)

    # Build materialyoucolor wheel if missing.
    if not list(wheels_dir.glob("materialyoucolor-*.whl")):
        Logger.info(
            "KivyMD: No materialyoucolor wheel found in wheels/ — "
            "building via cibuildwheel..."
        )
        build_materialyoucolor_wheels(wheels_dir)

    # Resolve KivyMD from PyPI or Git.
    kivymd_spec = resolve_kivymd(project_dir, kivymd_ref)

    wheels_has_files = any(wheels_dir.glob("*.whl"))

    if not wheels_has_files:
        Logger.warning(
            "KivyMD: No .whl files in wheels/ — find_links will not be added"
        )

    write_pyproject(
        project_dir,
        project_name,
        bundle_id,
        extra_deps,
        wheels_has_files,
        kivymd_spec,
        kivy_spec,
    )
    write_main_py(project_dir)

    run(["kivyforge", "lock", "-p", "ios", "--update"], cwd=project_dir)
    run(["kivyforge", "build", "-p", "ios"], cwd=project_dir)

    # Automatically open the project in Xcode.
    Logger.info("KivyMD: Opening project in Xcode...")

    run(["kivyforge", "open", "-p", "ios"], cwd=project_dir)

    Logger.info("KivyMD: ==========================================")
    Logger.info("KivyMD: Done!")
    Logger.info("KivyMD: Next steps:")
    Logger.info("KivyMD:   In Xcode:")
    Logger.info("KivyMD:     - select a signing Team")
    Logger.info(f"KivyMD:     - confirm Bundle ID: {bundle_id}")
    Logger.info("KivyMD:     - choose a simulator or device and press Cmd+R")
    Logger.info("KivyMD:   Or run on the simulator from the terminal:")
    Logger.info(
        f"KivyMD:     cd {project_dir} && kivyforge run -p ios --simulator"
    )
    Logger.info("KivyMD: ==========================================")


if __name__ == "__main__":
    main()
