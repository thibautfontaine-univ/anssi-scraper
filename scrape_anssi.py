#!/usr/bin/env python3
# =============================================================================
# ANSSI PDF Scraper (sans Playwright)
# =============================================================================
# Usage: uv run python scrape_anssi.py
# =============================================================================

import re
from pathlib import Path

import httpx

DOWNLOAD_DIR = Path("./downloads")

# URLs des pages guides (extraites du catalogue)
GUIDE_PAGES = [
    "https://messervices.cyber.gouv.fr/guides/mise-en-oeuvre-securisee-dun-serveur-windows",
    "https://messervices.cyber.gouv.fr/guides/la-supervision-de-securite-piloter-un-projet-de-supervision",
    "https://messervices.cyber.gouv.fr/guides/la-supervision-de-securite-les-cles-de-decision",
    "https://messervices.cyber.gouv.fr/guides/architecture-securisee-de-si",
    "https://messervices.cyber.gouv.fr/guides/infrastructure-de-gestion-de-cles-igc",
    "https://messervices.cyber.gouv.fr/guides/zero-trust",
    "https://messervices.cyber.gouv.fr/guides/modele-zero-trust",
    "https://messervices.cyber.gouv.fr/guides/approche-ssi-pour-linternet-des-objets-industriels",
    "https://messervices.cyber.gouv.fr/guides/selection-dun-logiciel-libre",
    "https://messervices.cyber.gouv.fr/guides/la-cybersecurite-des-systemes-industriels",
    "https://messervices.cyber.gouv.fr/guides/hygiene-numerique-des-telephones-mobiles",
    "https://messervices.cyber.gouv.fr/guides/lhomologation-de-securite-des-systemes-dinformation",
    "https://messervices.cyber.gouv.fr/guides/donnees-traitements-sensibles",
    "https://messervices.cyber.gouv.fr/guides/developper-la-confiance-dans-lia-par-une-approche-par-les-risques-cyber",
    "https://messervices.cyber.gouv.fr/guides/bases-de-donnees-relationnelles",
    "https://messervices.cyber.gouv.fr/guides/se-proteger-des-fuites-de-donnees",
    "https://messervices.cyber.gouv.fr/guides/automatisation-de-la-gestion-des-certificats-avec-acme",
    "https://messervices.cyber.gouv.fr/guides/recommandations-pour-les-architectures-des-interconnexions-multiniveaux",
    "https://messervices.cyber.gouv.fr/guides/recommandations-relatives-aux-architectures-des-services-dns",
    "https://messervices.cyber.gouv.fr/guides/cyberdico-quest-ce-que-cest",
    "https://messervices.cyber.gouv.fr/guides/recommandations-pour-lhebergement-des-si-sensibles-dans-le-cloud",
    "https://messervices.cyber.gouv.fr/guides/securisation-dune-infrastructure-vmware",
    "https://messervices.cyber.gouv.fr/guides/recommandations-de-deploiement-dun-service-iaas-openstack-secnumcloud",
    "https://messervices.cyber.gouv.fr/guides/recommandations-de-securite-pour-un-systeme-dia-generative",
    "https://messervices.cyber.gouv.fr/guides/cyberattaques-et-remediation-la-remediation-du-tier-0-active-directory",
    "https://messervices.cyber.gouv.fr/guides/cyberattaques-et-remediation-piloter-la-remediation",
    "https://messervices.cyber.gouv.fr/guides/devsecops",
    "https://messervices.cyber.gouv.fr/guides/virtualisation",
    "https://messervices.cyber.gouv.fr/guides/cyberattaques-et-remediation-les-cles-de-decision",
    "https://messervices.cyber.gouv.fr/guides/avis-de-lanssi-sur-la-migration-vers-la-cryptographie-post-quantique-0",
    "https://messervices.cyber.gouv.fr/guides/fondamentaux-sauvegarde-systemes-dinformation",
    "https://messervices.cyber.gouv.fr/guides/recommandations-pour-ladministration-securisee-des-si-reposant-sur-ad",
    "https://messervices.cyber.gouv.fr/guides/mise-en-oeuvre-securisee-dun-cms",
    "https://messervices.cyber.gouv.fr/guides/recommandations-pour-le-reconditionnement-des-ordinateurs-de-bureau-ou-portables",
    "https://messervices.cyber.gouv.fr/guides/denis-de-service-distribues-ddos",
    "https://messervices.cyber.gouv.fr/guides/les-mesures-cyber-preventives-prioritaires",
    "https://messervices.cyber.gouv.fr/guides/sauvegarde-des-systemes-dinformation",
    "https://messervices.cyber.gouv.fr/guides/avis-de-lanssi-sur-la-migration-vers-la-cryptographie-post-quantique",
    "https://messervices.cyber.gouv.fr/guides/recommandations-de-configuration-des-commutateurs-et-pare-feux-siemens-scalance",
    "https://messervices.cyber.gouv.fr/guides/recommandations-de-configuration-des-commutateurs-et-pare-feux-hirschmann",
    "https://messervices.cyber.gouv.fr/guides/recommandations-de-securite-pour-larchitecture-dun-systeme-de-journalisation",
    "https://messervices.cyber.gouv.fr/guides/securiser-la-journalisation-dans-un-environnement-microsoft-active-directory",
    "https://messervices.cyber.gouv.fr/guides/anticiper-et-gerer-sa-communication-de-crise-cyber",
    "https://messervices.cyber.gouv.fr/guides/crise-cyber-les-cles-dune-gestion-operationnelle-et-strategique",
    "https://messervices.cyber.gouv.fr/guides/recommandations-relatives-lauthentification-multifacteur-et-aux-mots-de-passe",
    "https://messervices.cyber.gouv.fr/guides/recommandations-pour-les-architectures-des-si-sensibles-ou-dr",
    "https://messervices.cyber.gouv.fr/guides/recommandations-relatives-la-securite-des-systemes-dobjets-connectes",
    "https://messervices.cyber.gouv.fr/guides/recommandations-relatives-ladministration-securisee-des-si",
    "https://messervices.cyber.gouv.fr/guides/securiser-un-site-web",
    "https://messervices.cyber.gouv.fr/guides/recommandations-pour-une-configuration-securisee-dun-pare-feu-stormshield-network",
    "https://messervices.cyber.gouv.fr/guides/mecanismes-cryptographiques",
    "https://messervices.cyber.gouv.fr/guides/la-cybersecurite-pour-les-tpepme-en-treize-questions",
    "https://messervices.cyber.gouv.fr/guides/recommandations-de-securite-relatives-au-deploiement-de-conteneurs-docker",
    "https://messervices.cyber.gouv.fr/guides/recommandations-pour-la-protection-des-systemes-dinformation-essentiels",
    "https://messervices.cyber.gouv.fr/guides/doctrine-de-detection-pour-les-systemes-industriels",
    "https://messervices.cyber.gouv.fr/guides/cybersecurite-toutes-les-communes-et-intercommunalites-sont-concernees",
    "https://messervices.cyber.gouv.fr/guides/organiser-un-exercice-de-gestion-de-crise-cyber",
    "https://messervices.cyber.gouv.fr/guides/recommandations-pour-la-securisation-de-la-mise-en-oeuvre-du-protocole-openid-connect",
    "https://messervices.cyber.gouv.fr/guides/attaques-par-rancongiciels-tous-concernes",
    "https://messervices.cyber.gouv.fr/guides/regles-de-programmation-pour-le-developpement-securise-de-logiciels-en-langage-c",
    "https://messervices.cyber.gouv.fr/guides/profil-de-fonctionnalites-et-de-securite-sas-et-station-blanche-reseaux-non-classifies",
    "https://messervices.cyber.gouv.fr/guides/recommandations-relatives-linterconnexion-dun-si-internet",
    "https://messervices.cyber.gouv.fr/guides/regles-de-programmation-pour-le-developpement-dapplications-securisees-en-rust",
    "https://messervices.cyber.gouv.fr/guides/recommandations-de-securite-relatives-tls",
    "https://messervices.cyber.gouv.fr/guides/securisation-des-systemes-de-controle-dacces-physique-et-videoprotection",
    "https://messervices.cyber.gouv.fr/guides/securite-numerique-des-collectivites-territoriales-lessentiel-de-la-reglementation",
    "https://messervices.cyber.gouv.fr/guides/maitrise-du-risque-numerique-latout-confiance",
    "https://messervices.cyber.gouv.fr/guides/recommandations-pour-une-utilisation-securisee-de-zed",
    "https://messervices.cyber.gouv.fr/guides/exigences-de-securite-materielles",
    "https://messervices.cyber.gouv.fr/guides/bonnes-pratiques-lusage-des-professionnels-en-deplacement",
    "https://messervices.cyber.gouv.fr/guides/recommandations-de-securite-relatives-un-systeme-gnulinux",
    "https://messervices.cyber.gouv.fr/guides/cartographie-du-systeme-dinformation",
    "https://messervices.cyber.gouv.fr/guides/agilite-et-securite-numeriques-methode-et-outils-lusage-des-equipes-projet",
    "https://messervices.cyber.gouv.fr/guides/recommandations-sur-le-nomadisme-numerique",
    "https://messervices.cyber.gouv.fr/guides/la-methode-ebios-risk-manager-le-guide",
    "https://messervices.cyber.gouv.fr/guides/recommandations-de-deploiement-du-protocole-8021x",
    "https://messervices.cyber.gouv.fr/guides/protection-du-potentiel-scientifique-et-technique-de-la-nation",
    "https://messervices.cyber.gouv.fr/guides/recommandations-pour-choisir-des-pare-feux-maitrises-dans-les-zones-exposees-internet",
    "https://messervices.cyber.gouv.fr/guides/recommandations-pour-la-mise-en-place-de-cloisonnement-systeme",
    "https://messervices.cyber.gouv.fr/guides/mise-en-oeuvre-des-fonctionnalites-de-securite-de-windows-10-reposant-sur-la",
    "https://messervices.cyber.gouv.fr/guides/bonnes-pratiques-pour-lacquisition-et-lexploitation-de-noms-de-domaine",
    "https://messervices.cyber.gouv.fr/guides/restreindre-la-collecte-de-donnees-sous-windows-10",
    "https://messervices.cyber.gouv.fr/guides/guide-delaboration-dune-charte-dutilisation-des-moyens-informatiques-et-des-outils",
    "https://messervices.cyber.gouv.fr/guides/elections-legislatives-candidats-assurez-votre-securite-numerique",
    "https://messervices.cyber.gouv.fr/guides/recommandations-pour-une-utilisation-securisee-de-cryhod",
    "https://messervices.cyber.gouv.fr/guides/guide-dhygiene-informatique",
    "https://messervices.cyber.gouv.fr/guides/guide-des-bonnes-pratiques-de-linformatique",
    "https://messervices.cyber.gouv.fr/guides/mettre-en-oeuvre-une-politique-de-restrictions-logicielles-sous-windows",
    "https://messervices.cyber.gouv.fr/guides/la-tele-assistance-securisee",
    "https://messervices.cyber.gouv.fr/guides/la-cybersecurite-des-systemes-industriels-etude-de-cas-sur-un-tunnel-routier",
    "https://messervices.cyber.gouv.fr/guides/crypto-le-webdoc",
    "https://messervices.cyber.gouv.fr/guides/guide-des-bonnes-pratiques-de-securite-informatique-bord-des-navires",
    "https://messervices.cyber.gouv.fr/guides/recommandations-et-methodologie-pour-le-nettoyage-dune-politique-de-filtrage-reseau",
    "https://messervices.cyber.gouv.fr/guides/securiser-un-environnement-dexecution-java-sous-windows",
    "https://messervices.cyber.gouv.fr/guides/recommandations-de-securite-pour-les-architectures-basees-sur-vmware-vsphere-esxi",
    "https://messervices.cyber.gouv.fr/guides/recommandations-pour-la-securisation-dun-commutateur-de-desserte",
    "https://messervices.cyber.gouv.fr/guides/referentiel-dexigences-de-securite-pour-les-prestataires-dintegration-et-de",
    "https://messervices.cyber.gouv.fr/guides/recommandations-de-securite-relatives-ipsec",
    "https://messervices.cyber.gouv.fr/guides/securiser-son-ordiphone",
    "https://messervices.cyber.gouv.fr/guides/recommandations-de-configuration-materielle-de-postes-clients-et-serveurs-x86",
    "https://messervices.cyber.gouv.fr/guides/comprendre-et-anticiper-les-attaques-ddos",
    "https://messervices.cyber.gouv.fr/guides/guide-pour-une-formation-sur-la-cybersecurite-des-systemes-industriels",
    "https://messervices.cyber.gouv.fr/guides/profils-de-protection-pour-les-systemes-industriels",
    "https://messervices.cyber.gouv.fr/guides/achat-de-produits-de-securite-et-de-services-de-confiance-qualifies-dans-le-cadre-du",
    "https://messervices.cyber.gouv.fr/guides/recommandations-de-securite-concernant-lanalyse-des-flux-https",
    "https://messervices.cyber.gouv.fr/guides/recommandations-de-securite-relatives-active-directory",
    "https://messervices.cyber.gouv.fr/guides/usage-securise-dopenssh",
    "https://messervices.cyber.gouv.fr/guides/securiser-une-architecture-de-telephonie-sur-ip",
    "https://messervices.cyber.gouv.fr/guides/le-guide-des-bonnes-pratiques-de-configuration-de-bgp",
    "https://messervices.cyber.gouv.fr/guides/definition-dune-politique-de-pare-feu",
    "https://messervices.cyber.gouv.fr/guides/securiser-les-acces-wi-fi",
    "https://messervices.cyber.gouv.fr/guides/securite-des-systemes-de-virtualisation",
    "https://messervices.cyber.gouv.fr/guides/la-defense-en-profondeur-appliquee-aux-systemes-dinformation",
    "https://messervices.cyber.gouv.fr/guides/externalisation-et-securite-des-systemes-dinformation-un-guide-pour-maitriser-les",
    "https://messervices.cyber.gouv.fr/guides/tdbssi-guide-delaboration-de-tableaux-de-bord-de-securite-des-systemes-dinformation",
    "https://messervices.cyber.gouv.fr/guides/guide-relatif-la-maturite-ssi",
    "https://messervices.cyber.gouv.fr/guides/pssi-guide-delaboration-de-politiques-de-securite-des-systemes-dinformation",
    "https://messervices.cyber.gouv.fr/guides/gissip-guide-dintegration-de-la-securite-des-systemes-dinformation-dans-les-projets",
    "https://messervices.cyber.gouv.fr/guides/la-cybersecurite-des-systemes-industriels-mesures-detaillees",
]


def extract_pdf_links(html: str) -> list[str]:
    """Extrait les liens PDF du HTML."""
    patterns = [
        r'href=["\']([^"\']*\.pdf)["\']',
        r'href=["\']([^"\']*documents-guides[^"\']*\.pdf)["\']',
    ]

    links = set()
    for pattern in patterns:
        matches = re.findall(pattern, html, re.IGNORECASE)
        for match in matches:
            if match.endswith(".pdf"):
                if match.startswith("/"):
                    match = f"https://messervices.cyber.gouv.fr{match}"
                elif not match.startswith("http"):
                    match = f"https://messervices.cyber.gouv.fr/{match}"
                links.add(match)

    return list(links)


def fetch_page(url: str, client: httpx.Client) -> tuple[str, list[str]]:
    """Récupère une page et extrait les liens PDF."""
    slug = url.split("/")[-1][:40]
    try:
        response = client.get(url)
        response.raise_for_status()
        pdfs = extract_pdf_links(response.text)
        return (slug, pdfs)
    except Exception as e:
        return (slug, [])


def download_pdf(url: str, client: httpx.Client) -> bool:
    """Télécharge un PDF."""
    filename = url.split("/")[-1]
    if "?" in filename:
        filename = filename.split("?")[0]

    filepath = DOWNLOAD_DIR / filename

    if filepath.exists():
        return True

    try:
        response = client.get(url)
        response.raise_for_status()

        content_type = response.headers.get("content-type", "")
        if "pdf" not in content_type.lower() and not filename.endswith(".pdf"):
            return False

        filepath.write_bytes(response.content)
        return True
    except Exception:
        return False


def main():
    print("=" * 70)
    print("🚀 ANSSI PDF Scraper")
    print(f"📁 Destination: {DOWNLOAD_DIR.absolute()}")
    print("=" * 70 + "\n")

    DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)

    # Étape 1: Extraire les URLs des PDFs
    all_pdfs = set()
    print("🔍 Extraction des liens PDF depuis les pages guides...")
    print(f"   {len(GUIDE_PAGES)} pages à visiter\n")

    with httpx.Client(timeout=30, follow_redirects=True) as client:
        for i, url in enumerate(GUIDE_PAGES, 1):
            slug, pdfs = fetch_page(url, client)
            if pdfs:
                print(f"[{i:3}/{len(GUIDE_PAGES)}] {slug}... ✅ {len(pdfs)} PDF(s)")
                all_pdfs.update(pdfs)
            else:
                print(f"[{i:3}/{len(GUIDE_PAGES)}] {slug}... ⚠️  Aucun PDF")

    print(f"\n📊 Total: {len(all_pdfs)} URLs de PDF uniques")

    if not all_pdfs:
        print("❌ Aucun PDF trouvé")
        return

    # Sauvegarder la liste des URLs
    urls_file = DOWNLOAD_DIR / "_pdf_urls.txt"
    urls_file.write_text("\n".join(sorted(all_pdfs)))
    print(f"📝 Liste sauvegardée: {urls_file}\n")

    # Étape 2: Télécharger les PDFs
    print("=" * 70)
    print("📥 Téléchargement des PDFs...")
    print("=" * 70 + "\n")

    success = 0
    skipped = 0
    failed = 0

    with httpx.Client(timeout=60, follow_redirects=True) as client:
        for i, url in enumerate(sorted(all_pdfs), 1):
            filename = url.split("/")[-1].split("?")[0]
            filepath = DOWNLOAD_DIR / filename

            if filepath.exists():
                print(f"[{i:3}/{len(all_pdfs)}] ⏭️  {filename}")
                skipped += 1
                continue

            if download_pdf(url, client):
                size_kb = filepath.stat().st_size / 1024
                print(f"[{i:3}/{len(all_pdfs)}] ✅ {filename} ({size_kb:.1f} KB)")
                success += 1
            else:
                print(f"[{i:3}/{len(all_pdfs)}] ❌ {filename}")
                failed += 1

    # Résumé
    print("\n" + "=" * 70)
    print("📊 RÉSUMÉ")
    print("=" * 70)
    print(f"  Pages visitées:    {len(GUIDE_PAGES)}")
    print(f"  PDFs trouvés:      {len(all_pdfs)}")
    print(f"  Téléchargés:       {success}")
    print(f"  Déjà présents:     {skipped}")
    print(f"  Échecs:            {failed}")
    print(f"  Dossier:           {DOWNLOAD_DIR.absolute()}")
    print("=" * 70)


if __name__ == "__main__":
    main()
