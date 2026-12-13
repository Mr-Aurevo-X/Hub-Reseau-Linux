# Third-party notices — Hub Réseau for Linux

Hub Réseau is licensed under GPL-3.0-or-later (see `LICENSE`).

## Bundled in the Flatpak

The Flatpak `org.mraurevox.HubReseau` ships the app's own Python code and one third-party
component:

| Component | Version | License | Use |
|---|---|---|---|
| psutil | 7.2.2 (built from PyPI, `psutil>=5.9,<8`) | BSD-3-Clause | network counters and system information |

## Provided by the runtime or the system, not bundled

| Component | License | Provided by |
|---|---|---|
| Python 3, GTK 4, libadwaita, GLib, PyGObject, pycairo and their libraries | Python: PSF-2.0; GTK, libadwaita, GLib, PyGObject: LGPL-2.1-or-later; pycairo: LGPL-2.1-only or MPL-1.1; others: see the runtime | Flatpak runtime `org.gnome.Platform` (Flathub), or your distribution's packages for a native install |
| `ip`, `ss` (iproute2), `nmcli` (NetworkManager), `ping` (iputils), `traceroute` / `mtr`, `bluetoothctl` (BlueZ), `pkexec` (polkit) | their own licenses (mostly GPL-2.0-or-later / LGPL) | your Linux system. The app runs them, it does not ship them. |

The Uni-UI kit (`ui_kit/`, interface chrome and theme presets) is Mr-Aurevo-X code under
GPL-3.0-or-later, like the rest of the app.

## psutil 7.2.2

```text
BSD 3-Clause License

Copyright (c) 2009, Jay Loden, Dave Daeschler, Giampaolo Rodola
All rights reserved.

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

 * Redistributions of source code must retain the above copyright notice, this
   list of conditions and the following disclaimer.

 * Redistributions in binary form must reproduce the above copyright notice,
   this list of conditions and the following disclaimer in the documentation
   and/or other materials provided with the distribution.

 * Neither the name of the psutil authors nor the names of its contributors
   may be used to endorse or promote products derived from this software without
   specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND
ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR
ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
(INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON
ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```
