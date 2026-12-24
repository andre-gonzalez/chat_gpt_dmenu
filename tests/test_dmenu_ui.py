from pathlib import Path

import pytest

from chatgpt_dmenu.dmenu_ui import DMenuUI


@pytest.fixture
def ui(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> DMenuUI:
    """A DMenuUI with a dmenu that prints its prompt and its input."""
    dmenu = tmp_path / "dmenu"
    dmenu.write_text('#!/bin/sh\necho "$2|$(cat)"\n')
    dmenu.chmod(0o755)
    monkeypatch.setenv("PATH", str(tmp_path), prepend=":")
    return DMenuUI()


def test_select_option_sends_the_options(ui: DMenuUI) -> None:
    assert ui.select_option(["Formal", "Olá"], "Tone:") == "Tone:|Formal\nOlá"


def test_input_box_returns_the_typed_text(ui: DMenuUI) -> None:
    assert ui.input_box("Enter custom tone:") == "Enter custom tone:|"
