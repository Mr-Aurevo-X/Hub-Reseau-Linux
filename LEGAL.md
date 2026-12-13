<!-- lang:fr -->
# Mentions légales — Hub Réseau

**Copyright © 2026 Mr-Aurevo-X.**

Le code source est un logiciel libre sous licence [GPL-3.0-or-later](LICENSE) (résumé non officiel : [LICENSE.fr.md](LICENSE.fr.md)). Noms et logos : [TRADEMARK.md](TRADEMARK.md). Textes complets : [TERMS.md](TERMS.md), [PRIVACY.md](PRIVACY.md), [SECURITY.md](SECURITY.md), [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Conditions d’utilisation (CGU)

1. Hub Réseau est un utilitaire réseau **local-first** pour Linux (GTK 4 / libadwaita).
2. Le logiciel est fourni « en l’état », sans garantie d’aucune sorte (GPL §15–16).
3. Vous êtes seul responsable des sondes, pings et diagnostics que vous lancez.
4. Usage autorisé : personnel ou professionnel sur des systèmes que vous administrez légitimement.
5. Toute copie ou redistribution doit respecter la GPL-3.0-or-later.
6. Pas d’installation automatique : une mise à jour ne s’installe qu’après votre confirmation, dans un terminal visible.

## Vie privée (RGPD)

Mr-Aurevo-X **ne collecte aucune donnée personnelle**. Pas de compte, pas de télémétrie, pas de publicité, pas de revente.

- Stockage local : `~/.config/Mr-Aurevo-X/hubs/reseau/` (préférences, parc, dernier scan).
- **Vérif. versions au démarrage** (Préférences, **désactivée par défaut**, à activer soi-même ; sans elle, aucun appel réseau au démarrage) : GET `api.github.com/repos/Mr-Aurevo-X/Hub-Reseau-Linux/releases` (lecture seule). GitHub peut voir IP / User-Agent selon **sa** politique.
- **Connexions :** lecture locale de la table de sockets (`ss`). Adresses et ports restent sur votre disque. **Aucun envoi**, pas de reverse DNS, pas de réputation en ligne.
- **Diag :** sur action uniquement (bouton Lancer), ping (défaut `1.1.1.1`), DNS (`github.com`, `flathub.org`) et traceroute / mtr depuis cette machine.
- **Scan :** sur action, découverte du LAN **privé** (voisins `ip neigh` + ping `/24`, ports 22/80/443/3389/445, nom inverse des hôtes trouvés via votre résolveur DNS). Pas de nmap, pas de sweep Internet.
- **VPN / proxy :** lecture des profils NetworkManager (VPN / WireGuard) et variables de proxy. Activer / désactiver un profil existant (nmcli, pkexec si besoin). Aucune création de profil.
- **Parc :** machines que **vous** saisissez (ou ajoutez depuis Scan). Sondes TCP / ICMP sur action. Pas de mot de passe stocké, pas d’agent distant.
- Dons : Discord / crypto (in-app), sur clic.

Droit belge.

Contact : dépôt `Mr-Aurevo-X/Hub-Reseau-Linux`.

<!-- lang:en -->
# Legal notice — Hub Réseau

**Copyright © 2026 Mr-Aurevo-X.**

Source code is free software under [GPL-3.0-or-later](LICENSE). Names and logos: [TRADEMARK.md](TRADEMARK.md). Full texts: [TERMS.md](TERMS.md), [PRIVACY.md](PRIVACY.md), [SECURITY.md](SECURITY.md), [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Terms of use

1. Hub Réseau is a **local-first** Linux network utility (GTK 4 / libadwaita).
2. The software is provided “as is”, without warranty of any kind (GPL §§15–16).
3. You are solely responsible for the probes, pings, and diagnostics you run.
4. Permitted use: personal or professional on systems you legitimately administer.
5. Any copy or redistribution must follow GPL-3.0-or-later.
6. No automatic installer: an update is installed only after you confirm it, in a visible terminal.

## Privacy (GDPR)

Mr-Aurevo-X **collects no personal data**. No account, no telemetry, no ads, no resale.

- Local storage: `~/.config/Mr-Aurevo-X/hubs/reseau/` (preferences, fleet, last scan)
- **Startup version check** (Preferences, **off by default**, opt-in; without it, no network call on startup): GET `api.github.com/repos/Mr-Aurevo-X/Hub-Reseau-Linux/releases` (read-only). GitHub may see IP / User-Agent under **its** policy.
- **Connections:** local read of this machine’s socket table (`ss`). No upload, no reverse DNS, no online reputation.
- **Diag:** on action only (Run), ping (default `1.1.1.1`), DNS (`github.com`, `flathub.org`), and traceroute / mtr from this machine.
- **Scan:** on action, **private** LAN discovery (`ip neigh` + `/24` ping, ports 22/80/443/3389/445, reverse DNS of the hosts found through your system resolver). No nmap, no Internet sweep.
- **VPN / proxy:** read NetworkManager profiles (VPN / WireGuard) and proxy env vars. Activate / deactivate an existing profile (nmcli, pkexec if needed). No profile creation.
- **Fleet:** machines **you** enter (or add from Scan). TCP / ICMP probes on action. No stored passwords, no remote agent.
- Donate links on click.

Belgian law.

Contact: repo `Mr-Aurevo-X/Hub-Reseau-Linux`.
