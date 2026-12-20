from html import escape

import streamlit as st

from data.career_data import (
    CATEGORIES,
    COMPETENCIES,
    EDUCATION,
    ENGAGEMENTS,
    EXPERIENCES,
    LANGUAGES,
    MODULES_REGISTRY,
    PROFILE,
    get_contexts_for_module,
    get_sibling_modules,
)
from modules.ui_theme import apply_theme

# --- 1. CONFIGURATION DE LA PAGE ---
st.set_page_config(
    page_title="Nicolas Rivollet — Parcours, Risques & Actuariat",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Application globale de la charte graphique (sans barre latérale)
apply_theme()


def _render_module_grid(module_keys: list[str], page_objects: dict[str, st.Page], cols: int = 3) -> None:
    """Affiche une grille de liens directs vers des simulateurs Streamlit."""
    valid_keys = [key for key in module_keys if key in page_objects and key in MODULES_REGISTRY]
    if not valid_keys:
        return
    for start in range(0, len(valid_keys), cols):
        row_keys = valid_keys[start : start + cols]
        columns = st.columns(cols, gap="small")
        for col, key in zip(columns, row_keys):
            with col:
                st.page_link(
                    page_objects[key],
                    label=f"{MODULES_REGISTRY[key]['title']}  →",
                    use_container_width=True,
                )


def _render_hero() -> None:
    """Affiche l'en-tête éditorial de la page d'accueil."""
    name = escape(PROFILE["name"])
    headline = escape(PROFILE["headline"])
    summary = escape(PROFILE["summary"])
    location = escape(PROFILE["location"])
    linkedin = escape(PROFILE["linkedin"])
    disclaimer = escape(PROFILE["disclaimer"])

    st.markdown(
        f'<div class="hero-container">'
        f'<div class="hero-kicker">{headline}</div>'
        f'<h1 class="hero-title">{name}</h1>'
        f'<p class="hero-lead">{summary}</p>'
        f'<div class="hero-contact-row">'
        f'<span>{location}</span>'
        f'<a class="hero-contact-link" href="{linkedin}" target="_blank" rel="noopener noreferrer">LinkedIn ↗</a>'
        f'</div>'
        f'<div class="hero-disclaimer">{disclaimer}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def _render_timeline_tab(page_objects: dict[str, st.Page]) -> None:
    """Affiche la frise chronologique inversée des expériences, formations et engagements."""
    st.markdown(
        '<div class="timeline-section-heading">Expériences Professionnelles</div>',
        unsafe_allow_html=True,
    )

    for idx, exp in enumerate(EXPERIENCES):
        is_current = idx == 0
        rail_cls = "timeline-rail timeline-rail-current" if is_current else "timeline-rail"
        dot_cls = "timeline-dot timeline-dot-current" if is_current else "timeline-dot"
        card_cls = "timeline-card timeline-card-current" if is_current else "timeline-card"

        col_rail, col_card = st.columns([1.15, 3.85], gap="large")

        with col_rail:
            metrics_html = "".join(
                f'<span class="timeline-metric-chip">{escape(m)}</span>'
                for m in exp["scope_metrics"]
            )
            st.markdown(
                f'<div class="{rail_cls}">'
                f'<span class="{dot_cls}"></span>'
                f'<div class="timeline-period">{escape(exp["period"])}</div>'
                f'<div class="timeline-company">{escape(exp["company"])}</div>'
                f'<div class="timeline-location">{escape(exp["location"])}</div>'
                f'<div>{metrics_html}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )

        with col_card:
            mission_html = (
                f'<p class="timeline-mission"><strong>Mission :</strong> {escape(exp["mission"])}</p>'
                if exp["mission"]
                else ""
            )
            highlights_html = "".join(
                f"<li>{escape(item)}</li>" for item in exp["highlights"]
            )
            tags_html = "".join(
                f'<span class="badge-pill">{escape(tag)}</span>' for tag in exp["tags"]
            )

            st.markdown(
                f'<div class="{card_cls}">'
                f'<div class="timeline-role">{escape(exp["role"])}</div>'
                f'<p class="timeline-context">{escape(exp["context"])}</p>'
                f'{mission_html}'
                f'<ul class="timeline-list">{highlights_html}</ul>'
                f'<div>{tags_html}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )

            if exp["modules"]:
                st.markdown(
                    '<div class="modules-section-label">Simulateurs & travaux associés</div>',
                    unsafe_allow_html=True,
                )
                _render_module_grid(exp["modules"], page_objects, cols=3)

        if idx < len(EXPERIENCES) - 1:
            st.markdown("<hr>", unsafe_allow_html=True)

    # --- Formations & Diplômes ---
    st.markdown(
        '<div class="timeline-section-heading" style="margin-top: 2.2rem;">Formations & Diplômes</div>',
        unsafe_allow_html=True,
    )

    for edu in EDUCATION:
        col_rail, col_card = st.columns([1.15, 3.85], gap="large")

        with col_rail:
            st.markdown(
                f'<div class="timeline-rail">'
                f'<span class="timeline-dot"></span>'
                f'<div class="timeline-period">{escape(edu["period"])}</div>'
                f'<div class="timeline-company">{escape(edu["institution"])}</div>'
                f'<div class="timeline-location">{escape(edu["location"])}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )

        with col_card:
            desc_html = (
                f'<p class="edu-desc">{escape(edu["description"])}</p>'
                if edu["description"]
                else ""
            )
            st.markdown(
                f'<div class="edu-card">'
                f'<div class="edu-degree">{escape(edu["degree"])}</div>'
                f'{desc_html}'
                f'</div>',
                unsafe_allow_html=True,
            )

    # --- Compétences, Engagements & Langues ---
    st.markdown(
        '<div class="timeline-section-heading" style="margin-top: 2.2rem;">Compétences, Engagements & Langues</div>',
        unsafe_allow_html=True,
    )

    col_comp, col_side = st.columns([1.8, 1.2], gap="large")

    with col_comp:
        for comp in COMPETENCIES:
            st.markdown(
                f'<div class="exec-card">'
                f'<div class="exec-card-title">{escape(comp["title"])}</div>'
                f'<p class="exec-card-text">{escape(comp["text"])}</p>'
                f'</div>',
                unsafe_allow_html=True,
            )

    with col_side:
        eng_rows = "".join(
            f'<div class="info-list-row">'
            f'<div class="info-list-meta">{escape(item["period"])} · {escape(item["location"])}</div>'
            f'<div>{escape(item["role"])}</div>'
            f'</div>'
            for item in ENGAGEMENTS
        )
        st.markdown(
            f'<div class="info-list-card">'
            f'<div class="exec-card-title">Leadership & Engagements</div>'
            f'{eng_rows}'
            f'</div>',
            unsafe_allow_html=True,
        )

        lang_rows = "".join(
            f'<div class="info-list-row">'
            f'<strong>{escape(item["language"])}</strong> — {escape(item["level"])}'
            f'</div>'
            for item in LANGUAGES
        )
        st.markdown(
            f'<div class="info-list-card">'
            f'<div class="exec-card-title">Langues</div>'
            f'{lang_rows}'
            f'</div>',
            unsafe_allow_html=True,
        )


def _render_index_tab(page_objects: dict[str, st.Page]) -> None:
    """Affiche un index filtrable de l'ensemble des 29 simulateurs."""
    col_filter, col_search = st.columns([2.2, 1.1], gap="medium")

    with col_filter:
        selected_cat = st.pills(
            "Filtrer par domaine",
            options=["Tous", *CATEGORIES],
            default="Tous",
            label_visibility="collapsed",
        )
        if not selected_cat:
            selected_cat = "Tous"

    with col_search:
        query = st.text_input(
            "Rechercher un module",
            placeholder="Ex. ORSA, Smith-Wilson, CSRD, SCR...",
            label_visibility="collapsed",
        ).strip().lower()

    matching_keys: list[str] = []
    for key, meta in MODULES_REGISTRY.items():
        if selected_cat != "Tous" and meta["category"] != selected_cat:
            continue
        if query:
            contexts = get_contexts_for_module(key)
            haystack = " ".join(
                [
                    meta["title"],
                    meta["short_desc"],
                    meta["category"],
                    *(label for label, _, _ in contexts),
                ]
            ).lower()
            if query not in haystack:
                continue
        matching_keys.append(key)

    st.caption(f"{len(matching_keys)} module(s) affiché(s) sur {len(MODULES_REGISTRY)}")

    if not matching_keys:
        st.info("Aucun module ne correspond à votre recherche.")
        return

    cols = 3
    for start in range(0, len(matching_keys), cols):
        row_keys = matching_keys[start : start + cols]
        columns = st.columns(cols, gap="medium")
        for col, key in zip(columns, row_keys):
            meta = MODULES_REGISTRY[key]
            contexts = get_contexts_for_module(key)
            origin_label = " · ".join(f"{label} ({period})" for label, period, _ in contexts)
            with col:
                st.markdown(
                    f'<div class="index-card">'
                    f'<div>'
                    f'<div class="index-card-cat">{escape(meta["category"])}</div>'
                    f'<div class="index-card-title">{escape(meta["title"])}</div>'
                    f'<div class="index-card-desc">{escape(meta["short_desc"])}</div>'
                    f'</div>'
                    f'<div class="index-card-origin">{escape(origin_label)}</div>'
                    f'</div>',
                    unsafe_allow_html=True,
                )
                st.page_link(
                    page_objects[key],
                    label="Ouvrir le module  →",
                    use_container_width=True,
                )


def show_home() -> None:
    """Point d'entrée de la page d'accueil chronologique."""
    _render_hero()
    tab_timeline, tab_index = st.tabs(["Parcours chronologique", "Index des simulateurs"])
    with tab_timeline:
        _render_timeline_tab(PAGE_OBJECTS)
    with tab_index:
        _render_index_tab(PAGE_OBJECTS)


def render_module_topbar(
    active_key: str,
    home_page: st.Page,
    page_objects: dict[str, st.Page],
) -> None:
    """Affiche une barre de navigation sobre en haut de chaque module."""
    meta = MODULES_REGISTRY[active_key]
    contexts = get_contexts_for_module(active_key)

    col_back, col_crumb = st.columns([1.2, 3.0], gap="medium")
    with col_back:
        st.page_link(home_page, label="← Retour au parcours")

    with col_crumb:
        if contexts:
            ctx_label, ctx_period, _ = contexts[0]
            crumb_text = (
                f"{escape(ctx_label)} ({escape(ctx_period)}) &nbsp;·&nbsp; "
                f"<strong>{escape(meta['title'])}</strong>"
            )
        else:
            crumb_text = f"<strong>{escape(meta['title'])}</strong>"
        st.markdown(
            f'<div class="module-topbar-crumb">{crumb_text}</div>',
            unsafe_allow_html=True,
        )

    siblings = get_sibling_modules(active_key)
    if siblings:
        with st.expander("Explorer les autres modules de cette expérience", expanded=False):
            _render_module_grid(siblings, page_objects, cols=3)

    st.markdown("<hr>", unsafe_allow_html=True)


# --- 2. DÉFINITION DES PAGES ET NAVIGATION MASQUÉE ---
HOME_PAGE = st.Page(show_home, title="Parcours — Nicolas Rivollet", default=True)
PAGE_OBJECTS: dict[str, st.Page] = {
    key: st.Page(meta["path"], title=meta["title"], url_path=meta["url_path"])
    for key, meta in MODULES_REGISTRY.items()
}
PAGE_TO_KEY: dict[st.Page, str] = {page: key for key, page in PAGE_OBJECTS.items()}

pg = st.navigation([HOME_PAGE, *PAGE_OBJECTS.values()], position="hidden")

# --- 3. EXÉCUTION ---
if pg != HOME_PAGE and pg in PAGE_TO_KEY:
    render_module_topbar(PAGE_TO_KEY[pg], HOME_PAGE, PAGE_OBJECTS)

pg.run()
