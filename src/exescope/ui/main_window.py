"""Main window for the ExeScope desktop application."""

from PySide6.QtCore import Qt
from exescope.ui.brand_assets import application_icon
from PySide6.QtWidgets import QFrame, QMainWindow, QVBoxLayout

from exescope.ui.design_system.tokens import (
    WINDOW_HEIGHT,
    WINDOW_MIN_HEIGHT,
    WINDOW_MIN_WIDTH,
    WINDOW_WIDTH,
)
from exescope.ui.design_system.theme import ThemeManager
from exescope.ui.shell.app_shell import AppShell


class MainWindow(QMainWindow):
    def __init__(self, theme_manager: ThemeManager) -> None:
        super().__init__()
        self.setObjectName("MainWindow")
        self.setWindowFlag(Qt.WindowType.FramelessWindowHint, True)
        self.setWindowTitle("ExeScope")
        self.setWindowIcon(application_icon())
        self.resize(WINDOW_WIDTH, WINDOW_HEIGHT)
        self.setMinimumSize(WINDOW_MIN_WIDTH, WINDOW_MIN_HEIGHT)

        app_frame = QFrame(self)
        app_frame.setObjectName("AppFrame")
        frame_layout = QVBoxLayout(app_frame)
        frame_layout.setContentsMargins(0, 0, 0, 0)
        frame_layout.setSpacing(0)
        frame_layout.addWidget(AppShell(theme_manager, app_frame))
        self.setCentralWidget(app_frame)
