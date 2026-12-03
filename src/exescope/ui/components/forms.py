"""Shared labeled input component; visual styling comes from the global theme."""

from PySide6.QtWidgets import QLabel, QLineEdit, QVBoxLayout, QWidget

from exescope.ui.design_system.tokens import SPACE_XS


class LabeledTextField(QWidget):
    def __init__(
        self,
        label: str,
        placeholder: str = "",
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(SPACE_XS)

        caption = QLabel(label, self)
        caption.setObjectName("FieldLabel")
        self.editor = QLineEdit(self)
        self.editor.setPlaceholderText(placeholder)
        layout.addWidget(caption)
        layout.addWidget(self.editor)
