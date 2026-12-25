from themes.purepelican.settings import *

AUTHOR = 'surt91'
SITENAME = 'möchte&shy;gern&shy;geek'
SITEURL = 'https://blog.schawe.me'

PINNED_POST = "welcome"

PLUGINS = [
    "theme_assets",
    "render_math",
    "tipue_search",
    "neighbors",
    "sitemap",
    "i18n_subsites",
    "doi_details",
    "image_dimensions",
    "german_quotes",
]

DEFAULT_LANG = "de"
I18N_SUBSITES = {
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

# files in content/extra, which belong to the root directory
ROOT_FILES = {
    'extra/manifest.json': 'manifest.json',
    'extra/_headers': '_headers',
    'extra/favicon.ico': 'favicon.ico',
    'extra/googlee1eadb2ddedaa639.html': 'googlee1eadb2ddedaa639.html',
    'extra/robots.txt': 'robots.txt',
    'extra/service-worker.js': 'service-worker.js',
    'extra/cname': 'CNAME',
}
STATIC_PATHS = [*ROOT_FILES, 'extra/icons', 'img', 'vid', 'js']
EXTRA_PATH_METADATA = {source: {'path': target} for source, target in ROOT_FILES.items()}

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

# committed cache of the publication data, update with make refresh-doi
DOI_CACHE = 'doi_cache.json'

TIMEZONE = 'Europe/Berlin'

# Social widget
# (linktext, link, [font awesome symbol])
SOCIAL = (
    ('Ich', 'https://hendrik.schawe.me', 'fas fa-user'),
    ('GitHub', 'https://github.com/surt91'),
    ('Email', 'mailto:hendrik.schawe+blog@gmail.com', 'fas fa-envelope'),
    ('Twitter', 'https://twitter.com/surt91'),
)

DEFAULT_PAGINATION = 3

# document-relative URLs when developing
RELATIVE_URLS = True
