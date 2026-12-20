"""Données structurées du parcours professionnel, académique et des modules."""

PROFILE = {
    "name": "Nicolas Rivollet",
    "headline": "Gestion des Risques & Actuariat — Assurance",
    "location": "Paris / Île-de-France",
    "linkedin": "https://www.linkedin.com/in/nrivollet",
    "summary": (
        "Expertise en gestion des risques dans le secteur de l'assurance, alliant méthode, "
        "finesse d'analyse et vision business. Résolution de situations stratégiques et "
        "multipartites, et aide à la décision dans des contextes réglementaires complexes "
        "(Solvabilité II, DORA/RGPD, CSRD/SFDR, DDA/POG)."
    ),
    "disclaimer": (
        "Note méthodologique : l'ensemble des simulateurs interactifs repose sur des données "
        "simulées, agrégées ou illustratives à vocation pédagogique et de démonstration."
    ),
}

CATEGORIES = [
    "Solvabilité & Cadre Prudentiel",
    "Risques Financiers, Capital & ALM",
    "Gouvernance, Conformité & Durabilité",
    "Modélisation Quantitative & Actuarielle",
]

MODULES_REGISTRY = {
    # --- Solvabilité & Cadre Prudentiel ---
    "s2_piliers": {
        "path": "modules/solvabilite2_piliers.py",
        "url_path": "solvabilite2-piliers",
        "title": "Les 3 Piliers Solvabilité II",
        "short_desc": "Vision globale de la directive européenne fondée sur les risques.",
        "category": "Solvabilité & Cadre Prudentiel",
    },
    "archi_s2": {
        "path": "modules/s2_architecture.py",
        "url_path": "architecture-s2",
        "title": "Architecture Réglementaire S2",
        "short_desc": "Hiérarchie des normes européennes selon le processus Lamfalussy.",
        "category": "Solvabilité & Cadre Prudentiel",
    },
    "reform_s2": {
        "path": "modules/reforme_s2.py",
        "url_path": "reforme-s2",
        "title": "Réforme Solvabilité II",
        "short_desc": "Impacts de la révision prudentielle, notamment sur la Marge de Risque.",
        "category": "Solvabilité & Cadre Prudentiel",
    },
    "normes": {
        "path": "modules/normes_intro.py",
        "url_path": "normes-comptables",
        "title": "Panorama des Normes Comptables",
        "short_desc": "Comparatif French GAAP, Solvabilité II, IFRS 17 et IFRS 9.",
        "category": "Solvabilité & Cadre Prudentiel",
    },
    "lux_vie": {
        "path": "modules/luxembourg_vie.py",
        "url_path": "assurance-vie-luxembourg",
        "title": "Assurance Vie Luxembourg",
        "short_desc": "Triangle de sécurité, fonds dédiés (FID/FAS) et gestion de fortune.",
        "category": "Solvabilité & Cadre Prudentiel",
    },
    # --- Risques Financiers, Capital & ALM ---
    "alm_sim": {
        "path": "modules/alm_simulator.py",
        "url_path": "simulateur-alm",
        "title": "Simulateur ALM (Fonds Euros)",
        "short_desc": "Projection bilantielle sur 20 ans, pilotage de la PPB et du taux servi.",
        "category": "Risques Financiers, Capital & ALM",
    },
    "risk_dash": {
        "path": "modules/dashboard_risques_financiers.py",
        "url_path": "tableau-bord-risques",
        "title": "Tableau de Bord Risques Financiers",
        "short_desc": "Suivi de l'allocation d'actifs et des indicateurs de risque de marché.",
        "category": "Risques Financiers, Capital & ALM",
    },
    "asset_class": {
        "path": "modules/asset_classes_risks.py",
        "url_path": "classes-actifs-risques",
        "title": "Classes d'Actifs & Risques",
        "short_desc": "Cartographie du couple rendement / risque par typologie d'investissement.",
        "category": "Risques Financiers, Capital & ALM",
    },
    "scr_global": {
        "path": "modules/scr_standard.py",
        "url_path": "scr-global",
        "title": "SCR Global (Agrégation)",
        "short_desc": "Agrégation des modules de risque via matrice de corrélation et diversification.",
        "category": "Risques Financiers, Capital & ALM",
    },
    "scr_taux": {
        "path": "modules/scr_taux.py",
        "url_path": "scr-taux",
        "title": "SCR Taux (Formule Standard)",
        "short_desc": "Impact des chocs de taux (hausse / baisse) sur la valeur nette d'actif.",
        "category": "Risques Financiers, Capital & ALM",
    },
    "scr_screen": {
        "path": "modules/scr_screener.py",
        "url_path": "scr-asset-screener",
        "title": "SCR Asset Screener",
        "short_desc": "Analyse de l'impact en capital et de la rentabilité d'un nouvel investissement.",
        "category": "Risques Financiers, Capital & ALM",
    },
    "scr_lux": {
        "path": "modules/scr_luxembourg.py",
        "url_path": "scr-luxembourg",
        "title": "SCR Luxembourg (Réassurance)",
        "short_desc": "Modélisation d'une filiale réassurée à 100 % en intra-groupe.",
        "category": "Risques Financiers, Capital & ALM",
    },
    "uc_select": {
        "path": "modules/uc_selection.py",
        "url_path": "selection-supports-uc",
        "title": "Sélection Supports UC",
        "short_desc": "Critères de référencement des unités de compte et politique de souscription.",
        "category": "Risques Financiers, Capital & ALM",
    },
    # --- Gouvernance, Conformité & Durabilité ---
    "orsa": {
        "path": "modules/orsa_process.py",
        "url_path": "processus-orsa",
        "title": "Processus ORSA",
        "short_desc": "Évaluation interne prospective des risques et de la solvabilité (Pilier 2).",
        "category": "Gouvernance, Conformité & Durabilité",
    },
    "risk_app": {
        "path": "modules/risk_appetite.py",
        "url_path": "appetence-risque",
        "title": "Appétence au Risque (RAF)",
        "short_desc": "Cadre d'appétence au risque et suivi opérationnel des indicateurs clés (KRI).",
        "category": "Gouvernance, Conformité & Durabilité",
    },
    "op_risk": {
        "path": "modules/operational_risks.py",
        "url_path": "risques-operationnels",
        "title": "Risques Opérationnels",
        "short_desc": "Cartographie, auto-évaluation (RCSA) et plans d'atténuation.",
        "category": "Gouvernance, Conformité & Durabilité",
    },
    "data_qual": {
        "path": "modules/data_quality_s2.py",
        "url_path": "qualite-donnees-s2",
        "title": "Qualité des Données S2",
        "short_desc": "Gouvernance QDD : exhaustivité, exactitude et pertinence des données.",
        "category": "Gouvernance, Conformité & Durabilité",
    },
    "dora": {
        "path": "modules/dora_regulation.py",
        "url_path": "reglementation-dora",
        "title": "Réglementation DORA",
        "short_desc": "Résilience opérationnelle numérique et gouvernance des risques TIC.",
        "category": "Gouvernance, Conformité & Durabilité",
    },
    "csrd": {
        "path": "modules/csrd_reporting.py",
        "url_path": "reporting-csrd",
        "title": "Reporting CSRD",
        "short_desc": "Reporting extra-financier européen et approche de double matérialité.",
        "category": "Gouvernance, Conformité & Durabilité",
    },
    "esg_invest": {
        "path": "modules/esg_investissements.py",
        "url_path": "esg-investissements",
        "title": "ESG & Investissements",
        "short_desc": "Intégration des critères durables dans la gestion d'actifs et cadre SFDR.",
        "category": "Gouvernance, Conformité & Durabilité",
    },
    "cat_climat": {
        "path": "modules/cat_nat_climat.py",
        "url_path": "risque-climatique",
        "title": "Risque Climatique (Cat Nat)",
        "short_desc": "Cartographie et modélisation des impacts climatiques sur le portefeuille.",
        "category": "Gouvernance, Conformité & Durabilité",
    },
    # --- Modélisation Quantitative & Actuarielle ---
    "comparat": {
        "path": "modules/comparatif_modeles.py",
        "url_path": "courbe-taux-comparatif",
        "title": "Courbe de Taux (Comparatif)",
        "short_desc": "Analyse comparative des méthodologies de construction de courbe.",
        "category": "Modélisation Quantitative & Actuarielle",
    },
    "nelson": {
        "path": "modules/courbe_taux.py",
        "url_path": "modele-nelson-siegel",
        "title": "Modèle Nelson-Siegel",
        "short_desc": "Calibration paramétrique d'une courbe des taux et décomposition des facteurs.",
        "category": "Modélisation Quantitative & Actuarielle",
    },
    "smith": {
        "path": "modules/smith_wilson.py",
        "url_path": "modele-smith-wilson",
        "title": "Modèle Smith-Wilson",
        "short_desc": "Extrapolation de la courbe des taux vers l'UFR sur données de marché.",
        "category": "Modélisation Quantitative & Actuarielle",
    },
    "gse": {
        "path": "modules/gse_economique.py",
        "url_path": "generateur-scenarios-eco",
        "title": "Générateur de Scénarios Éco (GSE)",
        "short_desc": "Simulation stochastique des actifs financiers et trajectoires économiques.",
        "category": "Modélisation Quantitative & Actuarielle",
    },
    "black_scholes": {
        "path": "modules/black_scholes.py",
        "url_path": "modele-black-scholes",
        "title": "Modèle Black-Scholes",
        "short_desc": "Valorisation d'options européennes et calcul interactif des grecques.",
        "category": "Modélisation Quantitative & Actuarielle",
    },
    "market_risk": {
        "path": "modules/market_risk_models.py",
        "url_path": "modeles-risque-marche",
        "title": "Risque de Marché (VaR / IRC)",
        "short_desc": "Mesures avancées de risque de marché : VaR, SVaR, IRC et CRM.",
        "category": "Modélisation Quantitative & Actuarielle",
    },
    "glm_theory": {
        "path": "modules/glm_theory.py",
        "url_path": "theorie-glm",
        "title": "Théorie GLM",
        "short_desc": "Modèles linéaires généralisés appliqués à la tarification actuarielle.",
        "category": "Modélisation Quantitative & Actuarielle",
    },
    "proba_dist": {
        "path": "modules/proba_distributions.py",
        "url_path": "lois-probabilites",
        "title": "Lois de Probabilités",
        "short_desc": "Principales distributions statistiques utilisées en modélisation des risques.",
        "category": "Modélisation Quantitative & Actuarielle",
    },
}

EXPERIENCES = [
    {
        "id": "pro-btp",
        "period": "2025 – 2026",
        "role": "Asset & Liability Senior Risk Manager",
        "company": "Pro BTP",
        "location": "Paris",
        "scope_metrics": ["Protection Sociale", "Actifs réels ~20 M€"],
        "context": (
            "Groupe Paritaire de Protection Sociale dont la Direction Risques s'est étoffée rapidement."
        ),
        "mission": (
            "Structurer l'organisation de la Direction, faire grandir l'équipe et planifier les travaux annuels."
        ),
        "highlights": [
            "Mise à jour de procédures et politiques internes, dont l'Appétence aux Risques et la Communication Financière.",
            "Définition d'une classification à 3 niveaux des risques techniques et financiers, adaptée au profil de risques de l'entité.",
            "Participation aux chantiers CSRD, notamment sur les risques de durabilité des investissements (transition climatique, critères ESG).",
            "Émission d'avis sur des investissements en actifs réels (tickets ~20 M€ : conformité, stress de valorisation et liquidité, impacts solvabilité).",
        ],
        "tags": ["ALM", "Appétence aux Risques", "Actifs Réels", "CSRD / ESG", "Solvabilité II"],
        "modules": [
            "alm_sim",
            "comparat",
            "nelson",
            "smith",
            "risk_app",
            "scr_screen",
            "csrd",
            "esg_invest",
            "cat_climat",
        ],
    },
    {
        "id": "generali-lux",
        "period": "2023 – 2025",
        "role": "Head of Risk Management (Responsable Fonction Clé S2)",
        "company": "Generali Luxembourg",
        "location": "Luxembourg",
        "scope_metrics": ["~6 Md€ AuM", "~1 Md€ collecte/an", "~120 M€ SCR"],
        "context": (
            "Rattaché parallèlement au CRO France et au Local CEO (~6 Md€ d'AuM, ~1 Md€ de collecte annuelle)."
        ),
        "mission": (
            "Améliorer la trajectoire de solvabilité (~130 %, tendance baissière) et décliner le système de gestion des risques."
        ),
        "highlights": [
            "Appétence aux risques : implémentation complète (liquidité, solvabilité, souscription, DORA, risques opérationnels).",
            "Stratégie financière : éclairage Euro / UC sur les impacts solvabilité (~120 M€ SCR), frais et allocation de capital.",
            "Reporting & efficacité : développement d'outils internes d'identification et de reporting des risques opérationnels et émergents (-30 % de temps de traitement).",
            "Réglementaire : rédaction et signature du rapport ORSA, contribution aux livrables SFCR et RSR.",
            "Autorités de tutelle : relation directe avec le régulateur (CAA) et pilotage des réponses aux lettres de suite d'un contrôle sur place.",
            "Gestion de crise : pilotage de la cellule de crise suite à la baisse de liquidité des fonds immobiliers en 2023 (études d'impact, communication).",
            "Projet DORA : conduite d'un appel d'offres auprès de cabinets de conseil (~50 k€).",
            "Culture du risque : conception et animation de formations internes (~6h) auprès de 80 collaborateurs, incluant la Direction Générale.",
            "Encadrement actuariel : management de 2 actuaires sur la clôture annuelle, les tests de sensibilité et les scénarios liés aux traités de réassurance.",
        ],
        "tags": ["Fonction Clé S2", "ORSA / SFCR / RSR", "CAA", "DORA", "Assurance Vie Lux", "Réassurance"],
        "modules": [
            "lux_vie",
            "scr_lux",
            "orsa",
            "normes",
            "risk_app",
            "uc_select",
            "dora",
            "op_risk",
            "reform_s2",
        ],
    },
    {
        "id": "generali-fr",
        "period": "2019 – 2023",
        "role": "Risk Manager",
        "company": "Generali France",
        "location": "Paris",
        "scope_metrics": ["~50 Md€ exposition", "10 équipes · ~300 flux", "-50 % temps livrables"],
        "context": (
            "Qualité des Données du Modèle Interne et des Provisions Techniques au sein d'un assureur Top 3 en France."
        ),
        "mission": (
            "Rationaliser la démarche Qualité des Données (QDD) et clôturer les observations ACPR issues d'un contrôle sur place antérieur."
        ),
        "highlights": [
            "Pilotage transverse : coordination de 10 équipes métiers et IT (~50 bases de données, ~300 flux, ~3 000 résultats de contrôles annuels).",
            "Automatisation : développement d'outils pour la production automatique des 15 livrables attendus (-50 % de temps passé et réduction drastique des erreurs).",
            "Risques de marché : reporting des risques d'investissements sur ~50 Md€ d'exposition (Crédit, Concentration, Contrepartie, ABS, Private Equity, Private Debt, Real Estate).",
            "Évolution & talent : identifié comme talent clé et sélectionné pour le Generali Future Owner Program, avec extension continue des responsabilités.",
            "Transmission : encadrement et tutorat de 2 alternants (assurance, gestion des risques et méthodologie projet).",
        ],
        "tags": ["Qualité des Données", "ACPR", "Risques Financiers", "Modèle Interne", "Automatisation"],
        "modules": [
            "data_qual",
            "risk_dash",
            "asset_class",
            "market_risk",
            "black_scholes",
            "gse",
            "scr_global",
            "scr_taux",
            "s2_piliers",
            "archi_s2",
            "proba_dist",
            "glm_theory",
        ],
    },
    {
        "id": "early-career",
        "period": "2013 – 2018",
        "role": "Premières expériences professionnelles",
        "company": "Industrie & Conseil",
        "location": "Paris & Genève",
        "scope_metrics": ["Paris · Genève"],
        "context": "Premières missions opérationnelles et analytiques en début de parcours.",
        "mission": "",
        "highlights": [
            "Stages industriels, mentorat et missions de conseil à Paris et Genève.",
        ],
        "tags": ["Conseil", "Industrie", "Mentorat"],
        "modules": [],
    },
]

EDUCATION = [
    {
        "id": "cea",
        "period": "2023",
        "degree": "Certificat d'Expertise Actuarielle (CEA)",
        "institution": "Sorbonne & Institut du Risk Management (IRM)",
        "location": "Paris",
        "description": (
            "Fondements quantitatifs, normatifs et actuariels : courbes de taux, modélisation "
            "stochastique, risques de marché, tarification GLM et cohabitation des référentiels comptables."
        ),
    },
    {
        "id": "insead",
        "period": "2022",
        "degree": "Generali Future Owner Leadership Program",
        "institution": "INSEAD",
        "location": "Fontainebleau / Paris",
        "description": "Programme exécutif de leadership pour les talents identifiés du groupe Generali.",
    },
    {
        "id": "escp",
        "period": "2015",
        "degree": "Master in Management",
        "institution": "ESCP Europe",
        "location": "Paris & Londres",
        "description": "",
    },
    {
        "id": "cs",
        "period": "2015",
        "degree": "Diplôme d'Ingénieur",
        "institution": "CentraleSupélec",
        "location": "Paris & Metz",
        "description": "",
    },
]

COMPETENCIES = [
    {
        "title": "Réglementaire & Conformité Assurance",
        "text": (
            "Responsable Fonction Clé S2, rédaction et signature de l'ORSA, contribution SFCR/RSR, "
            "relations directes avec le CAA et l'ACPR. Cadres émergents : DORA, RGPD, CSRD/SFDR, DDA/POG."
        ),
    },
    {
        "title": "Risques Financiers, ALM & Investissements",
        "text": (
            "Éclairage stratégique Euro / UC (~120 M€ SCR), reporting d'investissement sur ~50 Md€, "
            "avis sur actifs réels (~20 M€) et pilotage de cellule de crise liquidité."
        ),
    },
    {
        "title": "Risques Opérationnels, Données & Systèmes",
        "text": (
            "Déploiement de l'Appétence aux Risques, gouvernance Qualité des Données (10 équipes, ~300 flux, "
            "~3 000 contrôles/an) et automatisation du reporting (-30 % à -50 % de temps)."
        ),
    },
    {
        "title": "Management, Leadership & Pédagogie",
        "text": (
            "Structuration de directions risques, encadrement d'actuaires et d'alternants, pilotage de clôtures "
            "et réassurance, formations culture du risque (DG & collaborateurs)."
        ),
    },
]

ENGAGEMENTS = [
    {
        "period": "2023 – 2026",
        "role": "Membre de la Jeune Chambre Économique Française (JCE)",
        "location": "Paris & Metz",
    },
    {
        "period": "2020 – 2025",
        "role": "Bénévolat pour la fondation The Human Safety Net",
        "location": "Generali France / Luxembourg",
    },
    {
        "period": "2021 – 2023",
        "role": "Animation de la Communauté Actuariat interne",
        "location": "Generali France",
    },
]

LANGUAGES = [
    {"language": "Français", "level": "Langue maternelle"},
    {"language": "Anglais", "level": "Courant (C1)"},
    {"language": "Italien", "level": "Débutant (en cours d'apprentissage)"},
]


def get_contexts_for_module(module_key: str) -> list[tuple[str, str, list[str]]]:
    """Retourne les expériences professionnelles associées à un module.

    Chaque élément est un tuple (libellé, période, liste_des_clés_modules).
    """
    contexts: list[tuple[str, str, list[str]]] = []
    for exp in EXPERIENCES:
        if module_key in exp["modules"]:
            contexts.append((exp["company"], exp["period"], exp["modules"]))
    return contexts


def get_sibling_modules(module_key: str) -> list[str]:
    """Retourne les autres modules rattachés au même contexte principal."""
    contexts = get_contexts_for_module(module_key)
    if not contexts:
        return []
    primary_modules = contexts[0][2]
    seen: list[str] = []
    for key in primary_modules:
        if key != module_key and key in MODULES_REGISTRY and key not in seen:
            seen.append(key)
    return seen
