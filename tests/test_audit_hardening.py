# SPDX-License-Identifier: GPL-3.0-or-later
"""Regression tests added by the Linux audit (input validation, nmcli parsing, scan scope)."""

from __future__ import annotations

import ipaddress
import subprocess
import threading
from pathlib import Path

import pytest

from core import executil, fleet, lan_scan, network_ctl, network_diag, vpn_ctl

_ROOT = Path(__file__).resolve().parents[1]


# --- nmcli terse output: ':' and '\' are escaped inside fields -----------------


def test_split_terse_handles_escaped_colons_and_backslashes() -> None:
    assert executil.split_terse(r"Work\: VPN:uuid:vpn::no") == ["Work: VPN", "uuid", "vpn", "", "no"]
    assert executil.split_terse(r"a\\b:c") == ["a\\b", "c"]
    assert executil.split_terse("plain") == ["plain"]
    assert executil.split_terse("") == [""]


def test_parse_connections_keeps_names_with_colons() -> None:
    text = "\n".join(
        [
            r"Bureau\: WG:12345678-1234-1234-1234-1234567890ab:wireguard:wg0:yes",
            r"Client\\VPN:aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee:vpn::no",
        ]
    )
    rows = vpn_ctl.parse_connections(text)
    assert [row.name for row in rows] == ["Bureau: WG", "Client\\VPN"]
    assert rows[0].device == "wg0"
    assert rows[0].active is True
    assert rows[1].uuid == "aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee"


def test_parse_connections_rejects_injected_uuid_field() -> None:
    text = "Evil:--help:wireguard:wg0:yes\nEvil2:$(id):vpn::no"
    assert vpn_ctl.parse_connections(text) == []


def test_set_active_only_ever_passes_validated_uuid(monkeypatch: pytest.MonkeyPatch) -> None:
    calls: list[list[str]] = []

    def fake_run(cmd: list[str], **_kw: object) -> subprocess.CompletedProcess[str]:
        calls.append(list(cmd))
        return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

    monkeypatch.setattr(vpn_ctl.host, "which", lambda _n: "/usr/bin/nmcli")
    monkeypatch.setattr(vpn_ctl.host, "run", fake_run)
    uid = "12345678-1234-1234-1234-1234567890ab"
    vpn_ctl.set_active(f"  {uid}\n", False)
    assert calls == [["nmcli", "connection", "down", "uuid", uid]]
    for bad in ("", "uuid; rm -rf ~", "--ask", f"{uid} extra"):
        with pytest.raises(vpn_ctl.VpnError):
            vpn_ctl.set_active(bad, True)
    assert len(calls) == 1


def test_wifi_list_parses_escaped_ssid(monkeypatch: pytest.MonkeyPatch) -> None:
    def fake_run(cmd: list[str], **_kw: object) -> subprocess.CompletedProcess[str]:
        if cmd[:4] == ["nmcli", "-t", "-f", "WIFI,WIFI-HW"]:
            return subprocess.CompletedProcess(cmd, 0, stdout="enabled:enabled\n", stderr="")
        return subprocess.CompletedProcess(
            cmd, 0, stdout="yes:Cafe\\:Libre:70:WPA2\nno:Home:40:\n", stderr=""
        )

    monkeypatch.setattr(network_ctl.host, "which", lambda _n: "/usr/bin/nmcli")
    monkeypatch.setattr(network_ctl.host, "run", fake_run)
    info = network_ctl.wifi_status()
    assert info["connections"][0] == {
        "active": True,
        "ssid": "Cafe:Libre",
        "signal": "70",
        "security": "WPA2",
    }
    assert info["connections"][1]["ssid"] == "Home"


# --- diagnostic target (user-typed in the Diagnostic page) --------------------


@pytest.mark.parametrize(
    "good", ["1.1.1.1", "example.org", "my-host.lan", "2606:4700:4700::1111", " 9.9.9.9 "]
)
def test_validate_target_accepts_hosts_and_ips(good: str) -> None:
    assert network_diag.validate_target(good) == good.strip()


@pytest.mark.parametrize(
    "bad",
    ["-f", "--help", "-i0.001", "1.1.1.1; id", "$(id)", "a b", "`id`", "host|nc", "x" * 254, "../etc"],
)
def test_validate_target_rejects_options_and_shell_metachars(bad: str) -> None:
    with pytest.raises(network_diag.DiagError):
        network_diag.validate_target(bad)


def test_quick_report_never_runs_with_option_like_target(monkeypatch: pytest.MonkeyPatch) -> None:
    calls: list[list[str]] = []
    monkeypatch.setattr(network_diag.host, "which", lambda _n: "/usr/bin/x")
    monkeypatch.setattr(
        network_diag.host,
        "run",
        lambda cmd, **_kw: calls.append(list(cmd)) or subprocess.CompletedProcess(cmd, 0, "", ""),
    )
    with pytest.raises(network_diag.DiagError):
        network_diag.quick_report("-f")
    with pytest.raises(network_diag.DiagError):
        network_diag.traceroute_lines("--help")
    assert calls == []


def test_ping_and_trace_put_target_after_double_dash(monkeypatch: pytest.MonkeyPatch) -> None:
    calls: list[list[str]] = []
    monkeypatch.setattr(
        network_diag.host, "which", lambda n: None if n == "mtr" else f"/usr/bin/{n}"
    )
    monkeypatch.setattr(
        network_diag.host,
        "run",
        lambda cmd, **_kw: calls.append(list(cmd)) or subprocess.CompletedProcess(cmd, 0, "ok", ""),
    )
    monkeypatch.setattr(network_diag.socket, "getaddrinfo", lambda *_a, **_k: [])
    network_diag.quick_report("192.0.2.7")
    ping = next(c for c in calls if c[0] == "ping")
    trace = next(c for c in calls if c[0] == "traceroute")
    assert ping[-2:] == ["--", "192.0.2.7"]
    assert trace[-2:] == ["--", "192.0.2.7"]


# --- LAN scan never leaves private ranges -------------------------------------


@pytest.mark.parametrize(
    "ip", ["8.8.8.8", "100.64.0.1", "127.0.0.1", "224.0.0.1", "172.32.0.1", "11.0.0.1"]
)
def test_clamp_network_refuses_non_private(ip: str) -> None:
    with pytest.raises(lan_scan.LanScanError):
        lan_scan.clamp_network(ip, 24)


def test_run_scan_only_probes_private_hosts_of_local_slash24() -> None:
    ip_json = (
        '[{"ifname":"eth0","addr_info":[{"family":"inet","local":"10.1.2.3","prefixlen":8}]},'
        '{"ifname":"ppp0","addr_info":[{"family":"inet","local":"203.0.113.9","prefixlen":24}]}]'
    )
    neigh = (
        "8.8.8.8 dev eth0 lladdr aa:bb:cc:dd:ee:ff REACHABLE\n"
        "10.1.2.9 dev eth0 lladdr 11:22:33:44:55:66 STALE\n"
    )
    pinged: list[str] = []
    tcp_hits: list[str] = []
    lock = threading.Lock()

    def ping(ip: str) -> dict:
        with lock:
            pinged.append(ip)
        return {"online": False}

    def tcp(ip: str, _port: int, **_kw: object) -> dict:
        tcp_hits.append(ip)
        return {"online": False}

    hosts = lan_scan.run_scan(
        ip_json=ip_json,
        neigh_text=neigh,
        ping_fn=ping,
        tcp_fn=tcp,
        resolve_name=lambda _ip: "",
        gateway_ip="8.8.8.8",
    )
    net = ipaddress.ip_network("10.1.2.0/24")
    assert len(pinged) == 253  # /8 clamped to /24, minus self/network/broadcast
    for ip in pinged + tcp_hits + [h.ip for h in hosts]:
        assert ipaddress.ip_address(ip) in net
    assert "8.8.8.8" not in {h.ip for h in hosts}


# --- packaging ----------------------------------------------------------------


def test_install_fallback_copies_every_runtime_package() -> None:
    text = (_ROOT / "install.sh").read_text(encoding="utf-8")
    block = text.split("for item in", 1)[1].split("; do", 1)[0]
    for needed in ("main.py", "core", "ui", "ui_kit", "VERSION", "LEGAL.md"):
        assert needed in block.split(), needed


def test_manifest_lists_ui_kit() -> None:
    lines = (_ROOT / "MANIFEST").read_text(encoding="utf-8").split()
    assert "ui_kit/" in lines


# --- ICMP probe (Parc + scan ping sweep) --------------------------------------


def test_probe_icmp_success_is_online() -> None:
    calls: list[list[str]] = []

    def ok(cmd: list[str], **_kw: object) -> subprocess.CompletedProcess[str]:
        calls.append(list(cmd))
        return subprocess.CompletedProcess(cmd, 0, stdout="1 received", stderr="")

    result = fleet.probe_icmp("192.168.1.1", runner=ok)
    assert result["online"] is True
    assert result["error"] == ""
    assert calls[0][-2:] == ["--", "192.168.1.1"]


def test_probe_icmp_failure_and_missing_returncode_are_offline() -> None:
    def fail(cmd: list[str], **_kw: object) -> subprocess.CompletedProcess[str]:
        return subprocess.CompletedProcess(cmd, 1, stdout="0 received", stderr="")

    class NoCode:
        stdout = ""
        stderr = ""
        returncode = None

    assert fleet.probe_icmp("192.168.1.1", runner=fail)["online"] is False
    assert fleet.probe_icmp("192.168.1.1", runner=lambda *_a, **_k: NoCode())["online"] is False


# --- sidebar repaint (GTK 4.24 GPU renderers) --------------------------------


def test_sidebar_css_forces_repaint_of_folded_groups() -> None:
    """Transparent sidebar rows leave dotted trails after a fold/unfold on GTK 4.24.

    The theme must give idle headers/rows a near-invisible background (classes set
    in ``ui/nav.py``), and GTK must parse the whole stylesheet without errors.
    """
    from ui_kit import theme

    css = theme.build_css(theme.merge_colors(theme.load_preset(theme.default_preset_id()), {}))
    assert ".nav-sidebar-root .nav-group-header:not(:hover):not(:active)" in css
    assert ".nav-sidebar-root .nav-subitem row:not(:hover)" in css
    assert "rgba(0, 0, 0, 0.01)" in css
    nav = (_ROOT / "ui" / "nav.py").read_text(encoding="utf-8")
    for cls in ("nav-sidebar-root", "nav-group-header", "nav-subitem"):
        assert f'add_css_class("{cls}")' in nav

    gi = pytest.importorskip("gi")
    gi.require_version("Gtk", "4.0")
    from gi.repository import Gtk

    errors: list[str] = []
    provider = Gtk.CssProvider()
    provider.connect("parsing-error", lambda _p, _s, err: errors.append(err.message))
    provider.load_from_string(css)
    assert errors == []
