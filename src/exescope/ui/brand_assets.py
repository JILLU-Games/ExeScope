"""Shared paths and icons for the supplied ExeScope brand assets."""

from pathlib import Path

from PySide6.QtGui import QIcon


_BRAND_DIRECTORY = Path(__file__).with_name("brand")
_ICON_SIZES = (16, 24, 32, 48, 64, 128, 256)


def brand_asset_path(filename: str) -> str:
    return str(_BRAND_DIRECTORY / filename)


def application_icon() -> QIcon:
    icon = QIcon()
    for size in _ICON_SIZES:
        icon.addFile(brand_asset_path(f"icon-{size}.png"))
    return icon
