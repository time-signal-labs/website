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
    r'(<h1>.*?</h1>\s*(?:<p class="hero-sub">.*?</p>\s*)?<p class="hero-cta">.*?</p>'
    r'(?:\s*<div class="hero-chart">.*?</div>)?)', re.S
)


def _wrap_hero_top(app, pagename, templatename, context, doctree):
    """Homepage only. The heading's wording, and which part of it is grey, are
    set in index.rst alone."""
    if pagename != 'index':
        return

    # Browser tab title and title meta tags: "Time Signal Labs | <heading>",
    # using the heading written in index.rst. templates/base.html writes the
    # tab title; other pages show "Time Signal Labs | <page title>".
    heading = re.sub(r'<[^>]+>', '', context.get('title') or '').strip()
    if heading:
        context['home_title'] = f'{project} | {heading}'
        context['home_heading'] = heading

    body = context.get('body')
    if not body:
        return

    # Meta description (search results and link previews): the text under the
    # heading in index.rst, so it's written in one place only.
    sub = re.search(r'<p class="hero-sub">(.*?)</p>', body, re.S)
    if sub:
        text = re.sub(r'<[^>]+>', '', sub.group(1))
        context['home_description'] = ' '.join(text.split())

    # Wrap the heading, sentence, buttons and chart in one block (the first
    # screen), so they can be centred together.
    body = _HERO_TOP.sub(r'<div class="hero-top">\1</div>', body, count=1)

    context['body'] = body


def setup(app):
    app.connect('html-page-context', _wrap_hero_top)
