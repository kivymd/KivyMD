Unreleased
----------

    See on GitHub: `branch master <https://github.com/kivymd/KivyMD/tree/master>`_ | `compare 2.0.0/master <https://github.com/kivymd/KivyMD/compare/2.0.0...master>`_

    .. code-block:: bash

       pip install https://github.com/kivymd/KivyMD/archive/master.zip

### Issues closed

- [`#1891`](https://github.com/kivymd/KivyMD/issues/1891) — `fix(behaviors): resolve magic behavior effects on touch and MDIconButton`
- [`#1917`](https://github.com/kivymd/KivyMD/issues/1917) — `factory_registers.py` misses several iOS widgets (`IOSMetaballContainer`, `IOSTabBar*`, `IOSWheelPicker*`)
- [`#1916`](https://github.com/kivymd/KivyMD/issues/1916) — `IOSMetaballContainer`: while merged, the merged button does not follow the container when it moves (e.g. a window height change)
- [`#1915`](https://github.com/kivymd/KivyMD/issues/1915) — `IOSMetaballContainer`: removed from its parent and added back, the metaball loop never restarts (show/hide, `TabbedPanel` tab switch)
- [`#1911`](https://github.com/kivymd/KivyMD/issues/1911) — `IOSGlassBehavior` doesn't work outside of a screen
- [`#1910`](https://github.com/kivymd/KivyMD/issues/1910) — `IOSTabBarItem` never fires `on_release` when its indicator is dragged across tabs
- [`#1909`](https://github.com/kivymd/KivyMD/issues/1909) — Running `ios_dialog.py` example app freezes the UI
- [`#1900`](https://github.com/kivymd/KivyMD/issues/1900) — `MDIconButton` tap crashes with SIGSEGV (addr `0x40`) on Samsung A20s / Adreno 506 GL driver
- [`#1898`](https://github.com/kivymd/KivyMD/issues/1898) — An overlayer color when using `MDDropdownMenu`
- [`#1896`](https://github.com/kivymd/KivyMD/issues/1896) — `disabled_text_color` on `MDLabel`
- [`#1894`](https://github.com/kivymd/KivyMD/issues/1894) — [BUG] `MDSnackbar` throws `Exception: FBO Initialization failed: Incomplete attachment (36054)` during dynamic creation
- [`#1880`](https://github.com/kivymd/KivyMD/issues/1880) — Persistent shadow with `MDButton` filled style
- [`#1862`](https://github.com/kivymd/KivyMD/issues/1862) — `MDExLinearProgressIndicator` raises `KeyError: 'origin'` in declarative Python style
- [`#1857`](https://github.com/kivymd/KivyMD/issues/1857) — Persistent soft shadow on `MDButton` in tonal style
- [`#1853`](https://github.com/kivymd/KivyMD/issues/1853) — `MDTextField` hint and helper text doesn't update correctly while field is focused
- [`#1852`](https://github.com/kivymd/KivyMD/issues/1852) — `MDTextField` breaks `MDTextFieldHintText` and `MDTextFieldHelperText` if `on_focus` is added to its class
- [`#1848`](https://github.com/kivymd/KivyMD/issues/1848) — `MDFabBottomAppBarButton` does not appear correctly in Declarative Python Style

### New features

- [`PR #1893`](https://github.com/kivymd/KivyMD/pull/1893) — Integrate `MaterialShape` support to `FitImage` widget
- [`#1871`](https://github.com/kivymd/KivyMD/issues/1871) — Autodetect dark/light mode in Android and switch theme accordingly
- Add new [`MDCarousel`](https://kivymd.readthedocs.io/en/latest/components/carousel/) component
- Add new [`MDSearchBar`](https://kivymd.readthedocs.io/en/latest/components/search/) component
- Add new [`TiltCard`](https://kivymd.readthedocs.io/en/latest/components/tilt-card/) components:
  - `TiltBackgroundImage`
  - `TiltForegroundImage`
  - `TiltParallaxCard`
  - `TiltCard`
  - `TiltTextContainer`
- Add new iOS behavior classes:
  - `IOSBackgroundColorBehavior`
  - `IOSButtonBehavior`
  - `IOSLiquidDropdownBehavior`
  - `IOSLiquidDropdownContainer`
  - `IOSBaseGlassBehavior`
  - `IOSGlassBehavior`
  - `IOSNativeBehavior`
  - `IOSStretchBehavior`
- Add new iOS UI components:
  - **Dialog:**
    - `IOSDialog`
    - `IOSDialogButton`
    - `IOSDialogButtonText`
    - `IOSDialogTitle`
    - `IOSDialogMessage`
    - `IOSDialogContentContainer`
    - `IOSDialogButtonContainer`
  - **Buttons:**
      - `IOSIconButton`
      - `IOSButtonText`
      - `IOSButton`
  - **Dropdown menu:**
      - `IOSDropdownMenu`
  - **Wheel picker:**
      - `IOSWheelPicker`
      - `IOSWheelPickerLabel`
      - `IOSWheelPickerUnitLabel`
  - **Controls:**
      - `IOSSwitch`
      - `IOSSlider`
  - **Tab bar:**
      - `IOSTabBarButton`
      - `IOSTabBarLayout`
      - `IOSTabBarItem`
      - `IOSTabBarItemIcon`
      - `IOSTabBarItemText`
      - `IOSTabBarIndicator`
      - `IOSTabBarHorizontal`
      - `IOSTabBarVertical`
  - **Text field:**
      - `IOSTextField`
      - `IOSTextFieldLeadingIcon`
      - `IOSTextFieldTrailingIcon`
  - **Layouts/containers:**
      - `IOSAnchorLayout`
      - `IOSBoxLayout`
      - and other container widgets
