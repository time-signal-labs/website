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
        # The arrow at the bottom of the first screen links to the content below.
        more = (
            '<a class="hero-more" href="#more" aria-label="Scroll to more information">'
            '<svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" '
            'fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></a>'
        )
        body = _HERO_TOP.sub(r'<div class="hero-top">\1' + more.replace('\\', '\\\\') + '</div>', context['body'], count=1)
        # Break the heading after "algorithms", so it reads
        # "Machine learning algorithms / for time series data".
        body = body.replace(
            '<h1>Machine learning algorithms for time series data',
            '<h1>Machine learning algorithms<br>for time series data',
            1,
        )
        context['body'] = body


def setup(app):
    app.connect('html-page-context', _wrap_hero_top)
