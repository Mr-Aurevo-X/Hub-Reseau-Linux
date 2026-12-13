# Audit Linux — Hub Réseau 1.3.6

Branche `verif/linux-audit`, décembre 2026. Machine : CachyOS, Python 3.14, GTK 4 / libadwaita 1.10 (hôte) ; Flatpak runtime GNOME 49.

## Vérifié en lançant

| Quoi | Résultat |
| --- | --- |
| venv + `requirements.txt` | OK (`--system-site-packages`, PyGObject vient de la distro) |
| `bash install.sh --skip-deps` (HOME isolé) | OK avec rsync ; **sans rsync : app non lançable** → corrigé |
| `bash packaging/build-flatpak.sh` / `make flatpak` | OK, bundle `dist/org.mraurevox.HubReseau{,-1.3.6}.flatpak` ; `desktop-file-validate` et `appstreamcli validate` passent |
| Tests | 112 existants + 37 ajoutés = **149 OK** |
| App native (Wayland) | les 6 écrans s'ouvrent et se remplissent : Accueil, Réseau (Adaptateurs / Wi-Fi / Connexions), Parc, Scan, Diagnostic, VPN / proxy |
| App dans la sandbox Flatpak (permissions réduites) | les 6 écrans OK ; `nmcli`, `ip`, `ss`, `ping` via `flatpak-spawn --host` OK ; export vers `~/Documents` OK ; script de MAJ dans `~/.local/share/hub-reseau/updates` OK |
| Diagnostic | ping, DNS, ports en écoute, export TXT OK ; cible `-f` refusée avec message |
| Scan « voisins seuls » | OK, limité aux /24 privés locaux |
| Sonde ICMP du Parc | **toujours « hors ligne » avant correctif** → corrigé, vérifiée sur la passerelle |
| « 100 % local » | `strace -e connect` au lancement, prefs sans la clé (nouveau défaut) : **aucune connexion INET**. Après opt-in : 1 seule connexion (GitHub). Seules les actions explicites (diagnostic, sondes) ouvrent sinon des sockets réseau |

Non exercés (pour ne pas toucher la config réseau de l'hôte) : activer/couper un VPN, Wi-Fi on/off/connexion/oubli, Bluetooth on/off, ping /24 complet, pkexec. Ils sont couverts par des tests unitaires (argv exact, UUID validé).

## Corrigé sur cette branche

1. **Sonde ICMP toujours hors ligne** (`core/fleet.py`) : `int(returncode or 1)` transformait le succès 0 en 1. Effet : la sonde ICMP du Parc et le balayage ping du Scan (qui la réutilise) ne trouvaient jamais d'hôte.
2. **Cible du Diagnostic non validée** (`core/network_diag.py`) : la saisie allait telle quelle à `ping` sans `--` (`-f`, `-i0.001`… lus comme options). Désormais, seuls une IP ou un nom d'hôte sont acceptés, et toujours placés après `--` (ping, traceroute, mtr, sonde du Parc).
3. **Parsing `nmcli -t`** (`core/executil.split_terse`) : `\:` et `\\` n'étaient pas gérés. Un profil VPN/WireGuard ou un SSID contenant `:` disparaissait de la liste. L'oubli Wi-Fi passe maintenant par `connection delete id <nom>`.
4. **`install.sh` sans rsync** : `ui_kit/` (et `INSTALLER-RACCOURCI-FLATPAK.sh`) n'étaient pas copiés, donc `ModuleNotFoundError` au lancement. Par ailleurs, `MANIFEST` ne listait pas `ui_kit/` et portait encore le nom « Gest_Linux_Pro ».
5. **Permissions Flatpak** (voir plus bas) : réduites et commentées dans le manifest.
6. **Vérif MAJ GitHub en opt-in** : `auto_update_on_startup` vaut `False` par défaut, aucun appel réseau au lancement. Test : `tests/test_update_opt_in.py`.

Tests ajoutés (`tests/test_audit_hardening.py`) :
- parsing des connexions/SSID échappés ;
- `set_active` ne passe qu'un UUID validé ;
- cibles de diagnostic rejetées (options, métacaractères shell) ;
- `--` présent dans les commandes ping et traceroute ;
- le scan ne sort jamais des plages privées (/8 réduit à /24, IP publiques et voisins hors LAN ignorés) ;
- sonde ICMP ;
- copie de secours d'`install.sh` et `MANIFEST`.

## Manifest Flatpak

Les `finish-args` sont passés de 14 à 9, avec une justification commentée pour chacun.

| Gardé | Pourquoi |
| --- | --- |
| `--share=ipc`, `--socket=wayland`, `--socket=fallback-x11`, `--device=dri` | affichage GTK |
| `--share=network` | sondes TCP (Parc, ports du Scan), DNS du Diagnostic, vérif MAJ GitHub optionnelle |
| `--talk-name=org.freedesktop.Flatpak` | `flatpak-spawn --host` pour `ip`, `ss`, `nmcli`, `ping`, `traceroute`/`mtr`, `bluetoothctl`, `pkexec`. **C'est une sortie de sandbox par conception** : l'app a de fait les droits de l'utilisateur sur l'hôte. |
| `--filesystem=xdg-documents` | exports CSV / JSON / TXT |
| `--filesystem=xdg-data/hub-reseau:create` | scripts de MAJ exécutés côté hôte + copie de LEGAL.md |
| `--filesystem=xdg-config/hub-reseau:create` | thème choisi dans Réglages (`ui_kit` écrit `~/.config/hub-reseau/theme.json`) |

Retirés :
- `--filesystem=host` ;
- `org.freedesktop.Notifications` (aucune notification) ;
- `PolicyKit1` et `systemd1` (pkexec tourne sur l'hôte) ;
- `--socket=system-bus` et `--socket=session-bus` (bus non filtrés ; l'app ne parle jamais D-Bus directement).

**À relire avant une release** : les utilisateurs verront les permissions changer à la mise à jour.

L'app-id `org.mraurevox.HubReseau` est cohérent partout : manifest, .desktop, metainfo, icônes, updater.

## Reste à faire / à décider

### Décisions produit (non modifiées)
- **Runtime GNOME 49 en fin de vie** : Flathub l'indique comme EOL depuis octobre 2026. Les runtimes 50 et 51 sont disponibles. Passer à 51 (aligné sur les autres hubs ?) demande de rebuild, retester et mettre à jour le README (« runtime GNOME 49 »). Question posée à l'orchestrateur, restée sans réponse : on n'a rien changé.
- **Vérif MAJ GitHub : désormais opt-in** (décision utilisateur, corrigé sur cette branche). Désactivée au premier lancement et pour les prefs sans la clé ; la case reste dans Préférences ; la vérif tourne hors fil UI (timeout HTTP 15 s). README, metainfo, LEGAL, RGPD et notes publiques sont à jour.
  Limite : un ancien `settings.json` réécrit par `save_settings` contient déjà `"auto_update_on_startup": true` sans que l'utilisateur l'ait choisi. Ce `true` explicite est conservé : il faudrait une migration pour le remettre à `false`.
- **Scan limité au /24 de l'IP locale** : sur un réseau /23 (le cas ici : `192.168.129.2/23`, passerelle `192.168.128.1`), la passerelle et la moitié du LAN sont hors scan. C'est un choix de sécurité volontaire (`_MAX_PREFIX = 24`) ; on pourrait au moins inclure la passerelle par défaut.

### Releases (Flatpak uniquement)
Chemins de release non-Flatpak encore présents (signalés, pas développés) :
- `make dist` (tarball, nommé `Gest_Linux_Pro-<version>.tar.gz`) ;
- `make deb` + `packaging/build-deb.sh` ;
- l'install native `install.sh` / `uninstall.sh`. Le README ne la présente plus comme méthode d'installation (seul `LANCER.sh` y figure, pour le dev), mais les scripts sont toujours là.

À supprimer ou à rétrograder en « dev local uniquement ». `LANCER.sh` (dev) peut rester.

### Sécurité (à noter, pas de faille exploitable trouvée)
- Pas de `shell=True`. Tous les appels passent un argv. Les deux `sh -c` sont figés (`command -v "$1"` avec argument séparé, `printf ok`).
- Élévations `pkexec` : argv fixe `ss -H -tuanp` (bouton « Scanner » en admin) et `nmcli connection up|down uuid <UUID validé>` (repli VPN). Pas d'autre élévation.
- Mot de passe Wi-Fi passé en argument à `nmcli` : il est visible un instant dans `ps` sur l'hôte. On pourrait passer par `nmcli --ask` / un fichier `passwd-file`.
- MAJ : URL limitée par allowlist (HTTPS, dépôt et CDN GitHub), version en semver, notes passées par shell-quote. Mais le `.flatpak` téléchargé n'a **ni somme de contrôle ni signature** : la confiance repose uniquement sur TLS et GitHub.
- Build Flatpak : `pip install psutil` avec réseau pendant le build, sans hash ni version figée. Build non reproductible (refusé tel quel par Flathub ; non bloquant ici).
- Historique git (28 commits, toutes branches) : **aucun secret** (clés WireGuard, clés privées, jetons, mots de passe). Aucun chemin personnel ni IP réelle dans les fichiers suivis.

### Cohérence
- Version **1.3.6** identique : VERSION, metainfo (`<release version="1.3.6">`), README, release GitHub `v1.3.6` (assets `.flatpak`, raccourci, LEGAL).
- **Le tag `v1.3.6` ne pointe pas sur `main`** : `main` a un commit de plus, mais il ne touche que le README.
- **Licence et fichiers légaux alignés sur l'app Windows `Hub-Reseau`** (corrigé sur cette branche) :
  - GPL-3.0-or-later partout : LICENSE (texte complet, identique à la référence), LICENSE.fr.md, NOTICE, COPYRIGHT, LEGAL.md, textes in-app `ui_kit/legal/`, SPDX de tous les `.py` et `.sh`, `project_license` du metainfo, badge du README ;
  - PRIVACY.md, SECURITY.md, TERMS.md, TRADEMARK.md et THIRD_PARTY_NOTICES.md (psutil BSD-3-Clause) sont adaptés à l'app Linux : Flatpak, chemins XDG, appels réseau réels, vérif MAJ opt-in ;
  - ces fichiers sont copiés dans le Flatpak ;
  - aucune version Linux n'a été publiée sous PolyForm (vérifié dans l'historique), donc pas de clause « versions antérieures » ;
  - README réécrit en anglais sur le modèle du README Windows.
- **Topic GitHub `polyform-noncommercial`** : il contredit la GPL-3.0-or-later. Je n'ai rien changé sur GitHub, à retirer par le propriétaire du dépôt.
- `Mr-Aurevo-X/linux-flatpak-releases` (lecture seule) :
  - son README présente l'app sous « Gest Linux Pro », avec un lien vers `Mr-Aurevo-X/Gest_Linux_Pro`, qui renvoie **404** ;
  - il contient `LEGAL-Gest-Linux-Pro.md` mais pas de `LEGAL-Hub-Reseau.md`, que `packaging/sync-public-readmes.sh` est censé y pousser.
- `packaging/public-readme-*.md.in` pointent vers `Mr-Aurevo-X/Hub-Reseau` (un autre dépôt, qui existe) sous le libellé « Gest_Linux_Pro ».
- `Makefile` : `APP_NAME := Gest_Linux_Pro`.
- `docs/superpowers/` décrit « Gest v2 » (paquets pacman/apt, console de jobs), ce qui n'est pas le périmètre de cette app. Doc périmée.
- `graphify-out/` (1,1 Mo, artefact d'outil) est versionné.

### Divers
- Avertissement GTK au lancement : `Theme parser error: No property named "max-width"` (CSS du kit d'interface).
- `probe_history` (historique des sondes) est perdu au rechargement du parc : `_normalize_machine` ne le conserve pas.
- Environnement : sur la partition NTFS3 (`BackPasUp`), `pytest` bloque en écrivant `.pytest_cache`. Ça marche avec `-p no:cacheprovider` ou sur un disque ext4/btrfs.
