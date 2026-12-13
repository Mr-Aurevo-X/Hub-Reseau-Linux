© 2026 Mr-Aurevo-X — GPL-3.0-or-later

### Mentions légales (CGU / RGPD)

Hub Réseau est **local-first** : pas de compte, pas de télémétrie, aucune collecte par Mr-Aurevo-X.

**CGU :** logiciel fourni « en l’état ». Vous êtes responsable des sondes, pings et diagnostics. Redistribution sous GPL-3.0-or-later. Pas d’install automatique : la vérif. GitHub n’affiche que des commandes à copier-coller.

**RGPD :** données sur votre disque (`~/.config/Mr-Aurevo-X/hubs/reseau/`, `~/.local/share/hub-reseau/`).  
Exception : si les mises à jour sont activées, GitHub reçoit un GET sur `Hub-Reseau-Linux/releases` (IP / User-Agent). Désactivée par défaut (à activer dans Préférences).

Connexions : table `ss` locale, aucun envoi. Scan : LAN privé, sur action. Diag : ping / DNS / traceroute sur action. Parc : JSON local + sonde TCP/ICMP. VPN : profils NetworkManager existants uniquement (pas de création). Pas de WOL, pas de nmap.

Texte complet : **LEGAL.md** joint à cette release, et dans l’app (mentions légales).
