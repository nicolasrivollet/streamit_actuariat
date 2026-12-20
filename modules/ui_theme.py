import streamlit as st


def apply_theme():
    """
    Applique la charte graphique institutionnelle :
    - Typographie à empattement (Source Serif 4) pour le corps et les titres
    - Typographie sans-serif (Inter) pour les contrôles, métriques et navigation
    - Palette sobre (bleu nuit #1E3A8A, ardoise, blanc cassé)
    - Masquage complet de la barre latérale (navigation par la frise chronologique)
    """
    custom_css = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Source+Serif+4:ital,opsz,wght@0,8..60,300..700;1,8..60,300..700&display=swap');

    /* Masquage complet de la sidebar et du bouton de repli */
    [data-testid="stSidebar"],
    [data-testid="collapsedControl"],
    [data-testid="stSidebarCollapsedControl"] {
        display: none !important;
    }

    /* Conteneur principal centré et aéré */
    .block-container {
        max-width: 1240px !important;
        padding-top: 2.2rem !important;
        padding-bottom: 3.5rem !important;
        padding-left: 2.2rem !important;
        padding-right: 2.2rem !important;
        margin: 0 auto !important;
    }

    /* Typographie globale à empattement */
    html, body, [class*="css"], [data-testid="stAppViewContainer"], .stMarkdown, p, li {
        font-family: 'Source Serif 4', Georgia, 'Times New Roman', serif !important;
        color: #1E293B;
        font-size: 1.01rem;
        line-height: 1.62;
    }

    /* Titres avec empattement noble et couleur ardoise profonde */
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Source Serif 4', Georgia, serif !important;
        font-weight: 600 !important;
        color: #0F172A !important;
        letter-spacing: -0.015em !important;
    }

    h1 {
        font-size: 2.25rem !important;
        line-height: 1.22 !important;
        margin-bottom: 0.35rem !important;
    }

    h2 {
        font-size: 1.5rem !important;
        line-height: 1.3 !important;
        margin-top: 1.6rem !important;
        margin-bottom: 0.65rem !important;
        border-bottom: 1px solid #E2E8F0;
        padding-bottom: 0.35rem;
    }

    h3 {
        font-size: 1.22rem !important;
        line-height: 1.35 !important;
        margin-top: 1.2rem !important;
        margin-bottom: 0.45rem !important;
    }

    /* Éléments techniques et interactifs en Inter (sans-serif net) */
    button, input, select, textarea,
    .stButton, .stTabs [data-baseweb="tab"], [data-testid="stMetricLabel"],
    [data-testid="stPageLink-NavLink"], [data-testid="stPageLink-NavLink"] p,
    [data-testid="stExpander"] summary, [data-testid="stExpander"] summary p {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
    }

    /* --- HERO ACCUEIL --- */
    .hero-container {
        padding-bottom: 1.4rem;
        border-bottom: 1px solid #E2E8F0;
        margin-bottom: 1.4rem;
    }

    .hero-kicker {
        font-family: 'Inter', sans-serif !important;
        font-size: 0.78rem !important;
        font-weight: 600 !important;
        text-transform: uppercase;
        letter-spacing: 0.09em;
        color: #1E3A8A !important;
        margin-bottom: 0.35rem;
    }

    .hero-title {
        font-family: 'Source Serif 4', Georgia, serif !important;
        font-size: 2.55rem !important;
        font-weight: 600 !important;
        color: #0F172A !important;
        line-height: 1.15 !important;
        letter-spacing: -0.02em;
        margin: 0 0 0.55rem 0;
    }

    .hero-lead {
        font-family: 'Source Serif 4', Georgia, serif !important;
        font-size: 1.08rem !important;
        color: #334155 !important;
        line-height: 1.62 !important;
        max-width: 820px;
        margin: 0 0 0.95rem 0;
    }

    .hero-contact-row {
        display: flex;
        flex-wrap: wrap;
        gap: 0.65rem 1.4rem;
        align-items: center;
        font-family: 'Inter', sans-serif !important;
        font-size: 0.85rem !important;
        color: #475569 !important;
        margin-bottom: 0.65rem;
    }

    .hero-contact-link {
        color: #1E3A8A !important;
        text-decoration: none !important;
        font-family: 'Inter', sans-serif !important;
        font-weight: 500;
        border-bottom: 1px solid transparent;
        transition: border-color 0.15s ease;
    }

    .hero-contact-link:hover {
        border-bottom-color: #1E3A8A;
    }

    .hero-disclaimer {
        font-family: 'Inter', sans-serif !important;
        font-size: 0.78rem !important;
        color: #64748B !important;
        margin-top: 0.45rem;
    }

    /* --- FRISE CHRONOLOGIQUE --- */
    .timeline-section-heading {
        font-family: 'Source Serif 4', Georgia, serif !important;
        font-size: 1.5rem !important;
        font-weight: 600 !important;
        color: #0F172A !important;
        border-bottom: 1px solid #E2E8F0;
        padding-bottom: 0.35rem;
        margin-top: 0.8rem;
        margin-bottom: 1.35rem;
    }

    .timeline-rail {
        border-left: 2px solid #CBD5E1;
        padding-left: 1.15rem;
        padding-top: 0.15rem;
        padding-bottom: 0.4rem;
        position: relative;
        height: 100%;
    }

    .timeline-rail-current {
        border-left: 2px solid #1E3A8A;
    }

    .timeline-dot {
        position: absolute;
        left: -6px;
        top: 0.48rem;
        width: 10px;
        height: 10px;
        border-radius: 50%;
        background-color: #FFFFFF;
        border: 2px solid #64748B;
    }

    .timeline-dot-current {
        background-color: #1E3A8A;
        border-color: #1E3A8A;
    }

    .timeline-period {
        font-family: 'Inter', sans-serif !important;
        font-size: 0.86rem !important;
        font-weight: 600 !important;
        color: #1E3A8A !important;
        letter-spacing: 0.02em;
        margin-bottom: 0.25rem;
    }

    .timeline-company {
        font-family: 'Source Serif 4', Georgia, serif !important;
        font-size: 1.12rem !important;
        font-weight: 600 !important;
        color: #0F172A !important;
        line-height: 1.28;
        margin-bottom: 0.12rem;
    }

    .timeline-location {
        font-family: 'Inter', sans-serif !important;
        font-size: 0.8rem !important;
        color: #64748B !important;
        margin-bottom: 0.65rem;
    }

    .timeline-metric-chip {
        display: inline-block;
        font-family: 'Inter', sans-serif !important;
        font-size: 0.72rem !important;
        font-weight: 500;
        color: #1E3A8A;
        background-color: #EFF6FF;
        border: 1px solid #DBEAFE;
        border-radius: 4px;
        padding: 0.18rem 0.5rem;
        margin-right: 0.3rem;
        margin-bottom: 0.35rem;
    }

    .timeline-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-left: 3px solid #94A3B8;
        border-radius: 6px;
        padding: 1.25rem 1.45rem;
        margin-bottom: 0.8rem;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.03);
    }

    .timeline-card-current {
        border-left: 3px solid #1E3A8A;
    }

    .timeline-role {
        font-family: 'Source Serif 4', Georgia, serif !important;
        font-size: 1.26rem !important;
        font-weight: 600 !important;
        color: #0F172A !important;
        line-height: 1.28;
        margin: 0 0 0.4rem 0;
    }

    .timeline-context {
        font-family: 'Source Serif 4', Georgia, serif !important;
        font-size: 0.96rem !important;
        color: #475569 !important;
        margin: 0 0 0.35rem 0;
        line-height: 1.55;
    }

    .timeline-mission {
        font-family: 'Source Serif 4', Georgia, serif !important;
        font-size: 0.96rem !important;
        color: #1E293B !important;
        margin: 0 0 0.7rem 0;
        line-height: 1.55;
    }

    .timeline-list {
        margin: 0 0 0.85rem 1.15rem;
        padding: 0;
    }

    .timeline-list li {
        font-family: 'Source Serif 4', Georgia, serif !important;
        font-size: 0.94rem !important;
        color: #334155 !important;
        line-height: 1.56 !important;
        margin-bottom: 0.32rem;
    }

    .modules-section-label {
        font-family: 'Inter', sans-serif !important;
        font-size: 0.72rem !important;
        font-weight: 600 !important;
        text-transform: uppercase;
        letter-spacing: 0.07em;
        color: #64748B !important;
        margin: 0.25rem 0 0.45rem 0;
    }

    /* --- LIENS DE NAVIGATION (st.page_link) --- */
    [data-testid="stPageLink-NavLink"] {
        border: 1px solid #E2E8F0 !important;
        border-radius: 5px !important;
        background-color: #F8FAFC !important;
        padding: 0.46rem 0.78rem !important;
        transition: border-color 0.15s ease, background-color 0.15s ease, box-shadow 0.15s ease;
        text-decoration: none !important;
        margin-bottom: 0.25rem;
    }

    [data-testid="stPageLink-NavLink"]:hover {
        border-color: #1E3A8A !important;
        background-color: #FFFFFF !important;
        box-shadow: 0 2px 6px rgba(30, 58, 138, 0.07) !important;
    }

    [data-testid="stPageLink-NavLink"] p {
        font-size: 0.82rem !important;
        font-weight: 500 !important;
        color: #1E293B !important;
        line-height: 1.35 !important;
        margin: 0 !important;
    }

    [data-testid="stPageLink-NavLink"]:hover p {
        color: #1E3A8A !important;
    }

    /* --- BARRE DE NAVIGATION DES MODULES --- */
    .module-topbar-crumb {
        font-family: 'Inter', sans-serif !important;
        font-size: 0.82rem !important;
        color: #64748B !important;
        text-align: right;
        padding-top: 0.5rem;
    }

    .module-topbar-crumb strong {
        color: #334155 !important;
        font-weight: 600 !important;
    }

    /* --- FORMATION & CARTES SECONDAIRES --- */
    .edu-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 6px;
        padding: 1.0rem 1.25rem;
        margin-bottom: 0.65rem;
    }

    .edu-degree {
        font-family: 'Source Serif 4', Georgia, serif !important;
        font-size: 1.12rem !important;
        font-weight: 600 !important;
        color: #0F172A !important;
        margin-bottom: 0.2rem;
    }

    .edu-desc {
        font-family: 'Source Serif 4', Georgia, serif !important;
        font-size: 0.93rem !important;
        color: #475569 !important;
        margin: 0;
        line-height: 1.55;
    }

    .info-list-card {
        background-color: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 6px;
        padding: 1.05rem 1.25rem;
        margin-bottom: 0.85rem;
    }

    .info-list-row {
        padding: 0.42rem 0;
        border-bottom: 1px solid #E2E8F0;
        font-size: 0.92rem;
    }

    .info-list-row:last-child {
        border-bottom: none;
        padding-bottom: 0;
    }

    .info-list-meta {
        font-family: 'Inter', sans-serif !important;
        font-size: 0.76rem !important;
        color: #64748B !important;
        font-weight: 500;
    }

    /* Cartes de l'index des simulateurs */
    .index-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 6px;
        padding: 1.05rem 1.15rem 0.95rem 1.15rem;
        margin-bottom: 0.4rem;
        min-height: 148px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }

    .index-card-cat {
        font-family: 'Inter', sans-serif !important;
        font-size: 0.68rem !important;
        font-weight: 600 !important;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        color: #1E3A8A !important;
        margin-bottom: 0.3rem;
    }

    .index-card-title {
        font-family: 'Source Serif 4', Georgia, serif !important;
        font-size: 1.05rem !important;
        font-weight: 600 !important;
        color: #0F172A !important;
        line-height: 1.28;
        margin-bottom: 0.35rem;
    }

    .index-card-desc {
        font-family: 'Source Serif 4', Georgia, serif !important;
        font-size: 0.88rem !important;
        color: #475569 !important;
        line-height: 1.48;
        margin-bottom: 0.55rem;
    }

    .index-card-origin {
        font-family: 'Inter', sans-serif !important;
        font-size: 0.73rem !important;
        color: #64748B !important;
    }

    /* Alertes Streamlit transformées en callouts discrets */
    div[data-testid="stAlert"] {
        border-radius: 4px !important;
        border-top: none !important;
        border-right: none !important;
        border-bottom: none !important;
        border-left: 3px solid #1E3A8A !important;
        background-color: #F8FAFC !important;
        color: #1E293B !important;
        padding: 0.85rem 1.1rem !important;
        box-shadow: 0 1px 2px rgba(0, 0, 0, 0.03) !important;
    }

    div[data-testid="stAlert"] [data-testid="stMarkdownContainer"] p {
        font-size: 0.95rem !important;
        line-height: 1.55 !important;
    }

    /* Onglets modernes et épurés */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px !important;
        border-bottom: 1px solid #E2E8F0 !important;
    }

    .stTabs [data-baseweb="tab"] {
        font-size: 0.92rem !important;
        padding: 8px 18px !important;
        color: #64748B !important;
        border-radius: 4px 4px 0 0 !important;
    }

    .stTabs [aria-selected="true"] {
        color: #1E3A8A !important;
        font-weight: 600 !important;
        border-bottom: 2px solid #1E3A8A !important;
        background-color: transparent !important;
    }

    /* Métriques (KPI) */
    [data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 6px;
        padding: 1rem 1.2rem;
        box-shadow: 0 1px 2px rgba(0, 0, 0, 0.02);
    }

    [data-testid="stMetricLabel"] {
        font-size: 0.78rem !important;
        text-transform: uppercase !important;
        letter-spacing: 0.05em !important;
        color: #64748B !important;
    }

    [data-testid="stMetricValue"] {
        font-family: 'Inter', sans-serif !important;
        font-weight: 600 !important;
        color: #0F172A !important;
    }

    /* Cartes exécutives personnalisées */
    .exec-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 6px;
        padding: 1.15rem 1.3rem;
        margin-bottom: 0.85rem;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.03);
        transition: border-color 0.15s ease, box-shadow 0.15s ease;
    }

    .exec-card:hover {
        border-color: #CBD5E1;
        box-shadow: 0 3px 8px rgba(15, 23, 42, 0.06);
    }

    .exec-card-title {
        font-family: 'Source Serif 4', Georgia, serif;
        font-size: 1.06rem;
        font-weight: 600;
        color: #0F172A;
        margin-bottom: 0.35rem;
        padding-bottom: 0.3rem;
        border-bottom: 1px solid #F1F5F9;
    }

    .exec-card-text {
        font-family: 'Source Serif 4', Georgia, serif;
        font-size: 0.91rem;
        color: #475569;
        line-height: 1.56;
        margin: 0;
    }

    /* Badges techniques & domaines */
    .badge-pill {
        display: inline-block;
        font-family: 'Inter', sans-serif !important;
        font-size: 0.72rem !important;
        font-weight: 500;
        letter-spacing: 0.02em;
        padding: 0.18rem 0.56rem;
        border-radius: 4px;
        background-color: #F1F5F9;
        color: #334155;
        margin-right: 0.35rem;
        margin-bottom: 0.32rem;
        border: 1px solid #E2E8F0;
    }

    /* Séparateur subtil */
    hr {
        margin: 1.5rem 0 !important;
        border: none !important;
        border-top: 1px solid #E2E8F0 !important;
    }

    /* Adaptation mobile */
    @media (max-width: 768px) {
        .block-container {
            padding-left: 1rem !important;
            padding-right: 1rem !important;
        }
        .hero-title {
            font-size: 2rem !important;
        }
        .module-topbar-crumb {
            text-align: left;
            padding-top: 0.15rem;
        }
    }
    </style>
    """
    st.markdown(custom_css, unsafe_allow_html=True)
