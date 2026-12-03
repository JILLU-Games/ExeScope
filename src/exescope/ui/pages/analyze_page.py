"""Executable selection workspace composed from shared UI components."""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFileDialog,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QPlainTextEdit,
    QButtonGroup,
    QFrame,
    QSplitter,
    QStackedWidget,
    QToolButton,
    QVBoxLayout,
    QWidget,
)
from PySide6.QtCore import QFileInfo

from exescope.ui.components.buttons import PrimaryButton
from exescope.ui.components.cards import SectionCard
from exescope.ui.components.forms import LabeledTextField
from exescope.ui.design_system.tokens import (
    SPACE_LG,
    SPACE_MD,
    SPACE_SM,
    WORKSPACE_SPLITTER_HANDLE_SIZE,
)


class AnalyzePage(QWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("AnalyzePage")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        workspace = QSplitter(Qt.Orientation.Vertical, self)
        workspace.setObjectName("AnalyzeWorkspaceSplitter")
        workspace.setChildrenCollapsible(False)
        workspace.setHandleWidth(WORKSPACE_SPLITTER_HANDLE_SIZE)

        target_panel = SectionCard("Executable", workspace)
        file_row = QHBoxLayout()
        file_row.setSpacing(SPACE_SM)

        self.file_field = LabeledTextField("File path", "Choose a .exe file", target_panel)
        self.file_field.editor.setReadOnly(True)
        browse_button = PrimaryButton("Browse", target_panel)
        browse_button.clicked.connect(self._select_executable)
        file_row.addWidget(self.file_field, 1)
        file_row.addWidget(browse_button)
        target_panel.content_layout.addLayout(file_row)
        workspace.addWidget(target_panel)

        self.workspace_panel = QFrame(workspace)
        self.workspace_panel.setObjectName("WorkspacePanel")
        workspace_panel_layout = QVBoxLayout(self.workspace_panel)
        workspace_panel_layout.setContentsMargins(0, 0, 0, 0)
        workspace_panel_layout.setSpacing(0)

        tab_header = QFrame(self.workspace_panel)
        tab_header.setObjectName("WorkspaceTabHeader")
        tab_header_layout = QHBoxLayout(tab_header)
        tab_header_layout.setContentsMargins(0, 0, 0, 0)
        tab_header_layout.setSpacing(0)
        tab_group = QButtonGroup(self)
        tab_group.setExclusive(True)

        self.workspace_content = QStackedWidget(self.workspace_panel)
        self.workspace_content.setObjectName("WorkspaceContent")
        for index, tab_name in enumerate(("File details", "Activity")):
            tab_button = QToolButton(tab_header)
            tab_button.setObjectName("WorkspaceTabButton")
            tab_button.setText(tab_name)
            tab_button.setCheckable(True)
            tab_button.setAutoRaise(True)
            tab_button.setProperty("tabIndex", index)
            tab_group.addButton(tab_button, index)
            tab_header_layout.addWidget(tab_button)
            tab_button.clicked.connect(
                lambda _checked=False, tab_index=index: self.workspace_content.setCurrentIndex(
                    tab_index
                )
            )
            if index == 0:
                tab_button.setChecked(True)
        tab_header_layout.addStretch(1)
        workspace_panel_layout.addWidget(tab_header)
        workspace_panel_layout.addWidget(self.workspace_content, 1)
        workspace.addWidget(self.workspace_panel)

        details_panel = QWidget(self.workspace_content)
        details_layout = QVBoxLayout(details_panel)
        details_layout.setContentsMargins(SPACE_MD, SPACE_MD, SPACE_MD, SPACE_MD)
        details_layout.setSpacing(SPACE_SM)

        self.details_empty = QLabel("No executable selected", details_panel)
        self.details_empty.setObjectName("FileDetailsEmpty")
        self.details_empty.setAlignment(Qt.AlignmentFlag.AlignCenter)
        details_layout.addWidget(self.details_empty, 1)

        details_grid_widget = QWidget(details_panel)
        details_grid = QGridLayout(details_grid_widget)
        details_grid.setContentsMargins(0, 0, 0, 0)
        details_grid.setHorizontalSpacing(SPACE_MD)
        details_grid.setVerticalSpacing(SPACE_SM)
        self._detail_values: dict[str, QLabel] = {}
        for row, field_name in enumerate(("Name", "Location", "Size", "Modified")):
            field_label = QLabel(field_name, details_grid_widget)
            field_label.setObjectName("FieldLabel")
            field_value = QLabel(details_grid_widget)
            field_value.setObjectName("FileDetailValue")
            field_value.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
            field_value.setWordWrap(field_name == "Location")
            details_grid.addWidget(field_label, row, 0)
            details_grid.addWidget(field_value, row, 1)
            self._detail_values[field_name] = field_value
        details_grid.setColumnStretch(1, 1)
        details_grid_widget.hide()
        details_layout.addWidget(details_grid_widget)
        details_layout.addStretch(1)
        self._details_grid_widget = details_grid_widget
        self.workspace_content.addWidget(details_panel)

        self.activity_output = QPlainTextEdit(self.workspace_content)
        self.activity_output.setObjectName("SessionActivity")
        self.activity_output.setReadOnly(True)
        self.activity_output.setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)
        self.activity_output.setMaximumBlockCount(500)
        self.activity_output.setPlainText("Session ready")
        self.workspace_content.addWidget(self.activity_output)

        workspace.setStretchFactor(0, 0)
        workspace.setStretchFactor(1, 1)
        layout.addWidget(workspace)

    def _select_executable(self) -> None:
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select Windows executable",
            "",
            "Windows executable (*.exe);;All files (*)",
        )
        if file_path:
            self.set_selected_file(file_path)

    def set_selected_file(self, file_path: str) -> None:
        file_info = QFileInfo(file_path)
        if not file_info.exists() or not file_info.isFile():
            return

        self.file_field.editor.setText(file_info.absoluteFilePath())
        self._detail_values["Name"].setText(file_info.fileName())
        self._detail_values["Location"].setText(file_info.absolutePath())
        self._detail_values["Size"].setText(f"{file_info.size()} bytes")
        modified = file_info.lastModified()
        self._detail_values["Modified"].setText(
            modified.toString("yyyy-MM-dd HH:mm:ss") if modified.isValid() else "Unavailable"
        )
        self.details_empty.hide()
        self._details_grid_widget.show()
        self.activity_output.appendPlainText(f"Selected target: {file_info.fileName()}")
