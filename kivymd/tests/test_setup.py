import importlib.util
import shutil
import tempfile
from pathlib import Path


def test_glob_paths():
    with tempfile.TemporaryDirectory() as directory:
        # The path to the source code also contains a `kivymd` folder.
        source = Path(directory) / "kivymd" / "source"
        label = source / "kivymd" / "uix" / "label"
        label.mkdir(parents=True)
        (label / "label.kv").touch()
        (source / "kivymd" / "_version.py").touch()
        shutil.copy(Path(__file__).parents[2] / "setup.py", source)

        spec = importlib.util.spec_from_file_location(
            "setup", source / "setup.py"
        )
        setup = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(setup)

        assert setup.glob_paths(".kv") == ["uix/label/label.kv"]


if __name__ == "__main__":
    test_glob_paths()
