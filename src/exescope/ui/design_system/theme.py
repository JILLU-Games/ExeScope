"""Application theme generation and system appearance integration."""

from PySide6.QtCore import QSettings, Qt
from PySide6.QtGui import QColor, QPalette
from PySide6.QtWidgets import QApplication

from exescope.ui.design_system import tokens


def build_stylesheet(theme_name: str = tokens.THEME_MODE_DEFAULT) -> str:
    colors = tokens.THEMES[theme_name]
    return f"""
        * {{
            font-family: "{tokens.FONT_FAMILY}";
            font-size: {tokens.FONT_SIZE_BODY}pt;
            color: {colors["text"]};
        }}
        QMainWindow, QWidget#AppShell, QWidget#AnalyzePage {{
            background: {colors["window"]};
        }}
        QFrame#AppFrame {{
            background: {colors["window"]};
            border: {tokens.BORDER_WIDTH}px solid {colors["border"]};
        }}
        QWidget#TopBar {{
            background: {colors["topbar"]};
        }}
        QFrame#TopBarDivider {{
            background: {colors["border"]};
            border: 0;
        }}
        QWidget#Sidebar {{
            background: {colors["sidebar"]};
        }}
        QSplitter#MainSplitter::handle:horizontal {{
            width: {tokens.SPLITTER_HANDLE_WIDTH}px;
            background: {colors["window"]};
            border-left: {tokens.BORDER_WIDTH}px solid {colors["border"]};
        }}
        QSplitter#MainSplitter::handle:horizontal:hover {{
            background: {colors["window"]};
            border-left: {tokens.BORDER_WIDTH}px solid {colors["accent"]};
        }}
        QSplitter#AnalyzeWorkspaceSplitter::handle:vertical {{
            height: {tokens.WORKSPACE_SPLITTER_HANDLE_SIZE}px;
            background: transparent;
            border-top: {tokens.BORDER_WIDTH}px solid {colors["border"]};
        }}
        QSplitter#AnalyzeWorkspaceSplitter::handle:vertical:hover {{
            border-top-color: {colors["accent"]};
        }}
        QLabel#Breadcrumb {{
            color: {colors["text_muted"]};
            font-size: {tokens.FONT_SIZE_SMALL}pt;
            font-weight: {tokens.FONT_WEIGHT_STRONG};
        }}
        QPushButton#MinimizeButton, QPushButton#MaximizeButton, QPushButton#CloseButton {{
            min-width: {tokens.WINDOW_CONTROL_WIDTH}px;
            max-width: {tokens.WINDOW_CONTROL_WIDTH}px;
            min-height: {tokens.TOPBAR_HEIGHT}px;
            max-height: {tokens.TOPBAR_HEIGHT}px;
            padding: 0;
            color: {colors["text_muted"]};
            background: transparent;
            border: 0;
            border-radius: {tokens.RADIUS_CONTROL}px;
            font-weight: {tokens.FONT_WEIGHT_STRONG};
        }}
        QPushButton#MinimizeButton:hover, QPushButton#MaximizeButton:hover, QPushButton#CloseButton:hover {{
            color: {colors["text"]};
            background: {colors["raised"]};
        }}
        QPushButton#CloseButton:hover {{
            color: {colors["error"]};
            background: {colors["raised"]};
        }}
        QLabel#SidebarCaption, QLabel#PageDescription, QLabel#FieldLabel {{
            color: {colors["text_muted"]};
            font-size: {tokens.FONT_SIZE_SMALL}pt;
        }}
        QLabel#SectionCardTitle {{
            font-size: {tokens.FONT_SIZE_SECTION}pt;
            font-weight: {tokens.FONT_WEIGHT_TITLE};
        }}
        QFrame#SectionCard {{
            background: {colors["surface"]};
            border: {tokens.BORDER_WIDTH}px solid {colors["border"]};
            border-radius: {tokens.RADIUS_CARD}px;
        }}
        QFrame#WorkspacePanel {{
            color: {colors["text"]};
            background: {colors["surface"]};
            border: {tokens.BORDER_WIDTH}px solid {colors["border"]};
            border-radius: {tokens.RADIUS_CONTROL}px;
        }}
        QFrame#WorkspaceTabHeader {{
            background: {colors["raised"]};
            border: 0;
            border-bottom: {tokens.BORDER_WIDTH}px solid {colors["border"]};
            border-top-left-radius: {tokens.RADIUS_CONTROL}px;
            border-top-right-radius: {tokens.RADIUS_CONTROL}px;
        }}
        QToolButton#WorkspaceTabButton {{
            min-height: {tokens.CONTROL_HEIGHT}px;
            padding: 0 {tokens.SPACE_MD}px;
            color: {colors["text_muted"]};
            background: transparent;
            border: 0;
            border-bottom: {tokens.BORDER_WIDTH}px solid transparent;
        }}
        QToolButton#WorkspaceTabButton:hover {{
            color: {colors["text"]};
            background: {colors["sidebar_hover"]};
        }}
        QToolButton#WorkspaceTabButton:checked {{
            color: {colors["text"]};
            background: {colors["surface"]};
            border-bottom: {tokens.BORDER_WIDTH}px solid {colors["accent"]};
        }}
        QStackedWidget#WorkspaceContent {{
            background: {colors["surface"]};
            border: 0;
        }}
        QLabel#FileDetailsEmpty {{
            color: {colors["text_muted"]};
        }}
        QLabel#FileDetailValue {{
            color: {colors["text"]};
        }}
        QPlainTextEdit#SessionActivity {{
            color: {colors["text_muted"]};
            background: {colors["surface"]};
            border: 0;
            padding: {tokens.SPACE_SM}px;
            selection-background-color: {colors["sidebar_selected"]};
        }}
        QPushButton#PrimaryButton {{
            min-height: {tokens.CONTROL_HEIGHT}px;
            max-height: {tokens.CONTROL_HEIGHT}px;
            padding: 0 {tokens.SPACE_MD}px;
            color: {colors["on_primary"]};
            background: {colors["primary"]};
            border: {tokens.BORDER_WIDTH}px solid {colors["primary"]};
            border-radius: {tokens.RADIUS_CONTROL}px;
            font-weight: {tokens.FONT_WEIGHT_STRONG};
        }}
        QPushButton#PrimaryButton:hover {{
            background: {colors["primary_hover"]};
            border-color: {colors["primary_hover"]};
        }}
        QPushButton#PrimaryButton:pressed {{
            background: {colors["primary_pressed"]};
            border-color: {colors["primary_pressed"]};
        }}
        QPushButton#NavigationButton {{
            min-height: {tokens.CONTROL_HEIGHT}px;
            max-height: {tokens.CONTROL_HEIGHT}px;
            padding: 0 {tokens.SPACE_SM}px;
            color: {colors["sidebar_muted"]};
            background: transparent;
            border: {tokens.BORDER_WIDTH}px solid transparent;
            border-left: {tokens.NAVIGATION_INDICATOR_WIDTH}px solid transparent;
            border-radius: {tokens.RADIUS_CONTROL}px;
            text-align: left;
        }}
        QPushButton#NavigationButton:hover {{
            background: {colors["sidebar_hover"]};
            color: {colors["sidebar_text"]};
        }}
        QPushButton#NavigationButton:checked {{
            background: {colors["sidebar_selected"]};
            color: {colors["sidebar_text"]};
            border: {tokens.BORDER_WIDTH}px solid {colors["border"]};
            border-left: {tokens.NAVIGATION_INDICATOR_WIDTH}px solid {colors["accent"]};
            font-weight: {tokens.FONT_WEIGHT_STRONG};
        }}
        QLineEdit {{
            min-height: {tokens.CONTROL_HEIGHT}px;
            max-height: {tokens.CONTROL_HEIGHT}px;
            padding: 0 {tokens.SPACE_SM}px;
            color: {colors["text"]};
            background: {colors["surface"]};
            border: {tokens.BORDER_WIDTH}px solid {colors["border"]};
            border-radius: {tokens.RADIUS_CONTROL}px;
            selection-background-color: {colors["accent"]};
        }}
        QComboBox {{
            min-height: {tokens.CONTROL_HEIGHT}px;
            max-height: {tokens.CONTROL_HEIGHT}px;
            padding: 0 {tokens.DROPDOWN_ARROW_WIDTH}px 0 {tokens.SPACE_SM}px;
            color: {colors["text"]};
            background: {colors["raised"]};
            border: {tokens.BORDER_WIDTH}px solid {colors["border"]};
            border-radius: {tokens.RADIUS_CONTROL}px;
            selection-background-color: {colors["sidebar_selected"]};
        }}
        QComboBox:hover {{
            border-color: {colors["text_muted"]};
        }}
        QComboBox:focus {{
            border: {tokens.BORDER_WIDTH}px solid {colors["accent"]};
        }}
        QComboBox::drop-down {{
            subcontrol-origin: padding;
            subcontrol-position: top right;
            width: {tokens.DROPDOWN_ARROW_WIDTH}px;
            border: 0;
            border-left: {tokens.BORDER_WIDTH}px solid {colors["border"]};
        }}
        QComboBox::down-arrow {{
            image: none;
            width: 0;
            height: 0;
            border: 0;
        }}
        QComboBox#ThemeSelector {{
            color: {colors["sidebar_text"]};
            background: {colors["sidebar_hover"]};
            border-color: {colors["sidebar_hover"]};
        }}
        QComboBox#ThemeSelector:hover {{
            background: {colors["sidebar_selected"]};
            border-color: {colors["sidebar_muted"]};
        }}
        QComboBox#ThemeSelector:focus {{
            border-color: {colors["accent"]};
        }}
        QComboBox#ThemeSelector::drop-down {{
            border-left-color: {colors["sidebar_muted"]};
        }}
        QComboBox QAbstractItemView {{
            color: {colors["text_muted"]};
            background: {colors["surface"]};
            border: {tokens.BORDER_WIDTH}px solid {colors["border"]};
            border-radius: {tokens.RADIUS_CONTROL}px;
            padding: {tokens.SPACE_XS}px;
            outline: 0;
        }}
        QComboBox QAbstractItemView::item {{
            min-height: {tokens.DROPDOWN_ITEM_HEIGHT}px;
            max-height: {tokens.DROPDOWN_ITEM_HEIGHT}px;
            padding: 0 {tokens.SPACE_LG}px;
            color: {colors["text_muted"]};
            background: transparent;
            border-radius: {tokens.RADIUS_CONTROL}px;
        }}
        QComboBox QAbstractItemView::item:hover {{
            color: {colors["text"]};
            background: {colors["sidebar_hover"]};
        }}
        QComboBox QAbstractItemView::item:selected {{
            color: {colors["text"]};
            selection-background-color: {colors["sidebar_selected"]};
            background: {colors["sidebar_selected"]};
        }}
        QFrame#DropdownPopup {{
            color: {colors["text_muted"]};
            background: {colors["surface"]};
            border: {tokens.BORDER_WIDTH}px solid {colors["border"]};
            border-radius: {tokens.RADIUS_CONTROL}px;
        }}
        QListWidget#DropdownPopupList {{
            color: {colors["text_muted"]};
            background: transparent;
            border: 0;
            padding: 0;
            outline: 0;
        }}
        QListWidget#DropdownPopupList::item {{
            min-height: {tokens.DROPDOWN_ITEM_HEIGHT}px;
            max-height: {tokens.DROPDOWN_ITEM_HEIGHT}px;
            padding: 0 {tokens.SPACE_LG}px;
            color: {colors["text_muted"]};
            background: transparent;
            border-radius: {tokens.RADIUS_CONTROL}px;
        }}
        QListWidget#DropdownPopupList::item:hover {{
            color: {colors["text"]};
            background: {colors["sidebar_hover"]};
        }}
        QListWidget#DropdownPopupList::item:selected {{
            color: {colors["text"]};
            background: {colors["sidebar_hover"]};
        }}
        QMenu {{
            color: {colors["text_muted"]};
            background: {colors["surface"]};
            border: {tokens.BORDER_WIDTH}px solid {colors["border"]};
            border-radius: {tokens.RADIUS_CONTROL}px;
            padding: {tokens.SPACE_XS}px 0;
        }}
        QMenu::item {{
            min-height: {tokens.DROPDOWN_ITEM_HEIGHT}px;
            max-height: {tokens.DROPDOWN_ITEM_HEIGHT}px;
            padding: 0 {tokens.SPACE_LG}px;
            color: {colors["text_muted"]};
            background: transparent;
        }}
        QMenu::item:selected {{
            color: {colors["text"]};
            background: {colors["sidebar_hover"]};
        }}
        QMenu::item:checked, QMenu::item:checked:selected {{
            color: {colors["text"]};
            background: {colors["sidebar_selected"]};
        }}
        QMenu::item:disabled {{
            color: {colors["text_muted"]};
        }}
        QMenu::separator {{
            height: 0;
            margin: {tokens.SPACE_XS}px {tokens.SPACE_LG}px;
            border-top: {tokens.BORDER_WIDTH}px solid {colors["border"]};
        }}
        QStatusBar {{
            color: {colors["text_muted"]};
            background: {colors["surface"]};
            border-top: {tokens.BORDER_WIDTH}px solid {colors["border"]};
        }}
    """


def build_palette(theme_name: str) -> QPalette:
    colors = tokens.THEMES[theme_name]
    palette = QPalette()
    role_colors = {
        QPalette.ColorRole.Window: colors["window"],
        QPalette.ColorRole.WindowText: colors["text"],
        QPalette.ColorRole.Base: colors["surface"],
        QPalette.ColorRole.AlternateBase: colors["raised"],
        QPalette.ColorRole.Text: colors["text"],
        QPalette.ColorRole.Button: colors["raised"],
        QPalette.ColorRole.ButtonText: colors["text"],
        QPalette.ColorRole.Highlight: colors["accent"],
        QPalette.ColorRole.HighlightedText: colors["on_accent"],
        QPalette.ColorRole.ToolTipBase: colors["surface"],
        QPalette.ColorRole.ToolTipText: colors["text"],
        QPalette.ColorRole.PlaceholderText: colors["text_muted"],
    }
    for role, color in role_colors.items():
        palette.setColor(role, QColor(color))
    return palette


class ThemeManager:
    MODES = ("dark", "light", "system")

    def __init__(
        self,
        application: QApplication,
        settings: QSettings | None = None,
    ) -> None:
        self._application = application
        self._settings = settings or QSettings()
        stored_mode = self._settings.value("ui/theme_mode", tokens.THEME_MODE_DEFAULT)
        self._mode = stored_mode if stored_mode in self.MODES else tokens.THEME_MODE_DEFAULT
        self._system_scheme = self._application.styleHints().colorScheme()
        self._application.styleHints().colorSchemeChanged.connect(self._on_system_scheme_changed)
        self.apply()

    @property
    def mode(self) -> str:
        return self._mode

    @property
    def theme_mode(self) -> str:
        return self._mode

    @theme_mode.setter
    def theme_mode(self, mode: str) -> None:
        self.set_mode(mode)

    @property
    def effective_theme(self) -> str:
        if self._mode != "system":
            return self._mode
        if self._system_scheme == Qt.ColorScheme.Light:
            return "light"
        return "dark"

    def set_mode(self, mode: str) -> None:
        if mode not in self.MODES:
            raise ValueError(f"Unsupported theme mode: {mode}")
        self._mode = mode
        self._settings.setValue("ui/theme_mode", mode)
        self.apply()

    def apply(self) -> None:
        theme_name = self.effective_theme
        self._application.setPalette(build_palette(theme_name))
        self._application.setStyleSheet(build_stylesheet(theme_name))

    def _on_system_scheme_changed(self, _scheme: Qt.ColorScheme) -> None:
        self._system_scheme = _scheme
        if self._mode == "system":
            self.apply()
