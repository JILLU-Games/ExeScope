"""Shared application frame with a compact top bar, sidebar, and active page."""

from PySide6.QtCore import Qt
from PySide6.QtGui import QMouseEvent, QPainter, QPen, QPixmap
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSplitter,
    QVBoxLayout,
    QWidget,
)

from exescope.ui.design_system.tokens import (
    BORDER_WIDTH,
    SPACE_LG,
    SPACE_MD,
    SPACE_XL,
    APP_LOGO_SIZE,
    SIDEBAR_WIDTH,
    SPACE_SM,
    SPACE_XS,
    SPLITTER_HANDLE_WIDTH,
    TOPBAR_HEIGHT,
    WINDOW_CONTROL_SPACING,
    WINDOW_CONTROL_WIDTH,
    WINDOW_WIDTH,
)
from exescope.ui.design_system.theme import ThemeManager
from exescope.ui.brand_assets import brand_asset_path
from exescope.ui.pages.analyze_page import AnalyzePage
from exescope.ui.shell.sidebar import Sidebar


class WindowControlButton(QPushButton):
    def __init__(
        self,
        object_name: str,
        icon_kind: str,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self.setObjectName(object_name)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self._icon_kind = icon_kind
        self.set_icon_kind(icon_kind)

    @property
    def icon_kind(self) -> str:
        return self._icon_kind

    def set_icon_kind(self, icon_kind: str) -> None:
        self._icon_kind = icon_kind
        label = "Restore" if icon_kind == "restore" else "Maximize"
        if icon_kind == "minimize":
            label = "Minimize"
        elif icon_kind == "close":
            label = "Close"
        self.setToolTip(label)
        self.setAccessibleName(label)
        self.update()

    def paintEvent(self, event) -> None:
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(
            QPen(self.palette().color(self.foregroundRole()), 1.1)
        )
        center_x = self.width() / 2
        center_y = self.height() / 2

        if self._icon_kind == "minimize":
            painter.drawLine(center_x - 4, center_y + 3, center_x + 4, center_y + 3)
        elif self._icon_kind == "maximize":
            painter.drawRect(center_x - 4, center_y - 4, 8, 8)
        elif self._icon_kind == "restore":
            painter.drawRect(center_x - 2, center_y - 4, 6, 6)
            painter.drawRect(center_x - 4, center_y - 2, 6, 6)
        else:
            painter.drawLine(center_x - 3, center_y - 3, center_x + 3, center_y + 3)
            painter.drawLine(center_x + 3, center_y - 3, center_x - 3, center_y + 3)


class DraggableTopBar(QWidget):
    def __init__(self, parent_window: QWidget, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._parent_window = parent_window
        self._drag_offset = None

    def mousePressEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self._drag_offset = (
                event.globalPosition().toPoint()
                - self._parent_window.frameGeometry().topLeft()
            )
            event.accept()
            return
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event: QMouseEvent) -> None:
        if (
            self._drag_offset is not None
            and event.buttons() & Qt.MouseButton.LeftButton
        ):
            self._parent_window.move(
                event.globalPosition().toPoint() - self._drag_offset
            )
            event.accept()
            return
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self._drag_offset = None
        super().mouseReleaseEvent(event)


class AppShell(QWidget):
    def __init__(self, theme_manager: ThemeManager, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("AppShell")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        top_bar = DraggableTopBar(self.window(), self)
        top_bar.setObjectName("TopBar")
        top_bar.setFixedHeight(TOPBAR_HEIGHT)
        top_bar_layout = QHBoxLayout(top_bar)
        top_bar_layout.setContentsMargins(SPACE_LG, 0, 0, 0)
        top_bar_layout.setSpacing(SPACE_MD)

        app_logo = QLabel(top_bar)
        app_logo.setObjectName("AppLogo")
        app_logo.setAccessibleName("ExeScope")
        app_logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        app_logo.setFixedSize(APP_LOGO_SIZE, APP_LOGO_SIZE)
        app_logo.setPixmap(
            QPixmap(brand_asset_path("logo-24.png")).scaled(
                APP_LOGO_SIZE,
                APP_LOGO_SIZE,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )
        )
        top_bar_layout.addWidget(app_logo, 0, Qt.AlignmentFlag.AlignVCenter)

        breadcrumb = QLabel("Home > Analyze", top_bar)
        breadcrumb.setObjectName("Breadcrumb")
        top_bar_layout.addWidget(breadcrumb, 0, Qt.AlignmentFlag.AlignVCenter)
        top_bar_layout.addStretch(1)

        window_controls = QWidget(top_bar)
        window_controls.setObjectName("WindowControls")
        window_controls.setFixedHeight(TOPBAR_HEIGHT)
        controls_layout = QHBoxLayout(window_controls)
        controls_layout.setContentsMargins(0, 0, 0, 0)
        controls_layout.setSpacing(WINDOW_CONTROL_SPACING)

        minimize_button = WindowControlButton("MinimizeButton", "minimize", window_controls)
        minimize_button.clicked.connect(self.window().showMinimized)

        maximize_button = WindowControlButton("MaximizeButton", "maximize", window_controls)
        maximize_button.clicked.connect(self._toggle_maximized)

        close_button = WindowControlButton("CloseButton", "close", window_controls)
        close_button.clicked.connect(self.window().close)

        controls_layout.addWidget(minimize_button)
        controls_layout.addWidget(maximize_button)
        controls_layout.addWidget(close_button)
        top_bar_layout.addWidget(window_controls, 0, Qt.AlignmentFlag.AlignVCenter)
        layout.addWidget(top_bar)

        top_bar_divider = QFrame(self)
        top_bar_divider.setObjectName("TopBarDivider")
        top_bar_divider.setFixedHeight(BORDER_WIDTH)
        layout.addWidget(top_bar_divider)

        splitter = QSplitter(Qt.Orientation.Horizontal, self)
        splitter.setObjectName("MainSplitter")
        splitter.setChildrenCollapsible(False)
        splitter.setHandleWidth(SPLITTER_HANDLE_WIDTH)

        sidebar_pane = QWidget(splitter)
        sidebar_pane_layout = QHBoxLayout(sidebar_pane)
        sidebar_pane_layout.setContentsMargins(0, 0, 0, 0)
        sidebar_pane_layout.setSpacing(0)

        sidebar = Sidebar(theme_manager, sidebar_pane)
        sidebar_pane_layout.addWidget(sidebar, 1)
        splitter.addWidget(sidebar_pane)

        content = QWidget(splitter)
        content_layout = QHBoxLayout(content)
        content_layout.setContentsMargins(0, SPACE_SM, SPACE_SM, SPACE_SM)
        content_layout.setSpacing(SPACE_XS)
        content_layout.addWidget(AnalyzePage(content))
        splitter.addWidget(content)
        splitter.setStretchFactor(1, 1)
        splitter.setSizes(
            [SIDEBAR_WIDTH, WINDOW_WIDTH - SIDEBAR_WIDTH - SPLITTER_HANDLE_WIDTH]
        )
        layout.addWidget(splitter, 1)

    def _toggle_maximized(self) -> None:
        window = self.window()
        button = self.findChild(WindowControlButton, "MaximizeButton")
        if window.isMaximized():
            window.showNormal()
            if button:
                button.set_icon_kind("maximize")
        else:
            window.showMaximized()
            if button:
                button.set_icon_kind("restore")
