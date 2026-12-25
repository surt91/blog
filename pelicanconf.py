#!/usr/bin/env python
# -*- coding: utf-8 -*- #
from __future__ import unicode_literals

AUTHOR = 'surt91'
SITENAME = 'möchte&shy;gern&shy;geek'
# SITESUBTITLE = 'lorem ipsum dolor sit amet'
SITEURL = 'https://blog.schawe.me'

PINNED_POST = "welcome"

TYPOGRIFY = True

DATE_FORMATS = {
    'de': '%d.%m.%Y',
    'en': '%m/%d/%Y',
}

DEFAULT_METADATA = {
    'status': 'draft',
}

THEME = 'themes/purepelican'
from themes.purepelican.settings import *

PLUGIN_PATHS = ['plugins']
PLUGINS = [
    "assets",
    "render_math",
    "tipue_search",
    "neighbors",
    "sitemap",
    "i18n_subsites",
    "doi_details",
    "image_dimensions",
]

DEFAULT_LANG = "de"
I18N_SUBSITES = {
    # 'de': {
    #     'SITE_DESCRIPTION': 'Dinge, die ich für hübsch, praktisch oder interessant halte.',
    # }
    'en': {
        'SITE_DESCRIPTION': 'Things I consider pretty, practical or interesting.',
        'FEED_DOMAIN': SITEURL + '/en',
    }
}

# do not generate (hidden) copies of untranslated articles in the subsites
I18N_UNTRANSLATED_ARTICLES = 'remove'

MATH_JAX = {
    # the theme loads MathJax on pages with math
    "auto_insert": False,
    "process_summary": False,
}

JINJA_ENVIRONMENT = {"extensions": ['jinja2.ext.i18n']}

READERS = {"html": None}
STATIC_PATHS = [
    'extra/manifest.json',
    'extra/_headers',
    'extra/favicon.ico',
    'extra/icons',
    'theme/images',
    'extra/googlee1eadb2ddedaa639.html',
    'extra/robots.txt',
    'extra/service-worker.js',
    'img',
    'vid',
    'js',
]

EXTRA_PATH_METADATA = {
    'extra/manifest.json': {'path': 'manifest.json'},
    'extra/_headers': {'path': '_headers'},
    'extra/favicon.ico': {'path': 'favicon.ico'},
    'extra/googlee1eadb2ddedaa639.html': {'path': 'googlee1eadb2ddedaa639.html'},
    'extra/robots.txt': {'path': 'robots.txt'},
    'extra/service-worker.js': {'path': 'service-worker.js'},
}

SITE_DESCRIPTION = 'Dinge, die ich für hübsch, praktisch oder interessant halte.'
FEATURED_IMAGE = 'https://blog.schawe.me/img/logo.png'

SITEMAP = {
    'format': 'xml',
    'exclude': [r'404\.html', r'search\.html'],
    'priorities': {
        'articles': 0.5,
        'indexes': 0.5,
        'pages': 0.5
    },
    'changefreqs': {
        'articles': 'monthly',
        'indexes': 'daily',
        'pages': 'monthly'
    }
}

PATH = 'content'

# committed cache of the publication data, update with DOI_REFRESH=1 make html
DOI_CACHE = 'doi_cache.json'

TIMEZONE = 'Europe/Berlin'

# Feed generation is usually not desired when developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# Social widget
# (linktext, link, [font awesome symbol])
SOCIAL = (
    ('Ich', 'https://hendrik.schawe.me', 'fas fa-user'),
    ('GitHub', 'https://github.com/surt91'),
    ('Email', 'mailto:hendrik.schawe+blog@gmail.com', 'fas fa-envelope'),
    ('Twitter', 'https://twitter.com/surt91'),
)

DEFAULT_PAGINATION = 3
LOAD_CONTENT_CACHE = False

# Uncomment following line if you want document-relative URLs when developing
RELATIVE_URLS = True
