# SPDX-License-Identifier: GPL-3.0-or-later
"""One-shot migration from legacy config paths."""

from __future__ import annotations

import os
import shutil
from pathlib import Path

from core.paths import config_dir, legacy_config_dirs, settings_path

_MIGRATED_FLAG = ".migrated"


def _copy_legacy_tree(target: Path, sources: list[Path]) -> bool:
    target.mkdir(parents=True, exist_ok=True)
    if (target / "settings.json").is_file():
        return False
    for src_root in sources:
        expanded = src_root.expanduser()
        if not expanded.is_dir():
            continue
        if not (expanded / "settings.json").is_file() and not any(expanded.iterdir()):
            continue
        copied = False
        for item in expanded.iterdir():
            dest = target / item.name
            if dest.exists():
                continue
            try:
                if item.is_dir():
                    shutil.copytree(item, dest, dirs_exist_ok=True)
                else:
                    shutil.copy2(item, dest)
                copied = True
            except OSError:
                continue
        if copied:
            return True
    return False


def _copy_fleet_from_gest() -> None:
    dest = config_dir() / "fleet.json"
    if dest.is_file():
        return
    base = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config")
    # "gest-linux-pro" = ancien nom de l'app (Gest Linux Pro) : gardé pour migrer la config des anciens utilisateurs.
    for src in (base / "gest-linux-pro" / "fleet.json", base / "hub-reseau" / "fleet.json"):
        if src.is_file():
            try:
                shutil.copy2(src, dest)
            except OSError:
                pass
            return


def run_first_launch_migration() -> None:
    flag = config_dir() / _MIGRATED_FLAG
    if flag.exists():
        return
    _copy_legacy_tree(config_dir(), legacy_config_dirs())
    _copy_fleet_from_gest()
    flag.touch()
