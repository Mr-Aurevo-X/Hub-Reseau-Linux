# Changelog

All notable changes to Hub Réseau for Linux. Releases: Flatpak only, on
<https://github.com/Mr-Aurevo-X/Hub-Reseau-Linux/releases>.

## 1.3.8 — 2026-12-27

- The title bar shows the app name and its version. The author is displayed as Mr-Aurevo.
- The update button uses an icon that every theme has.
- Update check: keeps working after the repository moves from `Mr-Aurevo-X` to `MrAurevo`. Links under these two owners only are accepted, and the redirect GitHub sends after the move is followed.
- Removed the old tarball update channel and its packaging files: the app never used them and their repository no longer exists.

## 1.3.7 — 2026-12-13

Audit release (see `AUDIT.md`).

### Fixed
- Fleet ICMP probe, and the LAN scan ping sweep that reuses it, reported every reachable host as offline.
- Diagnostic: the target you type is validated (IP address or host name only) and passed after `--` to `ping`, `traceroute` and `mtr`; `-f` or `--help` can no longer be read as options.
- VPN / WireGuard profiles and Wi-Fi networks whose name contains `:` disappeared from the lists (`nmcli -t` escapes).
- Native install without `rsync` did not copy `ui_kit/`, so the app did not start.
- Sidebar: dotted vertical trails after folding and unfolding a group with GTK 4.24 GPU renderers.

### Changed
- The GitHub update check is **off by default** (opt-in in Preferences → Updates): no network call on startup unless you turn it on. It queries only this repository's releases.
- Flatpak runtime: GNOME 51 (49 is end-of-life).
- Flatpak permissions reduced from 14 to 9: no `--filesystem=host`, no direct system or session bus access, no unused D-Bus names. Each remaining permission is explained in the manifest.
- License files aligned with the other Mr-Aurevo-X apps (GPL-3.0-or-later): `NOTICE`, `LICENSE.fr.md`, `PRIVACY.md`, `SECURITY.md`, `TERMS.md`, `THIRD_PARTY_NOTICES.md`, `TRADEMARK.md`.
- README rewritten in English.

## 1.3.6 — 2026-09-20

- Support: Discord and crypto addresses (Support tab). PayPal / Revolut removed.
