"""Launch the ExeScope desktop application."""

import sys

from PySide6.QtCore import QSettings
from PySide6.QtWidgets import QApplication

from exescope.ui.brand_assets import application_icon
from exescope.ui.design_system.theme import ThemeManager
from exescope.ui.main_window import MainWindow


def main() -> int:
    app = QApplication(sys.argv)
    app.setOrganizationName("ExeScope")
    app.setApplicationName("ExeScope")
    app.setWindowIcon(application_icon())
    app.setStyle("Fusion")
    theme_manager = ThemeManager(app, QSettings())
    window = MainWindow(theme_manager)
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
