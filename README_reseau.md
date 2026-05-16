# 🖧 Laboratoire réseau virtualisé sous Linux

Projet personnel réalisé dans le cadre de ma formation **Bac Pro Systèmes Numériques**,  
en préparation d'une alternance **BTS CIEL – Cybersécurité & Réseaux**.

---

## 🎯 Objectif du projet

Mettre en place un environnement réseau virtualisé pour apprendre les bases de l'administration système et réseau dans un environnement isolé et sécurisé.

---

## 🛠 Technologies utilisées

| Outil | Usage |
|---|---|
| **VirtualBox** | Création et gestion des machines virtuelles |
| **Linux (Debian/Ubuntu)** | Système d'exploitation des VMs |
| **Python 3** | Scripting réseau et automatisation |
| **TCP/IP** | Protocoles de communication réseau |
| **HTML / CSS** | Page de documentation du projet |

---

## 🗂 Structure du projet

```
lab-reseau-virtuel/
│
├── network_scanner.py     # Script Python – scanner d'hôtes actifs
├── README.md              # Documentation du projet
└── rapport_scan.txt       # Exemple de rapport généré (optionnel)
```

---

## ⚙️ Mise en place du laboratoire

### 1. Installation de VirtualBox
- Télécharger VirtualBox sur [virtualbox.org](https://www.virtualbox.org)
- Installer et créer deux machines virtuelles (VM1 et VM2)

### 2. Configuration réseau entre les VMs
- Configurer les VMs en mode **réseau interne** dans VirtualBox
- Attribuer des adresses IP statiques :
  - VM1 : `192.168.1.1`
  - VM2 : `192.168.1.2`
- Tester la connectivité avec la commande `ping`

```bash
# Sur VM1, tester la connexion avec VM2
ping 192.168.1.2
```

### 3. Vérification de la configuration réseau

```bash
# Afficher les interfaces réseau
ip addr show

# Afficher la table de routage
ip route

# Tester la connectivité
ping -c 4 192.168.1.2
```

---

## 🐍 Script Python – Scanner réseau

Le script `network_scanner.py` permet de **détecter automatiquement les machines actives** sur un réseau local.

### Fonctionnalités
- Scan de toutes les adresses d'un réseau (ex : `192.168.1.0/24`)
- Détection des hôtes actifs par ping
- Affichage du temps de réponse pour chaque hôte
- Barre de progression en temps réel
- Export du rapport dans un fichier `.txt`

### Utilisation

```bash
# Lancer le scanner
python network_scanner.py

# Exemple de saisie
Entrez l'adresse réseau à scanner : 192.168.1.0/24
```

### Exemple de résultat

```
══════════════════════════════════════════════════
  RÉSULTATS DU SCAN
══════════════════════════════════════════════════
  Réseau scanné : 192.168.1.0/24
  Date          : 15/09/2025 14:32:10
  Durée du scan : 12.4s
  Hôtes actifs  : 2

  IP                 Temps de réponse     Statut
  ─────────────────  ───────────────────  ──────────
  192.168.1.1        2.1 ms               ● Actif
  192.168.1.2        3.8 ms               ● Actif
══════════════════════════════════════════════════
```

---

## 📚 Concepts abordés

| Concept | Description |
|---|---|
| **Adressage IP** | Attribution d'adresses IPv4 statiques |
| **Masque de sous-réseau** | Définition de la plage réseau (`/24`) |
| **Ping / ICMP** | Test de connectivité entre machines |
| **Interfaces réseau** | Configuration sous Linux (`ip addr`, `ip route`) |
| **Scripting Python** | Automatisation avec `subprocess`, `ipaddress` |
| **Virtualisation** | Isolation d'un environnement réseau avec VirtualBox |

---

## 🚀 Prérequis

- Python 3.7 ou supérieur
- VirtualBox installé
- Système Linux recommandé (fonctionne aussi sur Windows)

```bash
# Vérifier la version Python
python --version
```

Aucune bibliothèque externe requise — uniquement la bibliothèque standard Python.

---

## 👩‍💻 Auteure

**Gasmi Sandes**  
Étudiante en BTS CIEL – Cybersécurité & Réseaux (alternance)  
📧 gasmi.sandes.gf@gmail.com

---

## 📄 Licence

MIT — libre d'utilisation et de modification.
