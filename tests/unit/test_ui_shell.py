"""Smoke tests for the shared PySide6 UI shell."""

import os
import unittest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QFileInfo, QEvent, QPoint, QPointF, QSettings, Qt
from PySide6.QtGui import QColor, QImage, QMouseEvent, QPalette
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QFrame,
    QLabel,
    QPlainTextEdit,
    QPushButton,
    QStackedWidget,
    QSplitter,
    QToolButton,
    QWidget,
)

from exescope.ui.design_system import tokens
from exescope.ui.design_system.theme import ThemeManager, build_stylesheet
from exescope.ui.brand_assets import application_icon
from exescope.ui.main_window import MainWindow


class UiShellTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.app = QApplication.instance() or QApplication([])
        cls.settings = QSettings("ExeScopeTests", "Theme")
        cls.settings.clear()
        cls.theme_manager = ThemeManager(cls.app, cls.settings)

    def test_main_window_composes_shared_components(self) -> None:
        window = MainWindow(self.theme_manager)
        self.assertTrue(window.windowFlags() & Qt.WindowType.FramelessWindowHint)
        app_frame = window.findChild(QFrame, "AppFrame")
        self.assertIsNotNone(app_frame)
        self.assertIn(
            f'border: {tokens.BORDER_WIDTH}px solid {tokens.THEMES["dark"]["border"]};',
            build_stylesheet("dark"),
        )
        self.assertIsNotNone(window.findChild(QWidget, "TopBar"))
        top_bar_divider = window.findChild(QFrame, "TopBarDivider")
        self.assertIsNotNone(top_bar_divider)
        self.assertEqual(top_bar_divider.height(), 1)
        app_logo = window.findChild(QLabel, "AppLogo")
        self.assertIsNotNone(app_logo)
        self.assertEqual(app_logo.text(), "")
        self.assertFalse(app_logo.pixmap().isNull())
        self.assertEqual(app_logo.pixmap().width(), tokens.APP_LOGO_SIZE)
        self.assertEqual(app_logo.accessibleName(), "ExeScope")
        self.assertFalse(window.windowIcon().isNull())
        self.assertFalse(application_icon().isNull())
        self.assertIsNotNone(window.findChild(QLabel, "Breadcrumb"))
        self.assertIsNone(window.findChild(QLabel, "PageTitle"))
        self.assertIsNotNone(window.findChild(QPushButton, "MinimizeButton"))
        self.assertIsNotNone(window.findChild(QPushButton, "MaximizeButton"))
        self.assertIsNotNone(window.findChild(QPushButton, "CloseButton"))
        navigation_button = window.findChild(QPushButton, "NavigationButton")
        self.assertIsNotNone(navigation_button)
        self.assertTrue(navigation_button.isChecked())
        self.assertIsNotNone(window.findChild(QFrame, "SectionCard"))
        section_card = window.findChild(QFrame, "SectionCard")
        card_layout = section_card.layout()
        self.assertEqual(
            card_layout.contentsMargins().left(),
            tokens.SPACE_MD,
        )
        self.assertEqual(card_layout.spacing(), tokens.SPACE_XS)
        file_row = card_layout.itemAt(1).layout()
        self.assertEqual(file_row.spacing(), tokens.SPACE_SM)
        analyze_page = window.findChild(QWidget, "AnalyzePage")
        self.assertEqual(analyze_page.layout().spacing(), 0)
        workspace_splitter = window.findChild(QSplitter, "AnalyzeWorkspaceSplitter")
        self.assertIsNotNone(workspace_splitter)
        self.assertEqual(workspace_splitter.orientation(), Qt.Orientation.Vertical)
        workspace_panel = window.findChild(QFrame, "WorkspacePanel")
        self.assertIsNotNone(workspace_panel)
        workspace_content = window.findChild(QStackedWidget, "WorkspaceContent")
        self.assertEqual(workspace_content.count(), 2)
        workspace_tab_buttons = window.findChildren(QToolButton, "WorkspaceTabButton")
        self.assertEqual([button.text() for button in workspace_tab_buttons], ["File details", "Activity"])
        self.assertTrue(workspace_tab_buttons[0].isChecked())
        self.assertIsNotNone(window.findChild(QPlainTextEdit, "SessionActivity"))
        splitter = window.findChild(QSplitter, "MainSplitter")
        self.assertIsNotNone(splitter)
        self.assertEqual(splitter.handleWidth(), tokens.SPLITTER_HANDLE_WIDTH)
        content_layout = splitter.widget(1).layout()
        self.assertEqual(
            (
                content_layout.contentsMargins().left(),
                content_layout.contentsMargins().top(),
                content_layout.contentsMargins().right(),
                content_layout.contentsMargins().bottom(),
            ),
            (0, tokens.SPACE_SM, tokens.SPACE_SM, tokens.SPACE_SM),
        )
        self.assertEqual(content_layout.spacing(), tokens.SPACE_XS)
        selector = window.findChild(QComboBox, "ThemeSelector")
        self.assertIsNotNone(selector)
        visible_copy = [label.text() for label in window.findChildren(QLabel)]
        self.assertIn("Home > Analyze", visible_copy)
        self.assertNotIn("DEVELOPER TOOLKIT", visible_copy)
        self.assertNotIn("Select a Windows executable to begin.", visible_copy)
        self.assertEqual(window.statusBar().currentMessage(), "")
        self.assertEqual(self.theme_manager.mode, "dark")
        self.assertEqual(self.theme_manager.theme_mode, "dark")
        window.close()

    def test_selection_workspace_shows_filesystem_details_and_activity(self) -> None:
        window = MainWindow(self.theme_manager)
        analyze_page = window.findChild(QWidget, "AnalyzePage")
        analyze_page.set_selected_file(__file__)

        self.assertEqual(
            analyze_page.file_field.editor.text(),
            QFileInfo(__file__).absoluteFilePath(),
        )
        self.assertEqual(analyze_page._detail_values["Name"].text(), os.path.basename(__file__))
        self.assertIn("bytes", analyze_page._detail_values["Size"].text())
        self.assertTrue(analyze_page.details_empty.isHidden())
        self.assertFalse(analyze_page._details_grid_widget.isHidden())
        self.assertIn(os.path.basename(__file__), analyze_page.activity_output.toPlainText())
        window.close()

    def test_workspace_panel_aligns_to_target_card_and_switches_tabs(self) -> None:
        window = MainWindow(self.theme_manager)
        window.show()
        self.app.processEvents()

        splitter = window.findChild(QSplitter, "AnalyzeWorkspaceSplitter")
        target_panel = splitter.widget(0)
        workspace_panel = splitter.widget(1)
        tab_header = window.findChild(QFrame, "WorkspaceTabHeader")
        self.assertEqual(target_panel.width(), workspace_panel.width())
        self.assertEqual(workspace_panel.layout().contentsMargins().left(), 0)
        self.assertEqual(
            tab_header.width(),
            workspace_panel.width() - 2 * tokens.BORDER_WIDTH,
        )
        self.assertEqual(splitter.handleWidth(), tokens.WORKSPACE_SPLITTER_HANDLE_SIZE)

        workspace_content = window.findChild(QStackedWidget, "WorkspaceContent")
        tab_buttons = window.findChildren(QToolButton, "WorkspaceTabButton")
        tab_buttons[1].click()
        self.assertEqual(workspace_content.currentIndex(), 1)
        tab_buttons[0].click()
        self.assertEqual(workspace_content.currentIndex(), 0)
        window.close()

    def test_compact_header_centers_content_and_aligns_controls_right(self) -> None:
        window = MainWindow(self.theme_manager)
        window.show()
        self.app.processEvents()

        top_bar = window.findChild(QWidget, "TopBar")
        self.assertIsNotNone(top_bar)
        self.assertEqual(top_bar.height(), tokens.TOPBAR_HEIGHT)
        self.assertEqual(tokens.TOPBAR_HEIGHT, 34)

        for object_name in (
            "AppLogo",
            "Breadcrumb",
            "WindowControls",
            "MinimizeButton",
            "MaximizeButton",
            "CloseButton",
        ):
            widget = window.findChild(QWidget, object_name)
            self.assertIsNotNone(widget)
            center = widget.mapTo(
                top_bar,
                QPoint(widget.width() // 2, widget.height() // 2),
            )
            self.assertEqual(center.y(), top_bar.height() // 2, object_name)

        window_controls = window.findChild(QWidget, "WindowControls")
        controls_right = window_controls.mapTo(
            top_bar,
            QPoint(window_controls.width(), 0),
        ).x()
        self.assertEqual(controls_right, top_bar.width())
        control_buttons = [
            window.findChild(QPushButton, object_name)
            for object_name in ("MinimizeButton", "MaximizeButton", "CloseButton")
        ]
        self.assertEqual(tokens.WINDOW_CONTROL_SPACING, 0)
        self.assertTrue(all(button.height() == tokens.TOPBAR_HEIGHT for button in control_buttons))
        self.assertEqual(control_buttons[0].geometry().right() + 1, control_buttons[1].geometry().left())
        self.assertEqual(control_buttons[1].geometry().right() + 1, control_buttons[2].geometry().left())
        for theme_name, colors in tokens.THEMES.items():
            stylesheet = build_stylesheet(theme_name)
            close_hover = stylesheet.rsplit("QPushButton#CloseButton:hover", 1)[1].split("}", 1)[0]
            self.assertIn(f'color: {colors["error"]};', close_hover)
            self.assertIn(f'background: {colors["raised"]};', close_hover)
        window.close()

    def test_app_frame_border_renders_on_all_four_sides(self) -> None:
        self.theme_manager.set_mode("dark")
        window = MainWindow(self.theme_manager)
        app_frame = window.findChild(QFrame, "AppFrame")
        self.assertIsNotNone(app_frame)
        window.show()
        self.app.processEvents()

        image = QImage(app_frame.size(), QImage.Format.Format_ARGB32)
        image.fill(Qt.GlobalColor.transparent)
        app_frame.render(image)
        border_color = QColor(tokens.THEMES["dark"]["border"])
        edge_points = (
            (image.width() // 2, 0),
            (image.width() // 2, image.height() - 1),
            (0, image.height() // 2),
            (image.width() - 1, image.height() // 2),
        )
        for x, y in edge_points:
            self.assertEqual(image.pixelColor(x, y), border_color)
        window.close()

    def test_sidebar_can_be_resized_with_splitter(self) -> None:
        window = MainWindow(self.theme_manager)
        splitter = window.findChild(QSplitter, "MainSplitter")
        self.assertIsNotNone(splitter)
        sidebar = splitter.widget(0)
        window.show()
        self.app.processEvents()

        initial_width = sidebar.width()
        handle = splitter.handle(1)
        start = QPointF(handle.rect().center())
        global_start = QPointF(handle.mapToGlobal(start.toPoint()))
        press_event = QMouseEvent(
            QEvent.Type.MouseButtonPress,
            start,
            start,
            global_start,
            Qt.MouseButton.LeftButton,
            Qt.MouseButton.LeftButton,
            Qt.KeyboardModifier.NoModifier,
        )
        QApplication.sendEvent(handle, press_event)

        movement = QPoint(24, 0)
        move_event = QMouseEvent(
            QEvent.Type.MouseMove,
            start + QPointF(movement),
            start + QPointF(movement),
            global_start + QPointF(movement),
            Qt.MouseButton.NoButton,
            Qt.MouseButton.LeftButton,
            Qt.KeyboardModifier.NoModifier,
        )
        QApplication.sendEvent(handle, move_event)
        release_event = QMouseEvent(
            QEvent.Type.MouseButtonRelease,
            start + QPointF(movement),
            start + QPointF(movement),
            global_start + QPointF(movement),
            Qt.MouseButton.LeftButton,
            Qt.MouseButton.NoButton,
            Qt.KeyboardModifier.NoModifier,
        )
        QApplication.sendEvent(handle, release_event)
        self.app.processEvents()

        self.assertGreater(sidebar.width(), initial_width)
        self.assertGreaterEqual(sidebar.width(), tokens.SIDEBAR_MIN_WIDTH)
        self.assertLessEqual(sidebar.width(), tokens.SIDEBAR_MAX_WIDTH)
        window.close()

    def test_theme_dropdown_popup_stays_inside_app_frame(self) -> None:
        window = MainWindow(self.theme_manager)
        window.resize(tokens.WINDOW_MIN_WIDTH, tokens.WINDOW_MIN_HEIGHT)
        window.show()
        self.app.processEvents()

        app_frame = window.findChild(QFrame, "AppFrame")
        selector = window.findChild(QComboBox, "ThemeSelector")
        self.assertIsNotNone(app_frame)
        self.assertIsNotNone(selector)
        selector.showPopup()
        self.app.processEvents()

        popup = window.findChild(QFrame, "DropdownPopup")
        self.assertIsNotNone(popup)
        self.assertIs(popup.parentWidget(), app_frame)
        self.assertFalse(popup.isWindow())
        popup_rect = popup.geometry()
        self.assertGreaterEqual(popup_rect.left(), tokens.SPACE_XS)
        self.assertGreaterEqual(popup_rect.top(), tokens.SPACE_XS)
        self.assertLess(popup_rect.right(), app_frame.width() - tokens.SPACE_XS)
        self.assertLess(popup_rect.bottom(), app_frame.height() - tokens.SPACE_XS)

        anchor = selector.mapTo(app_frame, QPoint(0, 0))
        self.assertEqual(popup_rect.left(), anchor.x())
        self.assertEqual(popup_rect.width(), selector.width())
        self.assertEqual(popup_rect.bottom() + 1, anchor.y())
        selector.hidePopup()
        window.close()

    def test_custom_window_controls_minimize_and_close(self) -> None:
        window = MainWindow(self.theme_manager)
        minimize_button = window.findChild(QPushButton, "MinimizeButton")
        maximize_button = window.findChild(QPushButton, "MaximizeButton")
        close_button = window.findChild(QPushButton, "CloseButton")
        self.assertIsNotNone(minimize_button)
        self.assertIsNotNone(maximize_button)
        self.assertIsNotNone(close_button)

        window.show()
        maximize_button.click()
        self.assertTrue(window.isMaximized())
        self.assertEqual(maximize_button.accessibleName(), "Restore")

        maximize_button.click()
        self.assertFalse(window.isMaximized())
        self.assertEqual(maximize_button.accessibleName(), "Maximize")

        minimize_button.click()
        self.assertTrue(window.isMinimized())

        window.showNormal()
        window.show()
        close_button.click()
        self.assertFalse(window.isVisible())

    def test_dragging_top_bar_moves_window(self) -> None:
        window = MainWindow(self.theme_manager)
        top_bar = window.findChild(QWidget, "TopBar")
        self.assertIsNotNone(top_bar)
        window.move(100, 100)
        window.show()
        self.app.processEvents()

        start = window.frameGeometry().topLeft()
        local_press = QPointF(8, 10)
        global_press = QPointF(top_bar.mapToGlobal(local_press.toPoint()))
        press_event = QMouseEvent(
            QEvent.Type.MouseButtonPress,
            local_press,
            local_press,
            global_press,
            Qt.MouseButton.LeftButton,
            Qt.MouseButton.LeftButton,
            Qt.KeyboardModifier.NoModifier,
        )
        QApplication.sendEvent(top_bar, press_event)

        movement = QPoint(20, 15)
        local_move = local_press + QPointF(movement)
        move_event = QMouseEvent(
            QEvent.Type.MouseMove,
            local_move,
            local_move,
            global_press + QPointF(movement),
            Qt.MouseButton.NoButton,
            Qt.MouseButton.LeftButton,
            Qt.KeyboardModifier.NoModifier,
        )
        QApplication.sendEvent(top_bar, move_event)
        self.assertEqual(window.frameGeometry().topLeft(), start + movement)

        window.close()

    def test_light_mode_uses_light_palette(self) -> None:
        self.theme_manager.set_mode("light")
        self.assertIn("#F3F6F8", self.app.styleSheet())
        colors = tokens.THEMES["light"]
        stylesheet = self.app.styleSheet()
        palette = self.app.palette()
        for selector, token_name in (
            ("QWidget#Sidebar", "sidebar"),
            ("QFrame#SectionCard", "surface"),
            ("QLineEdit", "surface"),
            ("QComboBox", "raised"),
            ("QFrame#DropdownPopup", "surface"),
            ("QMenu", "surface"),
            ("QPushButton#NavigationButton:hover", "sidebar_hover"),
            ("QPushButton#NavigationButton:checked", "sidebar_selected"),
        ):
            rule = stylesheet.split(selector, 1)[1].split("}", 1)[0]
            self.assertIn(f'background: {colors[token_name]};', rule)
        self.assertIn(f'color: {colors["text"]};', stylesheet)
        self.assertIn(f'color: {colors["text_muted"]};', stylesheet)
        self.assertIn(f'color: {colors["sidebar_text"]};', stylesheet)
        self.assertIn(f'color: {colors["sidebar_muted"]};', stylesheet)
        self.assertEqual(colors["on_accent"], "#FFFFFF")
        self.assertEqual(
            palette.color(QPalette.ColorRole.WindowText),
            QColor(colors["text"]),
        )
        self.assertEqual(
            palette.color(QPalette.ColorRole.ButtonText),
            QColor(colors["text"]),
        )
        self.assertEqual(
            palette.color(QPalette.ColorRole.PlaceholderText),
            QColor(colors["text_muted"]),
        )
        self.theme_manager.set_mode("dark")
        self.assertIn("#171B20", self.app.styleSheet())

    def test_top_bar_background_is_deeper_than_page_background(self) -> None:
        for theme_name, colors in tokens.THEMES.items():
            topbar_brightness = sum(
                int(colors["topbar"][index : index + 2], 16)
                for index in (1, 3, 5)
            )
            page_brightness = sum(
                int(colors["window"][index : index + 2], 16)
                for index in (1, 3, 5)
            )
            self.assertGreaterEqual(page_brightness - topbar_brightness, 24)
            self.assertIn(
                f'background: {colors["topbar"]};',
                build_stylesheet(theme_name),
            )

    def test_dropdown_has_compact_global_and_sidebar_styles(self) -> None:
        for theme_name, colors in tokens.THEMES.items():
            stylesheet = build_stylesheet(theme_name)
            self.assertEqual(tokens.CONTROL_HEIGHT, 24)
            for selector in (
                "QPushButton#NavigationButton",
                "QPushButton#PrimaryButton",
                "QLineEdit",
                "QComboBox",
            ):
                control_rule = stylesheet.split(selector, 1)[1].split("}", 1)[0]
                self.assertIn("min-height: 24px;", control_rule)
                self.assertIn("max-height: 24px;", control_rule)
                self.assertIn("padding: 0", control_rule)
            self.assertIn("QSplitter#MainSplitter::handle:horizontal", stylesheet)
            self.assertIn(
                f'border-left: {tokens.BORDER_WIDTH}px solid {colors["border"]};',
                stylesheet,
            )
            self.assertIn("QSplitter#MainSplitter::handle:horizontal:hover", stylesheet)
            hover_rule = stylesheet.split(
                "QSplitter#MainSplitter::handle:horizontal:hover", 1
            )[1].split("}", 1)[0]
            self.assertIn(f'background: {colors["window"]};', hover_rule)
            self.assertIn(
                f'border-left: {tokens.BORDER_WIDTH}px solid {colors["accent"]};',
                hover_rule,
            )
            self.assertIn("QComboBox::drop-down", stylesheet)
            self.assertIn("QComboBox::down-arrow", stylesheet)
            self.assertIn("image: none;", stylesheet)
            self.assertIn("QComboBox QAbstractItemView::item", stylesheet)
            self.assertIn("QComboBox#ThemeSelector:hover", stylesheet)
            self.assertIn("QComboBox QAbstractItemView::item:hover", stylesheet)
            self.assertIn("QListWidget#DropdownPopupList::item:selected", stylesheet)
            self.assertIn("QMenu::item:selected", stylesheet)
            self.assertIn("QMenu::item:checked", stylesheet)
            self.assertIn("QMenu::separator", stylesheet)
            self.assertIn(f'background: {colors["surface"]};', stylesheet)
            self.assertIn(f'border: {tokens.BORDER_WIDTH}px solid {colors["border"]};', stylesheet)
            self.assertIn(f'padding: 0 {tokens.SPACE_LG}px;', stylesheet)
            popup_list_rule = stylesheet.split(
                "QListWidget#DropdownPopupList {", 1
            )[1].split("}", 1)[0]
            selected_item_rule = stylesheet.split(
                "QListWidget#DropdownPopupList::item:selected", 1
            )[1].split("}", 1)[0]
            self.assertIn("padding: 0;", popup_list_rule)
            self.assertIn(
                f'background: {colors["sidebar_hover"]};',
                selected_item_rule,
            )
            self.assertIn("image: none;", stylesheet)

    def test_global_primary_and_accent_colors(self) -> None:
        expected_accents = {"dark": "#0093C0", "light": "#087F8C"}
        for theme_name, colors in tokens.THEMES.items():
            stylesheet = build_stylesheet(theme_name)
            self.assertEqual(colors["primary"], "#285A7A")
            self.assertEqual(colors["accent"], expected_accents[theme_name])
            self.assertIn(f'background: {colors["primary"]};', stylesheet)
            self.assertIn(f'background: {colors["primary_hover"]};', stylesheet)
            self.assertIn(f'background: {colors["primary_pressed"]};', stylesheet)
            self.assertIn(
                f'border-left: {tokens.NAVIGATION_INDICATOR_WIDTH}px solid {colors["accent"]};',
                stylesheet,
            )
            self.assertIn(f'color: {colors["on_primary"]};', stylesheet)
            self.assertIn("QPushButton#PrimaryButton:pressed", stylesheet)
            self.assertIn(
                f'background: {colors["sidebar_hover"]};',
                stylesheet,
            )

    def test_navigation_uses_muted_hover_and_accented_active_states(self) -> None:
        for theme_name, colors in tokens.THEMES.items():
            stylesheet = build_stylesheet(theme_name)
            self.assertIn(
                f'color: {colors["sidebar_muted"]};',
                stylesheet,
            )
            self.assertIn(
                f'background: {colors["sidebar_hover"]};',
                stylesheet,
            )
            self.assertIn(
                f'background: {colors["sidebar_selected"]};',
                stylesheet,
            )
            self.assertIn(
                f'border: {tokens.BORDER_WIDTH}px solid {colors["border"]};',
                stylesheet,
            )
            self.assertIn(
                f'border-left: {tokens.NAVIGATION_INDICATOR_WIDTH}px solid {colors["accent"]};',
                stylesheet,
            )

    def test_buttons_and_dropdowns_use_compact_horizontal_padding(self) -> None:
        stylesheet = build_stylesheet("dark")
        self.assertIn(f'padding: 0 {tokens.SPACE_MD}px;', stylesheet)
        self.assertIn(f'padding: 0 {tokens.SPACE_SM}px;', stylesheet)
        self.assertIn(
            f'padding: 0 {tokens.DROPDOWN_ARROW_WIDTH}px 0 {tokens.SPACE_SM}px;',
            stylesheet,
        )
        self.assertIn(f'min-height: {tokens.CONTROL_HEIGHT}px;', stylesheet)
        self.assertIn(f'max-height: {tokens.CONTROL_HEIGHT}px;', stylesheet)
        self.assertIn(f'max-height: {tokens.DROPDOWN_ITEM_HEIGHT}px;', stylesheet)
        self.assertEqual(tokens.CONTROL_HEIGHT, 24)
        self.assertEqual(tokens.DROPDOWN_ITEM_HEIGHT, 26)
        self.assertEqual(tokens.DROPDOWN_ARROW_WIDTH, 20)

    def test_theme_dropdown_renders_a_visible_arrow(self) -> None:
        for theme_name, colors in tokens.THEMES.items():
            self.theme_manager.set_mode(theme_name)
            window = MainWindow(self.theme_manager)
            selector = window.findChild(QComboBox, "ThemeSelector")
            self.assertIsNotNone(selector)
            window.show()
            self.app.processEvents()

            image = QImage(selector.size(), QImage.Format.Format_ARGB32)
            image.fill(Qt.GlobalColor.transparent)
            selector.render(image)
            arrow_color = QColor(colors["sidebar_text"])
            visible_arrow_pixels = 0
            left = max(0, selector.width() - tokens.DROPDOWN_ARROW_WIDTH)
            for x in range(left, selector.width()):
                for y in range(selector.height()):
                    pixel = image.pixelColor(x, y)
                    if (
                        abs(pixel.red() - arrow_color.red()) < 24
                        and abs(pixel.green() - arrow_color.green()) < 24
                        and abs(pixel.blue() - arrow_color.blue()) < 24
                    ):
                        visible_arrow_pixels += 1
            self.assertGreater(visible_arrow_pixels, 0)
            window.close()
        self.theme_manager.set_mode("dark")

    def test_system_mode_tracks_operating_system_scheme(self) -> None:
        hints = self.app.styleHints()
        original_scheme = hints.colorScheme()
        self.theme_manager.set_mode("system")
        try:
            hints.colorSchemeChanged.emit(Qt.ColorScheme.Light)
            self.assertEqual(self.theme_manager.effective_theme, "light")
            self.assertIn("#F3F6F8", self.app.styleSheet())

            hints.colorSchemeChanged.emit(Qt.ColorScheme.Dark)
            self.assertEqual(self.theme_manager.effective_theme, "dark")
            self.assertIn("#171B20", self.app.styleSheet())
        finally:
            hints.colorSchemeChanged.emit(original_scheme)
            self.theme_manager.set_mode("dark")


if __name__ == "__main__":
    unittest.main()
