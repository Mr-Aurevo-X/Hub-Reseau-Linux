# Security policy — Hub Réseau for Linux

## Supported versions

Only the latest release at <https://github.com/Mr-Aurevo-X/Hub-Reseau-Linux/releases/latest> receives security fixes. Please check that the problem still exists in that release before reporting it.

## Reporting a vulnerability

Please report security problems **privately**, never in a public issue, pull request or Discord message:

1. Open <https://github.com/Mr-Aurevo-X/Hub-Reseau-Linux/security/advisories/new> (repository → **Security** tab → **Report a vulnerability**).
2. Describe the problem, the app version, your distribution and the steps to reproduce. A proof of concept helps, but please do not include other people's data.

What to expect: this is a free project maintained by one person in their spare time. You will get an answer as soon as possible, usually within a few days. Fixes ship as a new release, and you are credited in the release notes if you wish. There is no bug bounty.

## Scope

The app runs host tools and can ask for administrator rights through `pkexec`. These cases matter most:

- a value from outside reaching a command line as an option or as code. Such values include a target you type, a host name, a NetworkManager profile name or SSID, the output of `ip` / `ss` / `nmcli`, or a GitHub release;
- a `pkexec` command other than the two listed below, or with arguments an attacker controls;
- a write outside the folders listed in [`PRIVACY.md`](PRIVACY.md);
- network traffic other than what [`PRIVACY.md`](PRIVACY.md) describes, including a scan outside private ranges;
- the update path accepting a host, repository or file other than this repository's GitHub releases.

Out of scope:
- problems that need an attacker who already runs code as your user or as root;
- the intended features themselves (they do what you ask);
- modified builds from other sources;
- the fact that the Flatpak can run host commands (see below).

## Design notes

- **No shell**: commands are always passed as argument lists, never through a shell (`core/executil.py`, `core/host.py`). The two fixed `sh -c` strings take no user input as code.
- **Validated input**:
  - user-typed targets are checked: IP address or host name only (`core/network_diag.validate_target`, `core/fleet.validate_address`);
  - they are placed after `--` for `ping`, `traceroute` and `mtr`;
  - VPN profiles are switched only by a validated UUID;
  - `nmcli -t` output is parsed with its `\:` escapes (`core/executil.split_terse`).
- **Elevation**: `pkexec` is used for two fixed commands only. One is `ss -H -tuanp` (the admin view of connections). The other is `nmcli connection up|down uuid <UUID>`, as a fallback when NetworkManager refuses without it. Nothing else runs as root.
- **Private ranges only**: the scan is limited to private IPv4 ranges, at most one `/24` per local address (`core/lan_scan.clamp_network`).
- **Updates**:
  - only HTTPS to `api.github.com` / `github.com` paths of this repository (owner `Mr-Aurevo-X` or `MrAurevo`) and GitHub's release servers, with no credentials and no other port (`core/updater._require_allowed_url`);
  - redirects are checked against the same list, plus the address GitHub gives to a transferred repository (`api.github.com/repositories/<number>/releases`), and plain HTTP is refused;
  - versions must be `X.Y.Z`, and texts written into the terminal script are shell-quoted;
  - nothing is installed without your confirmation in a visible terminal.
- **Flatpak sandbox**: the app needs host tools (`ip`, `ss`, `nmcli`, `ping`, `pkexec`), so it has `--talk-name=org.freedesktop.Flatpak` and uses `flatpak-spawn --host`. This is a **sandbox escape by design**: the app can do what your user can do on the host. Its file access is limited to `~/Documents`, `~/.config/hub-reseau` and `~/.local/share/hub-reseau`, and it has no direct D-Bus access. The full list, with a reason for each, is in `packaging/flatpak/org.mraurevox.HubReseau.yml`.
