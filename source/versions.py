"""The versions of the invitation, all built from site.html by build.py.

Each version lists its folder on the site and the text it changes, as
(old, new, how many times old appears) for the English page and for the Gujarati page.
The build stops if a count doesn't match, so a change can't silently miss.
Shared design and wording go in site.html (and gu.py for Gujarati); only what
differs between versions goes here.
"""

SITE = 'https://jbvadher.github.io/chhaya-weds-jaydip/'

VERSIONS = [
    {'name': 'bride', 'folder': '', 'en': [], 'gu': []},          # the main invitation, at the site's root
]
