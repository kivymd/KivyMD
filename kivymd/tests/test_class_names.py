"""
Test that an application can have its own classes with common names, such as
`BaseScreen`.

If KivyMD has a class with the same name, KV creates the class of KivyMD, and
the rule of the application is applied to all classes of KivyMD that inherit
from it.

The application is stopped automatically after successful verification.
"""

from kivy.clock import Clock
from kivy.lang import Builder

from kivymd.app import MDApp
from kivymd.uix.dialog import MDDialog
from kivymd.uix.screen import MDScreen
from kivymd.uix.screenmanager import MDScreenManager
from kivymd.uix.selectioncontrol import MDSwitch

KV = """
<BaseDialog, BaseScreen, BaseScreenManager, BaseSwitch>
    disabled: True
"""


class BaseDialog(MDDialog):
    pass


class BaseScreen(MDScreen):
    pass


class BaseScreenManager(MDScreenManager):
    pass


class BaseSwitch(MDSwitch):
    pass


class TestClassNames(MDApp):
    def build(self):
        Builder.load_string(KV)
        return MDScreen()

    def on_start(self):
        Clock.schedule_once(self.check_classes)

    def check_classes(self, *args):
        for app_class, kivymd_class in (
            (BaseDialog, MDDialog),
            (BaseScreen, MDScreen),
            (BaseScreenManager, MDScreenManager),
            (BaseSwitch, MDSwitch),
        ):
            # KV creates the class of the application.
            widget = Builder.load_string(f"{app_class.__name__}:")
            assert isinstance(widget, kivymd_class)
            # The rule isn't applied to the class of KivyMD.
            assert app_class().disabled
            assert not kivymd_class().disabled

        self.stop()


if __name__ == "__main__":
    TestClassNames().run()
