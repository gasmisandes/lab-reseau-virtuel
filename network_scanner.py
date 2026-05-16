"""
================================================================
  Laboratoire Réseau Virtualisé – Outil de scan réseau
  Auteur  : Gasmi Sandes
  Projet  : Configuration réseau virtuelle sous VirtualBox/Linux
  Description : Scanner les machines actives sur un réseau local,
                afficher leur IP, tester la connectivité et
                mesurer le temps de réponse (ping).
================================================================
"""

import subprocess
import platform
import ipaddress
import sys
import time
from datetime import datetime

# ── Couleurs terminal ─────────────────────────────────────────
GREEN  = "\033[92m"
RED    = "\033[91m"
YELLOW = "\033[93m"
CYAN   = "\033[96m"
BOLD   = "\033[1m"
RESET  = "\033[0m"
DIM    = "\033[2m"

# ── Fonctions utilitaires ─────────────────────────────────────

def banner():
    print(f"""
{CYAN}{BOLD}
  ╔══════════════════════════════════════════════╗
  ║        SCANNER RÉSEAU LOCAL – v1.0           ║
  ║        Labo réseau virtualisé / Linux        ║
  ╚══════════════════════════════════════════════╝
{RESET}""")


def ping(host: str) -> tuple[bool, float]:
    """
    Envoie un ping vers l'hôte.
    Retourne (succès: bool, temps_ms: float).
    Fonctionne sur Windows et Linux/Mac.
    """
    systeme = platform.system().lower()

    # Paramètres selon l'OS
    if systeme == "windows":
        commande = ["ping", "-n", "1", "-w", "500", host]
    else:
        commande = ["ping", "-c", "1", "-W", "1", host]

    debut = time.time()
    try:
        resultat = subprocess.run(
            commande,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        duree = (time.time() - debut) * 1000  # en millisecondes
        return resultat.returncode == 0, round(duree, 1)
    except Exception:
        return False, 0.0


def valider_reseau(entree: str) -> ipaddress.IPv4Network | None:
    """
    Vérifie que l'adresse réseau saisie est valide.
    Exemple valide : 192.168.1.0/24
    """
    try:
        reseau = ipaddress.IPv4Network(entree, strict=False)
        return reseau
    except ValueError:
        return None


def scanner_reseau(reseau: ipaddress.IPv4Network) -> list[dict]:
    """
    Parcourt toutes les adresses du réseau,
    ping chacune et retourne la liste des hôtes actifs.
    """
    hotes_actifs = []
    total        = reseau.num_addresses - 2  # exclut adresse réseau et broadcast
    traites      = 0

    print(f"\n{DIM}  Scan du réseau : {RESET}{BOLD}{reseau}{RESET}")
    print(f"{DIM}  {total} adresses à tester...{RESET}\n")

    for ip in reseau.hosts():
        adresse = str(ip)
        traites += 1

        # Barre de progression simple
        pct     = int(traites / total * 30)
        barre   = "█" * pct + "░" * (30 - pct)
        print(f"  \r{DIM}[{barre}] {traites}/{total}{RESET}", end="", flush=True)

        actif, temps = ping(adresse)

        if actif:
            hotes_actifs.append({"ip": adresse, "temps_ms": temps})

    print()  # saut de ligne après la barre
    return hotes_actifs


def afficher_resultats(hotes: list[dict], reseau: ipaddress.IPv4Network, debut: float):
    """
    Affiche le rapport final du scan.
    """
    duree_scan = round(time.time() - debut, 1)
    now        = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    print(f"\n{BOLD}{CYAN}{'═' * 50}{RESET}")
    print(f"{BOLD}  RÉSULTATS DU SCAN{RESET}")
    print(f"{BOLD}{CYAN}{'═' * 50}{RESET}")
    print(f"  Réseau scanné : {BOLD}{reseau}{RESET}")
    print(f"  Date          : {now}")
    print(f"  Durée du scan : {duree_scan}s")
    print(f"  Hôtes actifs  : {GREEN}{BOLD}{len(hotes)}{RESET}\n")

    if not hotes:
        print(f"  {YELLOW}Aucun hôte actif détecté sur ce réseau.{RESET}")
    else:
        print(f"  {'IP':<18} {'Temps de réponse':<20} {'Statut'}")
        print(f"  {'─'*17} {'─'*19} {'─'*10}")

        for h in hotes:
            temps_str = f"{h['temps_ms']} ms"
            # Couleur selon le temps de réponse
            if h['temps_ms'] < 10:
                couleur = GREEN
            elif h['temps_ms'] < 50:
                couleur = YELLOW
            else:
                couleur = RED

            print(f"  {BOLD}{h['ip']:<18}{RESET} "
                  f"{couleur}{temps_str:<20}{RESET} "
                  f"{GREEN}● Actif{RESET}")

    print(f"\n{BOLD}{CYAN}{'═' * 50}{RESET}\n")


def exporter_rapport(hotes: list[dict], reseau: ipaddress.IPv4Network):
    """
    Exporte les résultats dans un fichier texte.
    """
    nom_fichier = f"scan_{str(reseau).replace('/', '_')}.txt"
    now         = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    with open(nom_fichier, "w", encoding="utf-8") as f:
        f.write(f"=== RAPPORT DE SCAN RÉSEAU ===\n")
        f.write(f"Réseau  : {reseau}\n")
        f.write(f"Date    : {now}\n")
        f.write(f"Hôtes actifs : {len(hotes)}\n\n")

        if hotes:
            f.write(f"{'IP':<20} {'Temps (ms)'}\n")
            f.write(f"{'─'*20} {'─'*10}\n")
            for h in hotes:
                f.write(f"{h['ip']:<20} {h['temps_ms']} ms\n")
        else:
            f.write("Aucun hôte actif détecté.\n")

    print(f"  {GREEN}✔ Rapport exporté : {nom_fichier}{RESET}\n")


# ── Point d'entrée ────────────────────────────────────────────

def main():
    banner()

    # Saisie du réseau
    print(f"  {DIM}Exemple : 192.168.1.0/24 | 10.0.2.0/24{RESET}\n")

    while True:
        entree = input(f"  {BOLD}Entrez l'adresse réseau à scanner :{RESET} ").strip()
        reseau = valider_reseau(entree)

        if reseau is None:
            print(f"  {RED}✘ Adresse invalide. Exemple correct : 192.168.1.0/24{RESET}\n")
            continue

        if reseau.num_addresses > 256:
            print(f"  {YELLOW}⚠ Réseau trop grand ({reseau.num_addresses} adresses). "
                  f"Limitez-vous à un /24 maximum.{RESET}\n")
            continue

        break

    debut = time.time()
    hotes = scanner_reseau(reseau)
    afficher_resultats(hotes, reseau, debut)

    # Export optionnel
    if hotes:
        choix = input(f"  Exporter le rapport en fichier texte ? (o/n) : ").strip().lower()
        if choix == "o":
            exporter_rapport(hotes, reseau)

    input(f"  {DIM}Appuyez sur Entrée pour quitter...{RESET}")


if __name__ == "__main__":
    main()
