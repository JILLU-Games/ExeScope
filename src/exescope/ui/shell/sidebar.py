"""Persistent application sidebar built from shared navigation components."""

from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget

from exescope.ui.components.buttons import NavigationButton
from exescope.ui.components.theme_selector import ThemeSelector
from exescope.ui.design_system.tokens import (
    SIDEBAR_MAX_WIDTH,
    SIDEBAR_MIN_WIDTH,
    SPACE_LG,
    SPACE_XS,
    SPACE_XL,
)
from exescope.ui.design_system.theme import ThemeManager


class Sidebar(QWidget):
    def __init__(self, theme_manager: ThemeManager, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("Sidebar")
        self.setMinimumWidth(SIDEBAR_MIN_WIDTH)
        self.setMaximumWidth(SIDEBAR_MAX_WIDTH)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(SPACE_LG, SPACE_XL, SPACE_LG, SPACE_LG)
        layout.setSpacing(SPACE_XS)

        analyze = NavigationButton("Analyze", self)
        analyze.setChecked(True)
        layout.addWidget(analyze)
        layout.addStretch(1)

        theme_label = QLabel("Theme", self)
        theme_label.setObjectName("SidebarCaption")
        layout.addWidget(theme_label)
        layout.addWidget(ThemeSelector(theme_manager, self))
