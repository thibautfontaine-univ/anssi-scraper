# ANSSI PDF Scraper

Outil de téléchargement des guides de cybersécurité publiés par l'ANSSI (Agence Nationale de la Sécurité des Systèmes d'Information).

## Description

Ce projet permet de récupérer automatiquement les guides PDF disponibles sur le portail [messervices.cyber.gouv.fr](https://messervices.cyber.gouv.fr). Il inclut plus de 120 guides couvrant des sujets variés : administration sécurisée, Active Directory, cloud, cryptographie, gestion de crise cyber, etc.

## Scripts disponibles

| Script | Description | Dépendances |
|--------|-------------|-------------|
| `scrape_anssi.py` | Version légère sans navigateur headless | `httpx` |
| `scrape_windows.py` | Version avec Playwright (meilleur rendu JS) | `httpx`, `playwright` |
| `download_local.py` | Téléchargement direct d'une liste de PDFs | `httpx` |

## Installation

```bash
# Créer un environnement virtuel
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
# ou
.venv\Scripts\activate     # Windows

# Installer les dépendances
pip install httpx

# Pour la version Playwright (optionnel)
pip install playwright
playwright install chromium
```

Avec [uv](https://github.com/astral-sh/uv) :

```bash
uv run python scrape_anssi.py
```

## Utilisation

### Version simple (recommandée)

```bash
python scrape_anssi.py
```

### Version Playwright (Windows)

```bash
python scrape_windows.py
```

### Téléchargement direct

```bash
python download_local.py
```

## Sortie

Les PDFs sont téléchargés dans le dossier `./downloads/`. Un fichier `_pdf_urls.txt` contenant la liste des URLs est également généré.

## Thèmes couverts

- Administration sécurisée des SI
- Active Directory et journalisation
- Architecture et cloisonnement réseau
- Cloud et virtualisation (OpenStack, VMware, Docker)
- Cryptographie et TLS
- Gestion de crise et remédiation
- Nomadisme et télétravail
- Systèmes industriels (OT/ICS)
- DevSecOps et développement sécurisé
- Et bien d'autres...

## Licence

Usage personnel et éducatif. Les guides ANSSI restent la propriété de l'ANSSI.
