# Hub Réseau

A local-first network hub for Linux:
- adapters and traffic;
- Wi-Fi, Bluetooth and live connections;
- a workshop fleet;
- a private LAN scan;
- on-demand diagnostics;
- NetworkManager VPN / WireGuard profiles.

Everything runs on your computer, and nothing goes on the network until you click.

[![Latest release](https://img.shields.io/github/v/release/MrAurevo/Hub-Reseau-Linux?style=flat-square&label=&color=e53935)](https://github.com/MrAurevo/Hub-Reseau-Linux/releases/latest)
[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue?style=flat-square)](LICENSE)
![Platform: Linux (Flatpak)](https://img.shields.io/badge/platform-Linux%20(Flatpak)-informational?style=flat-square)

> Work in progress: still in development.

![Hub Réseau: home page](docs/screenshots/home.png)

*Home page. Example screenshot: all the data shown is made up, nothing in it is real.*

![Hub Réseau: fleet page](docs/screenshots/fleet.png)

*Fleet page. Example screenshot: all the data shown is made up, nothing in it is real.*

## Features

- **Home**: host name, interfaces, default route, DNS (systemd stub vs upstream servers), Wi-Fi, VPN, fleet and last scan at a glance.
- **Network**:
  - adapters with live traffic;
  - Wi-Fi (on/off, rescan, connect, forget);
  - Bluetooth (on/off);
  - the connection table (`ss`), with a local allowlist and CSV export.
- **Fleet**: machines you enter yourself (name, address, declared OS, location, tags). TCP or ICMP probes on demand, CSV / JSON export and JSON import.
- **Scan**: discovery of your **private** LAN only (neighbour table, optional ping of the local `/24`, common ports 22/80/443/3389/445). You can add the hosts found to the fleet.
- **Diagnostic**: ping, DNS check, listening ports and traceroute / mtr to a target you choose, with a text export.
- **VPN / proxy**: turn an existing NetworkManager VPN or WireGuard profile on or off, and see the proxy settings.
- French and English interface, chosen in the app.
- No account, no telemetry. No nmap, no Wake-on-LAN, no VPN profile creation.

## Install (Flatpak)

Flatpak is the only release format. Get the bundle from [Releases](https://github.com/MrAurevo/Hub-Reseau-Linux/releases/latest). The app is not on Flathub.

You need [Flatpak](https://flatpak.org/setup/). The first install fetches the GNOME 51 runtime from Flathub.

```bash
rm -f org.mraurevox.HubReseau.flatpak
wget --no-continue -O org.mraurevox.HubReseau.flatpak \
  https://github.com/MrAurevo/Hub-Reseau-Linux/releases/download/v1.3.8/org.mraurevox.HubReseau.flatpak
flatpak install --user -y --reinstall ./org.mraurevox.HubReseau.flatpak
wget --no-continue -O INSTALLER-RACCOURCI-FLATPAK.sh \
  https://github.com/MrAurevo/Hub-Reseau-Linux/releases/download/v1.3.8/INSTALLER-RACCOURCI-FLATPAK.sh
bash ./INSTALLER-RACCOURCI-FLATPAK.sh
flatpak run org.mraurevox.HubReseau
```

The app reads your network with your system's own tools (`ip`, `ss`, `nmcli`, `ping`, `bluetoothctl`, and `traceroute` or `mtr` if installed), through `flatpak-spawn --host`. This means the Flatpak can run commands on your system as your user. Each permission and its reason are listed in [`packaging/flatpak/org.mraurevox.HubReseau.yml`](packaging/flatpak/org.mraurevox.HubReseau.yml). Some actions ask for your password through `pkexec`.

Uninstall: `flatpak uninstall --user --delete-data org.mraurevox.HubReseau`.

## Privacy

- No telemetry, no account, no analytics.
- **No network connection at startup by default.** The GitHub update check is off. If you turn it on in **Preferences → Updates**, the app asks `api.github.com` for new releases at each start.
- Diagnostic, Scan, Fleet probes and Wi-Fi / VPN actions use the network only when you click them, and only towards the targets you choose. The scan never leaves private ranges.
- Settings, fleet and last scan stay in `~/.config/Mr-Aurevo-X/hubs/reseau/` (Flatpak: under `~/.var/app/org.mraurevox.HubReseau/`). Exports go to `~/Documents`.

[PRIVACY.md](PRIVACY.md) lists every host and every file, and explains how to remove everything.

## Build from source

You need `flatpak` and `flatpak-builder`. The script installs the GNOME 51 runtime and SDK from Flathub if needed:

```bash
bash packaging/build-flatpak.sh
flatpak install --user -y --reinstall dist/org.mraurevox.HubReseau.flatpak
```

For development, you can run the app from the source tree and run the tests. This needs Python 3.10+, PyGObject, GTK 4, libadwaita and psutil from your distribution:

```bash
bash LANCER.sh
python3 -m pytest -q
```

## Support the project

If the app saves you time, you can support the author: https://mraurevo.com/#support. Donations are voluntary and are not a license fee. They do not buy support, updates or any right; see [TERMS.md](TERMS.md).

## Security

Please report vulnerabilities privately: see [SECURITY.md](SECURITY.md).

## Contributing

Issues are welcome (bugs, ideas). Pull requests are not accepted.

## Disclaimer

> [!IMPORTANT]
> **Provided as is, without warranty of any kind.** You use it at your own risk. To the extent permitted by law, the author is not liable for any damage or loss of data.
>
> **The only official downloads are the [releases of this repository](https://github.com/MrAurevo/Hub-Reseau-Linux/releases).** The author is not responsible for copies, modified versions or downloads offered anywhere else.

## License

Hub Réseau is free software under the GNU General Public License, version 3 or later: GPL-3.0-or-later, see [LICENSE](LICENSE) (unofficial French summary: [LICENSE.fr.md](LICENSE.fr.md)). See also:
- [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for third-party components;
- [TRADEMARK.md](TRADEMARK.md) for the name and logo;
- [TERMS.md](TERMS.md) for the terms of use.


Copyright © 2026 Mr-Aurevo-X

---

https://mraurevo.com
