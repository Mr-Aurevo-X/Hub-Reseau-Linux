# Privacy — Hub Réseau for Linux

This page lists exactly what Hub Réseau for Linux (repository `Mr-Aurevo-X/Hub-Reseau-Linux`, Flatpak `org.mraurevox.HubReseau`) sends over the network and what it stores on your computer. It also explains how to remove everything.

## Summary

- The publisher (Mr-Aurevo-X) runs **no server** for this app and receives **no data** from it.
- There is **no telemetry**: no analytics, no crash reporting and no account.
- **By default, the app makes no network connection when it starts.** The network is only used for the items listed below.
- Any connection to the internet reveals at least your **public IP address** to the server it contacts, along with normal HTTP data (time of the request, User-Agent).

## Network connections

### Made automatically

None by default.

### Made only if you turn them on

| When | Host | What is sent | How to turn it off |
|------|------|--------------|--------------------|
| Each time the app starts, only if **Preferences → Updates → Check on startup** is ticked (off by default) | `api.github.com` | A read-only request for the releases of `Mr-Aurevo-X/Hub-Reseau-Linux`, with the User-Agent `HubReseau/<version>`. Nothing is installed. If a newer version exists, a dialog shows the version and its notes. | Untick the option, or set `"auto_update_on_startup": false` in `settings.json` (see below). |

### Made only when you start them

| Feature | What goes over the network |
|---------|----------------------------|
| **Check for updates** button | The same GitHub request as above, once. |
| Installing an update (you confirm it in a terminal) | `wget` or `curl` downloads `org.mraurevox.HubReseau.flatpak` and `INSTALLER-RACCOURCI-FLATPAK.sh` from this repository's releases on `github.com`. The app refuses any other download URL. GitHub then redirects to its release file servers. Then `flatpak install --user` installs the bundle. |
| **Diagnostic** → Run / Export | A ping to the target you type (default `1.1.1.1`). DNS lookups of `github.com` and `flathub.org` through your system resolver. Then `traceroute` or `mtr` to your target, if one of them is installed. |
| **Scan** → Start | Only on private IPv4 ranges (`10/8`, `172.16/12`, `192.168/16`, `169.254/16`), never wider than the `/24` of each local address: <br>• a ping to every address of that `/24` (skipped with "Neighbours only"); <br>• TCP connection attempts to ports 22, 80, 443, 3389 and 445 of the hosts found; <br>• a reverse DNS lookup of each host through your system resolver. |
| **Fleet** → Ping now / Ping all | A TCP connection attempt (port 22, 3389 or 445) or an ICMP ping to the addresses **you** entered. |
| **Network** → Wi-Fi rescan / connect, **VPN** → activate | Done by NetworkManager (`nmcli`) on your behalf. A VPN profile then connects to the server set in that profile. |
| **Support** → Discord | Opens `discord.com` in your browser. The app itself sends nothing. |

### Local only

- **Connections** tab: reads the local socket table (`ss`). Nothing is sent, no reverse DNS, no online reputation lookup.
- **Network**, **Home**: interfaces, routes, DNS servers, traffic counters read locally (`ip`, `/proc`, `resolvectl`, `nmcli`, `bluetoothctl`).

## What is stored on your computer

| Location | Content |
|----------|---------|
| `~/.config/Mr-Aurevo-X/hubs/reseau/` (Flatpak: `~/.var/app/org.mraurevox.HubReseau/config/Mr-Aurevo-X/hubs/reseau/`) | `settings.json` (language, update check on/off, connection allowlist, sidebar state), `fleet.json` (the machines you entered and their last probe results), `last_scan.json` (the last scan result). |
| `~/.config/hub-reseau/theme.json` | The theme chosen in the app settings. |
| `~/.local/share/hub-reseau/` (Flatpak: `~/.var/app/org.mraurevox.HubReseau/data/hub-reseau/` for `launch.log`) | `launch.log` (start-up log). `updates/` holds the update scripts and the downloaded bundle. For a native install from source, this folder also holds the app files. |
| `~/Documents/hub-reseau-*.csv`, `.json`, `.txt` | Exports you request (scan, fleet, connections, diagnostic). |

Passwords are not stored by the app. A Wi-Fi password you type is handed to NetworkManager, which keeps it in its own profile.

The first time it starts, the app copies settings left by older versions (`~/.config/hub-reseau/`, `~/.config/gest-linux-pro/`) into its folder. It reads those old files and never changes them.

## How to remove everything

1. Flatpak: `flatpak uninstall --user --delete-data org.mraurevox.HubReseau`. Native install from source: `bash ~/.local/share/hub-reseau/uninstall.sh`.
2. Delete `~/.config/Mr-Aurevo-X/hubs/reseau/`, `~/.config/hub-reseau/` and `~/.local/share/hub-reseau/`. If you use no other Mr-Aurevo-X app, also delete `~/.config/Mr-Aurevo-X/`.
3. Delete any exports you kept in `~/Documents/`.
4. Changes you made through NetworkManager (Wi-Fi profiles, VPN state) stay in NetworkManager: undo them there.

## Contact

Questions: open an issue on https://github.com/Mr-Aurevo-X/Hub-Reseau-Linux/issues. Security problems: see [SECURITY.md](SECURITY.md).
