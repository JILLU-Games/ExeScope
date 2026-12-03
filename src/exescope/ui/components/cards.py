"""Shared content card component styled by the global application theme."""

from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout, QWidget

from exescope.ui.design_system.tokens import SPACE_MD, SPACE_XS


class SectionCard(QFrame):
    def __init__(self, title: str, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("SectionCard")

        self.content_layout = QVBoxLayout(self)
        self.content_layout.setContentsMargins(SPACE_MD, SPACE_MD, SPACE_MD, SPACE_MD)
        self.content_layout.setSpacing(SPACE_XS)

        heading = QLabel(title, self)
        heading.setObjectName("SectionCardTitle")
        self.content_layout.addWidget(heading)
