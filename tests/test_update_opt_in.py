# SPDX-License-Identifier: GPL-3.0-or-later
"""The GitHub update check is opt-in: no network call on launch by default."""

from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from core import settings as app_settings


@pytest.fixture()
def cfg(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    return tmp_path / "Mr-Aurevo-X" / "hubs" / "reseau" / "settings.json"


def test_default_is_off_on_first_launch(cfg: Path) -> None:
    assert not cfg.exists()
    assert app_settings.DEFAULTS["auto_update_on_startup"] is False
    assert app_settings.load_settings()["auto_update_on_startup"] is False


def test_existing_prefs_without_key_stay_off(cfg: Path) -> None:
    cfg.parent.mkdir(parents=True, exist_ok=True)
    cfg.write_text(json.dumps({"language": "en", "language_chosen": True}), encoding="utf-8")
    assert app_settings.load_settings()["auto_update_on_startup"] is False


def test_explicit_opt_in_is_kept(cfg: Path) -> None:
    cfg.parent.mkdir(parents=True, exist_ok=True)
    cfg.write_text(json.dumps({"auto_update_on_startup": True}), encoding="utf-8")
    assert app_settings.load_settings()["auto_update_on_startup"] is True


def test_startup_check_makes_no_call_unless_opted_in(cfg: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    pytest.importorskip("gi")
    from ui import main_window

    calls: list[str] = []
    monkeypatch.setattr(main_window.updater, "check_for_update", lambda **_k: calls.append("check"))
    monkeypatch.setattr(main_window, "run_in_thread", lambda work, done: done(work(), None))

    off = SimpleNamespace(_settings=app_settings.load_settings(), _show_update_dialog=lambda _i: None)
    assert main_window.MainWindow._maybe_check_updates(off) is False
    assert calls == []

    on = SimpleNamespace(_settings={"auto_update_on_startup": True}, _show_update_dialog=lambda _i: None)
    main_window.MainWindow._maybe_check_updates(on)
    assert calls == ["check"]
