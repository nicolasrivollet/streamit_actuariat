# Portfolio Actuariat & Gestion des Risques

**Auteur :** Nicolas Rivollet  
**Stack :** Python, Streamlit, Plotly, NumPy, Pandas, SciPy, scikit-learn, statsmodels

## Objectif du Projet

Cette application web interactive présente le parcours professionnel de Nicolas Rivollet en **gestion des risques** et **actuariat** sous la forme d'une **frise chronologique inversée**. Chaque expérience professionnelle donne directement accès aux simulateurs quantitatifs, prudentiels et réglementaires associés.

Chaque module combine un rappel théorique (formules, cadre réglementaire), des paramètres ajustables et des visualisations Plotly. Les données utilisées sont simulées ou intégrées au code à vocation pédagogique et de démonstration.

## Architecture de Navigation

La barre latérale par défaut de Streamlit est désactivée (`st.navigation(..., position="hidden")`). La navigation s'effectue depuis la page d'accueil à travers deux onglets :

1. **Parcours chronologique :** Frise chronologique inversée des expériences professionnelles (Pro BTP, Generali Luxembourg, Generali France, premières expériences) avec liens directs (`st.page_link`) vers les modules correspondants, suivie des formations, compétences, engagements et langues.
2. **Index des simulateurs :** Vue filtrable par domaine et recherche textuelle permettant d'accéder directement à l'un des 29 modules actifs.

Chaque module affiche en haut de page une barre de retour vers le parcours et un accès dépliable aux autres modules rattachés à la même expérience.

## Modules Référencés (29 modules)

### Solvabilité & Cadre Prudentiel
*   **Les 3 Piliers Solvabilité II** (`modules/solvabilite2_piliers.py`)
*   **Architecture Réglementaire S2** (`modules/s2_architecture.py`)
*   **Réforme Solvabilité II** (`modules/reforme_s2.py`)
*   **Panorama des Normes Comptables** (`modules/normes_intro.py`)
*   **Assurance Vie Luxembourg** (`modules/luxembourg_vie.py`)

### Risques Financiers, Capital & ALM
*   **Simulateur ALM (Fonds Euros)** (`modules/alm_simulator.py`)
*   **Tableau de Bord Risques Financiers** (`modules/dashboard_risques_financiers.py`)
*   **Classes d'Actifs & Risques** (`modules/asset_classes_risks.py`)
*   **SCR Global (Agrégation)** (`modules/scr_standard.py`)
*   **SCR Taux (Formule Standard)** (`modules/scr_taux.py`)
*   **SCR Asset Screener** (`modules/scr_screener.py`)
*   **SCR Luxembourg (Réassurance)** (`modules/scr_luxembourg.py`)
*   **Sélection Supports UC** (`modules/uc_selection.py`)

### Gouvernance, Conformité & Durabilité
*   **Processus ORSA** (`modules/orsa_process.py`)
*   **Appétence au Risque (RAF)** (`modules/risk_appetite.py`)
*   **Risques Opérationnels** (`modules/operational_risks.py`)
*   **Qualité des Données S2** (`modules/data_quality_s2.py`)
*   **Réglementation DORA** (`modules/dora_regulation.py`)
*   **Reporting CSRD** (`modules/csrd_reporting.py`)
*   **ESG & Investissements** (`modules/esg_investissements.py`)
*   **Risque Climatique (Cat Nat)** (`modules/cat_nat_climat.py`)

### Modélisation Quantitative & Actuarielle
*   **Courbe de Taux (Comparatif)** (`modules/comparatif_modeles.py`)
*   **Modèle Nelson-Siegel** (`modules/courbe_taux.py`)
*   **Modèle Smith-Wilson** (`modules/smith_wilson.py`)
*   **Générateur de Scénarios Éco (GSE)** (`modules/gse_economique.py`)
*   **Modèle Black-Scholes** (`modules/black_scholes.py`)
*   **Risque de Marché (VaR / IRC)** (`modules/market_risk_models.py`)
*   **Théorie GLM** (`modules/glm_theory.py`)
*   **Lois de Probabilités** (`modules/proba_distributions.py`)

### Modules non référencés dans le parcours

| Fichier | Sujet |
|---|---|
| `best_estimate_vie.py` | Best Estimate Vie : projection des flux de trésorerie |
| `ifrs17_csm.py` | Moteur IFRS 17 : simulation de la CSM (GMM) |
| `ifrs9_standard.py` | IFRS 9 : instruments financiers et provisionnement du risque de crédit |
| `mortalite_lee_carter.py` | Mortalité : projection stochastique Lee-Carter |
| `provisionnement_IARD.py` | Provisionnement Non-Vie : Chain-Ladder et IBNR |
| `pilotage_reassu.py` | Pilotage Réassurance : optimisation d'une structure XL |
| `volatility_adjustment.py` | Volatility Adjustment : impact sur le bilan |
| `pricing_glm_xgb.py` | Tarification Non-Vie : GLM vs Machine Learning |
| `bale3_regulation.py` | Bâle III : réglementation prudentielle bancaire |

## Organisation du Code

```
.
├── Accueil.py            # Point d'entrée : hero, frise chronologique, index et navigation masquée
├── data/
│   └── career_data.py    # Source unique de vérité : profil, expériences, formations et liens modules
├── modules/
│   ├── ui_theme.py       # Charte graphique institutionnelle et styles de la frise chronologique
│   └── *.py              # Simulateurs Streamlit autonomes
├── requirements.txt      # Dépendances (versions figées)
└── .devcontainer/        # Configuration GitHub Codespaces / Dev Containers
```

Pour ajouter ou rattacher un module : déclarer le module dans `MODULES_REGISTRY` (`data/career_data.py`), puis ajouter sa clé dans la liste `modules` de l'expérience souhaitée.

## Installation et Lancement

### Pré-requis
*   Python 3.11 ou supérieur

### Installation des dépendances
```bash
pip install -r requirements.txt
```

### Lancement de l'application
```bash
streamlit run Accueil.py
```

L'application est ensuite accessible sur http://localhost:8501.

---
*Ce projet a été développé dans un but pédagogique et de démonstration professionnelle.*
