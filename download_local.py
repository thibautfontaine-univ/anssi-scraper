#!/usr/bin/env python3
# =============================================================================
# ANSSI PDF Downloader (Local)
# =============================================================================
# Usage: uv run python download_local.py
# =============================================================================

from pathlib import Path

import httpx

DOWNLOAD_DIR = Path("./downloads")

GUIDES = [
    # Hygiène et bonnes pratiques
    "https://cyber.gouv.fr/sites/default/files/document/anssi-guide-hygiene_informatique-v2.0.pdf",
    # Administration et infrastructure
    "https://cyber.gouv.fr/sites/default/files/document/anssi-guide-admin_securisee_si-v3.0.pdf",
    "https://cyber.gouv.fr/sites/default/files/document/anssi-guide-passerelle_internet_securisee-v3.0.pdf",
    "https://cyber.gouv.fr/sites/default/files/document/anssi-guide-recommandations_securite_architecture_systeme_journalisation.pdf",
    # Systèmes et OS
    "https://cyber.gouv.fr/sites/default/files/document/anssi-guide-recommandations_configuration_systeme_gnu_linux.pdf",
    # Cryptographie et TLS
    "https://cyber.gouv.fr/sites/default/files/document/anssi-guide-tls-v1.2.pdf",
    # Cloud
    "https://cyber.gouv.fr/sites/default/files/document/anssi-guide-openstack_v1-0.pdf",
    # Gestion de crise
    "https://cyber.gouv.fr/sites/default/files/document/anssi-guide-gestion_crise_cyber.pdf",
    "https://cyber.gouv.fr/sites/default/files/document/anssi-guide-remediation.pdf",
    # Nomadisme
    "https://cyber.gouv.fr/sites/default/files/document/anssi-guide-nomadisme-v1.1.pdf",
    # Catalogues
    "https://www.ssi.gouv.fr/uploads/2014/10/anssi-catalogue-guides-notes-techniques.pdf",
    "https://cyber.gouv.fr/sites/default/files/document/20241105_np_anssi_cfssi_catalogue_2025.pdf",
]


def download(url: str) -> bool:
    """Télécharge un PDF."""
    filename = url.split("/")[-1]
    filepath = DOWNLOAD_DIR / filename

    if filepath.exists():
        print(f"⏭️  Skip (existe): {filename}")
        return True

    try:
        with httpx.Client(timeout=60, follow_redirects=True) as client:
            response = client.get(url)
            response.raise_for_status()
            filepath.write_bytes(response.content)
            size_kb = len(response.content) / 1024
            print(f"✅ {filename} ({size_kb:.1f} KB)")
            return True
    except Exception as e:
        print(f"❌ {filename}: {e}")
        return False


def main():
    print("=" * 60)
    print("🚀 ANSSI PDF Downloader")
    print(f"📁 Destination: {DOWNLOAD_DIR.absolute()}")
    print("=" * 60 + "\n")

    DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)

    success = 0
    for i, url in enumerate(GUIDES, 1):
        print(f"[{i}/{len(GUIDES)}] ", end="")
        if download(url):
            success += 1

    print("\n" + "=" * 60)
    print(f"📊 Terminé: {success}/{len(GUIDES)} PDFs téléchargés")
    print(f"📁 Dossier: {DOWNLOAD_DIR.absolute()}")
    print("=" * 60)


if __name__ == "__main__":
    main()
