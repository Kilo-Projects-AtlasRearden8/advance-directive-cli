"""Tests for the Advance Directive CLI (education only, not legal advice)."""

from __future__ import annotations

import builtins
import datetime as _dt
from unittest import mock

import pytest

import advance_directive_cli as cli


def test_state_note_indiana():
    note = cli.state_note("Indiana")
    assert "Indiana note" in note
    assert "16-36-1" in note
    assert "not legal advice" in note.lower()


def test_state_note_unknown_state_uses_placeholder():
    note = cli.state_note("Montana")
    assert "Montana note" in note
    assert "not legal advice" in note.lower()


def test_state_note_case_sensitive_falls_back():
    # "indiana" lowercase is not a key, so it should fall back to the generic note.
    note = cli.state_note("indiana")
    assert "Indiana note" not in note
    assert "indiana note" in note.lower()


def test_build_directive_contains_required_sections():
    data = {
        "name": "Jane Doe",
        "state": "Indiana",
        "date": "2026-12-18",
        "proxy_name": "John Doe",
        "proxy_phone": "555-0100",
        "proxy_address": "123 Main St, Indianapolis, IN",
        "alternate_proxy_name": "Alice Roe",
        "alternate_proxy_phone": "555-0101",
        "alternate_proxy_address": "456 Oak Ave, Indianapolis, IN",
        "wants_life_support": True,
        "wants_feeding_tube": False,
        "wants_dnr": True,
        "organ_donation": True,
        "additional_wishes": "I wish to remain at home if possible.",
    }
    markdown = cli.build_directive(data)

    assert "# Advance Directive and Healthcare Proxy Statement" in markdown
    assert "Jane Doe" in markdown
    assert "Indiana" in markdown
    assert "John Doe" in markdown
    assert "Alice Roe" in markdown
    assert "Life-sustaining treatment" in markdown
    assert "Artificial nutrition and hydration" in markdown
    assert "Do Not Resuscitate" in markdown
    assert "Organ and tissue donation" in markdown
    assert "I wish to remain at home if possible." in markdown
    assert "Indiana note" in markdown
    assert "IMPORTANT: This document is a draft generated for educational purposes" in markdown
    assert "NOT legal advice" in markdown
    assert "Copyright (c) 2026 Asdale Dynamics, LLC" in markdown


def test_build_directive_bool_flags_render_yes_no():
    data_true = {
        "name": "A", "state": "Indiana", "proxy_name": "B",
        "wants_life_support": True, "wants_feeding_tube": False,
        "wants_dnr": False, "organ_donation": False,
    }
    md_true = cli.build_directive(data_true)
    assert "**Life-sustaining treatment (ventilator, dialysis, etc.):** Yes" in md_true
    assert "**Artificial nutrition and hydration (feeding tube):** No" in md_true

    data_str = {
        "name": "A", "state": "Indiana", "proxy_name": "B",
        "wants_life_support": "true", "wants_feeding_tube": "false",
        "wants_dnr": "yes", "organ_donation": "no",
    }
    md_str = cli.build_directive(data_str)
    assert "**Life-sustaining treatment (ventilator, dialysis, etc.):** Yes" in md_str
    assert "**Do Not Resuscitate (DNR) preference:** Yes" in md_str
    assert "**Organ and tissue donation:** No" in md_str


def test_build_directive_missing_keys_use_placeholders():
    data = {"name": "Solo", "state": "Indiana", "proxy_name": "Proxy"}
    markdown = cli.build_directive(data)
    assert "Solo" in markdown
    assert "Proxy" in markdown
    assert "[Full legal name]" not in markdown  # name provided
    assert "[Proxy phone]" in markdown  # missing optional proxy contact placeholders
    assert "[Alternate proxy full name]" in markdown


def test_write_output_creates_file(tmp_path):
    output = tmp_path / "directive.md"
    written = cli.write_output("# Hello\n", str(output))
    assert written == str(output)
    assert output.read_text(encoding="utf-8") == "# Hello\n"


def test_interactive_data_uses_defaults(monkeypatch):
    inputs = iter(["Jane Doe", "", "2026-01-01", "John", "555", "123 St",
                   "Alice", "556", "456 St", "n", "n", "y", "n", "extra wishes"])
    monkeypatch.setattr(builtins, "input", lambda *_: next(inputs))
    data = cli.interactive_data()
    assert data["name"] == "Jane Doe"
    assert data["state"] == "Indiana"
    assert data["date"] == "2026-01-01"
    assert data["proxy_name"] == "John"
    assert data["wants_dnr"] == "true"
    assert data["wants_life_support"] == "false"
    assert data["additional_wishes"] == "extra wishes"


def test_main_writes_file_and_prints_disclaimer(tmp_path, monkeypatch, capsys):
    output = str(tmp_path / "out.md")
    argv = ["--name", "Jane Doe", "--state", "Indiana", "--proxy-name", "John Doe",
            "--wants-life-support", "false", "--output", output]
    with mock.patch("sys.argv", ["advance_directive_cli.py"] + argv):
        assert cli.main(argv) == 0
    captured = capsys.readouterr()
    assert "NOT legal advice" in captured.out
    assert output in captured.out
    assert tmp_path.joinpath("out.md").read_text(encoding="utf-8").startswith("# Advance Directive")


def test_main_missing_name_returns_error(capsys):
    with mock.patch("sys.argv", ["advance_directive_cli.py"]):
        assert cli.main() == 2
    captured = capsys.readouterr()
    assert "required" in captured.err


def test_today_date_format():
    today = _dt.date.today().isoformat()
    assert len(today) == 10
    assert today.count("-") == 2


def test_parse_date_valid():
    assert cli.parse_date("2026-12-18") == "2026-12-18"
    assert cli.parse_date("2026-01-01") == "2026-01-01"


def test_parse_date_invalid():
    with pytest.raises(ValueError):
        cli.parse_date("not-a-date")
    with pytest.raises(ValueError):
        cli.parse_date("2026-13-01")
    with pytest.raises(ValueError):
        cli.parse_date("12-18-2026")


def test_main_invalid_date_returns_error(capsys):
    argv = ["--name", "Jane Doe", "--state", "Indiana", "--proxy-name", "John Doe",
            "--date", "not-a-date"]
    with mock.patch("sys.argv", ["advance_directive_cli.py"] + argv):
        assert cli.main(argv) == 2
    captured = capsys.readouterr()
    assert "YYYY-MM-DD" in captured.err
