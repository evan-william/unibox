"""UniBox's document converter and information pages."""

import streamlit as st

from pages import about, contact, dev_tools, document_tools, media_tools, privacy, terms
from utils.styles import apply_custom_styles


st.set_page_config(
    page_title="UniBox",
    page_icon="📦",
    layout="centered",
    initial_sidebar_state="collapsed",
)
apply_custom_styles()

st.markdown(
    """
    <style>
    [data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"] {
        display: none;
    }

    [data-testid="stMainBlockContainer"] {
        max-width: 62rem !important;
        padding: 3rem clamp(1rem, 5vw, 2rem) !important;
    }

    .unibox-header {
        display: flex;
        flex-wrap: wrap;
        justify-content: space-between;
        align-items: baseline;
        gap: 0.75rem 1.75rem;
        padding-bottom: 1rem;
        border-bottom: 1px solid #494949;
    }

    .unibox-header a {
        color: #f4f2ef;
        text-decoration: none;
    }

    .unibox-wordmark {
        color: #f4f2ef;
        font-size: 1.375rem;
        font-weight: 700;
        letter-spacing: -0.04em;
    }

    .unibox-header nav {
        display: flex;
        flex-wrap: wrap;
        gap: 0.5rem 1rem;
        font-size: 0.875rem;
    }

    .unibox-header nav a:hover,
    .unibox-header nav [aria-current="page"] {
        text-decoration: underline;
        text-underline-offset: 0.3rem;
    }

    .unibox-header a:focus-visible {
        outline: 2px solid #f4f2ef;
        outline-offset: 3px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

pages = {
    "home": ("Tools", None),
    "about": ("About", about.render),
    "privacy": ("Privacy", privacy.render),
    "terms": ("Terms", terms.render),
    "contact": ("Contact", contact.render),
}
page = st.query_params.get("page", "home")
if page not in pages:
    page = "home"

links = []
for route, (label, _) in pages.items():
    current = ' aria-current="page"' if route == page else ""
    links.append(f'<a href="?page={route}"{current}>{label}</a>')

st.markdown(
    '<div class="unibox-header">'
    '<a class="unibox-wordmark" href="?page=home">UniBox</a>'
    f'<nav aria-label="UniBox">{"".join(links)}</nav></div>',
    unsafe_allow_html=True,
)

if page == "home":
    st.title("File converter")
    tools = {
        "Documents": document_tools.render,
        "Media": media_tools.render,
        "Developer": dev_tools.render,
    }
    category = st.radio("Tool category", tuple(tools), horizontal=True)
    tools[category]()
else:
    pages[page][1]()
