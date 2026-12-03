"""Reusable dropdown controls and application theme selector."""

from PySide6.QtCore import QEvent, QPoint, Qt
from PySide6.QtGui import QColor, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QFrame,
    QListWidget,
    QListWidgetItem,
    QVBoxLayout,
    QWidget,
)

from exescope.ui.design_system import tokens
from exescope.ui.design_system.theme import ThemeManager


class IconDropdown(QComboBox):
    def __init__(self, theme_manager: ThemeManager, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._theme_manager = theme_manager
        self._popup_host: QWidget | None = None
        self._popup: QFrame | None = None
        self._popup_list: QListWidget | None = None
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        application = QApplication.instance()
        if application is not None:
            application.installEventFilter(self)

    def showPopup(self) -> None:
        if self._popup is not None and self._popup.isVisible():
            self.hidePopup()
            return
        if not self._ensure_popup():
            return

        self._populate_popup()
        self._position_popup()
        self._popup.raise_()
        self._popup.show()

    def hidePopup(self) -> None:
        if self._popup is not None:
            self._popup.hide()

    def keyPressEvent(self, event) -> None:
        if event.key() == Qt.Key.Key_Escape and self._popup_is_visible():
            self.hidePopup()
            event.accept()
            return

        if event.key() in (Qt.Key.Key_Down, Qt.Key.Key_Up, Qt.Key.Key_Space):
            if not self._popup_is_visible():
                self.showPopup()
            if self._popup_list is not None and self._popup_is_visible():
                row_delta = -1 if event.key() == Qt.Key.Key_Up else 1
                if event.key() != Qt.Key.Key_Space and self.count():
                    row = (self._popup_list.currentRow() + row_delta) % self.count()
                    self._popup_list.setCurrentRow(row)
                event.accept()
                return

        if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            if self._popup_list is not None and self._popup_is_visible():
                self._select_popup_item(self._popup_list.currentItem())
                event.accept()
                return

        super().keyPressEvent(event)

    def eventFilter(self, watched, event) -> bool:
        if self._popup_is_visible():
            if event.type() == QEvent.Type.MouseButtonPress and isinstance(watched, QWidget):
                clicked_inside = (
                    watched is self
                    or self.isAncestorOf(watched)
                    or (
                        self._popup is not None
                        and self._popup.isAncestorOf(watched)
                    )
                )
                if not clicked_inside:
                    self.hidePopup()
            elif (
                event.type() == QEvent.Type.Resize
                and watched is self._popup_host
            ):
                self._position_popup()
        return False

    def _ensure_popup(self) -> bool:
        host = self.window().findChild(QWidget, "AppFrame")
        if host is None:
            return False
        if self._popup is not None and self._popup_host is host:
            return True

        if self._popup is not None:
            self._popup.deleteLater()

        self._popup_host = host
        self._popup = QFrame(host)
        self._popup.setObjectName("DropdownPopup")
        popup_layout = QVBoxLayout(self._popup)
        popup_layout.setContentsMargins(
            tokens.BORDER_WIDTH,
            tokens.BORDER_WIDTH,
            tokens.BORDER_WIDTH,
            tokens.BORDER_WIDTH,
        )
        popup_layout.setSpacing(0)

        self._popup_list = QListWidget(self._popup)
        self._popup_list.setObjectName("DropdownPopupList")
        self._popup_list.setUniformItemSizes(True)
        self._popup_list.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self._popup_list.setSelectionMode(QListWidget.SelectionMode.SingleSelection)
        self._popup_list.itemClicked.connect(self._select_popup_item)
        popup_layout.addWidget(self._popup_list)
        self._popup.hide()
        return True

    def _populate_popup(self) -> None:
        if self._popup_list is None:
            return
        self._popup_list.clear()
        for index in range(self.count()):
            item = QListWidgetItem(self.itemText(index))
            item.setData(Qt.ItemDataRole.UserRole, index)
            self._popup_list.addItem(item)
        self._popup_list.setCurrentRow(self.currentIndex())

    def _position_popup(self) -> None:
        if (
            self._popup is None
            or self._popup_list is None
            or self._popup_host is None
        ):
            return

        host = self._popup_host
        inset = tokens.SPACE_XS
        available_height = max(0, host.height() - 2 * inset)
        available_width = max(0, host.width() - 2 * inset)
        list_height = min(
            self.count() * tokens.DROPDOWN_ITEM_HEIGHT + 2 * tokens.SPACE_XS,
            max(0, available_height - 2 * tokens.BORDER_WIDTH),
        )
        self._popup_list.setFixedHeight(list_height)

        popup_width = min(self.width(), available_width)
        popup_height = min(self._popup.sizeHint().height(), available_height)
        anchor = self.mapTo(host, QPoint(0, 0))
        below_y = anchor.y() + self.height()
        space_below = host.height() - below_y - inset
        space_above = anchor.y() - inset

        if popup_height <= space_above:
            popup_y = anchor.y() - popup_height
        elif popup_height <= space_below:
            popup_y = below_y
        elif space_above >= space_below:
            popup_y = anchor.y() - popup_height
        else:
            popup_y = below_y

        popup_x = min(max(anchor.x(), inset), host.width() - popup_width - inset)
        popup_y = min(max(popup_y, inset), host.height() - popup_height - inset)
        self._popup.setGeometry(popup_x, popup_y, popup_width, popup_height)

    def _popup_is_visible(self) -> bool:
        return self._popup is not None and self._popup.isVisible()

    def _select_popup_item(self, item: QListWidgetItem | None) -> None:
        if item is None:
            return
        index = item.data(Qt.ItemDataRole.UserRole)
        self.hidePopup()
        if index is not None:
            self.setCurrentIndex(int(index))

    def paintEvent(self, event) -> None:
        super().paintEvent(event)

        colors = tokens.THEMES[self._theme_manager.effective_theme]
        color_key = "sidebar_text" if self.objectName() == "ThemeSelector" else "text_muted"
        center_x = self.width() - tokens.DROPDOWN_ARROW_WIDTH / 2
        center_y = self.height() / 2
        half_size = tokens.DROPDOWN_CHEVRON_SIZE / 2

        path = QPainterPath()
        path.moveTo(center_x - half_size, center_y - half_size / 2)
        path.lineTo(center_x, center_y + half_size / 2)
        path.lineTo(center_x + half_size, center_y - half_size / 2)

        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(
            QPen(
                QColor(colors[color_key]),
                1.6,
                Qt.PenStyle.SolidLine,
                Qt.PenCapStyle.RoundCap,
                Qt.PenJoinStyle.RoundJoin,
            )
        )
        painter.drawPath(path)


class ThemeSelector(IconDropdown):
    def __init__(self, theme_manager: ThemeManager, parent: QWidget | None = None) -> None:
        super().__init__(theme_manager, parent)
        self.setObjectName("ThemeSelector")
        for mode, label in (("dark", "Dark"), ("light", "Light"), ("system", "System")):
            self.addItem(label, mode)
        self.setCurrentIndex(self.findData(theme_manager.mode))
        self.currentIndexChanged.connect(self._on_mode_changed)

    def _on_mode_changed(self, index: int) -> None:
        mode = self.itemData(index)
        if mode:
            self._theme_manager.set_mode(mode)
