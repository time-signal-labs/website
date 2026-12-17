# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------

project = 'Time Signal Labs'
author = 'Flavia Giammarino'
language = 'en'
copyright = 'Copyright © 2026, Flavia Giammarino.'

# -- General configuration ---------------------------------------------------

extensions = [
    'sphinx.ext.githubpages',
    'sphinx_sitemap',
]

templates_path = ['templates']

exclude_patterns = ['docs', '.claude', '.idea', 'Thumbs.db', '.DS_Store']

master_doc = 'index'
sitemap_url_scheme = "{link}"
sitemap_excludes = ['404.html']

# -- Options for HTML output -------------------------------------------------

html_baseurl = 'https://timesignallabs.com/'
html_title = 'Time Signal Labs'
html_short_title = 'Time Signal Labs'
html_favicon = 'static/favicon.ico'
html_static_path = ['static']
# Copied as is to the root of the built site: CNAME, for the custom domain on
# GitHub Pages
html_extra_path = ['extra']
html_css_files = ['custom.css']
html_js_files = ['custom.js']
html_show_sourcelink = False
html_use_index = False
html_domain_indices = False

# -- Theme configuration options ---------------------------------------------

html_theme = 'shibuya'

html_theme_options = {
    'light_logo': '_static/logo.svg',
    'dark_logo': '_static/logo.svg',
    'github_url': 'https://github.com/time-signal-labs',
    'linkedin_url': 'https://www.linkedin.com/company/time-signal-labs',
}

# -- Home page -----------------------------------------------------------------
# The heading, the line under it and the AWS Marketplace button fill the first screen of the
# home page, and the rest of the page follows when scrolling. reStructuredText
# can't put a section title inside a container, so wrap the two in a
# <div class="hero-top"> in the generated HTML, for the CSS to size it.
import re

_HERO_TOP = re.compile(
    r'(<h1>.*?</h1>\s*(?:<p class="hero-sub">.*?</p>\s*)?<p class="hero-cta">.*?</p>)', re.S
)


def _wrap_hero_top(app, pagename, templatename, context, doctree):
    if pagename == 'index' and context.get('body'):
        body = _HERO_TOP.sub(r'<div class="hero-top">\1</div>', context['body'], count=1)
        # Two-tone heading: "Anomaly detection software" in the text colour,
        # "for time series data" in grey on the line below.
        body = body.replace(
            '<h1>Anomaly detection software for time series data',
            '<h1>Anomaly detection software<br><span class="hero-h1-muted">for time series data</span>',
            1,
        )
        # Sentence under the heading: on desktop, start a new line after its
        # first comma (the break is hidden on phones, see custom.css).
        body = re.sub(
            r'(<p class="hero-sub">[^<,]*,)',
            r'\1<br class="hero-sub-break">',
            body,
            count=1,
        )
        context['body'] = body


def setup(app):
    app.connect('html-page-context', _wrap_hero_top)
