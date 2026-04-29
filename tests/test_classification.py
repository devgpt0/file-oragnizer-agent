from pathlib import Path

from strategies.classification import classify_file, normalize_extension


def test_normalize_extension_is_lowercase() -> None:
    assert normalize_extension(Path("Photo.JPG")) == ".jpg"


def test_classify_file_returns_expected_category() -> None:
    assert classify_file(Path("notes.md")) == "Documents"
    assert classify_file(Path("video.MKV")) == "Videos"
    assert classify_file(Path("archive.7z")) == "Programs"
    assert classify_file(Path("component.tsx")) == "Code"
    assert classify_file(Path("image.webp")) == "Images"
    assert classify_file(Path("unknown.xyz")) is None
