"""The versions of the invitation, all built from site.html by build.py.

Each version lists its folder on the site and the text it changes, as
(old, new, how many times old appears) for the English page and for the Gujarati page.
The build stops if a count doesn't match, so a change can't silently miss.
Shared design and wording go in site.html (and gu.py for Gujarati); only what
differs between versions goes here.
"""

SITE = 'https://jbvadher.github.io/chhaya-weds-jaydip/'

# The groom's family copy: one folder down, at groom/ and groom/gu/
GROOM_EN = [
    # where it lives: the share link and link preview, the files it shares one folder up
    (f'<meta property="og:url" content="{SITE}">', f'<meta property="og:url" content="{SITE}groom/">', 1),
    (f"url: '{SITE}',", f"url: '{SITE}groom/',", 1),
    ('<link rel="apple-touch-icon" href="apple-touch-icon.png">', '<link rel="apple-touch-icon" href="../apple-touch-icon.png">', 1),
    ('<audio id="song" src="song.mp3"', '<audio id="song" src="../song.mp3"', 1),
    ("const OPEN_KEY = 'cjOpen',", "const OPEN_KEY = 'cjOpenGroom',", 1),
    # the surname is spelt Shindhav
    ('Sendhav', 'Shindhav', 3),
    # day 2: the jaan sets off from the groom's side
    ("""n: 'Jaan Aagman', d: "The groom's jaan arrives with music.",""",
     """n: 'Jaan Prasthan', d: "The groom's jaan sets off with music.",""", 1),
    # day 2: breakfast at 7:30 AM
    ("{ at: '07:00', till: '09:30', t: '7:00 AM', n: 'Breakfast',",
     "{ at: '07:30', till: '09:30', t: '7:30 AM', n: 'Breakfast',", 1),
    # hometowns, on the couple cards
    ('<p class="kin"><span>Sister of</span>Dr.&nbsp;Gaurav Manubhai Shindhav</p>',
     '<p class="kin"><span>Sister of</span>Dr.&nbsp;Gaurav Manubhai Shindhav</p>\n'
     '          <p class="kin"><span>Hometown</span>Tuvad, now living in Surat</p>', 1),
    ('<p class="kin"><span>Brother of</span>Dr.&nbsp;Jinal Nikhil Lalvani</p>',
     '<p class="kin"><span>Brother of</span>Dr.&nbsp;Jinal Nikhil Lalvani</p>\n'
     '          <p class="kin"><span>Hometown</span>Bhupgadh, now living in Anand</p>', 1),
]

GROOM_GU = [
    (f'<meta property="og:url" content="{SITE}gu/">', f'<meta property="og:url" content="{SITE}groom/gu/">', 1),
    (f"url: '{SITE}gu/',", f"url: '{SITE}groom/gu/',", 1),
    ('<link rel="apple-touch-icon" href="../apple-touch-icon.png">', '<link rel="apple-touch-icon" href="../../apple-touch-icon.png">', 1),
    ('<audio id="song" src="../song.mp3"', '<audio id="song" src="../../song.mp3"', 1),
    ("const OPEN_KEY = 'cjOpenGu',", "const OPEN_KEY = 'cjOpenGroomGu',", 1),
    ('સેંધવ', 'શિંધવ', 3),
    ("n: 'જાન આગમન', d: 'વાજતે ગાજતે વરરાજાની જાનનું આગમન.',",
     "n: 'જાન પ્રસ્થાન', d: 'વાજતે ગાજતે વરરાજાની જાનનું પ્રસ્થાન.',", 1),
    ("{ at: '07:00', till: '09:30', t: 'સવારે 7:00', n: 'નાસ્તો',",
     "{ at: '07:30', till: '09:30', t: 'સવારે 7:30', n: 'નાસ્તો',", 1),
    ('ભાઈ</span>ડૉ.&nbsp;ગૌરવ મનુભાઈ શિંધવ</p>',
     'ભાઈ</span>ડૉ.&nbsp;ગૌરવ મનુભાઈ શિંધવ</p>\n'
     '          <p class="kin"><span>મૂળ વતન</span>તુવડ, હાલ સુરત</p>', 1),
    ('બહેન</span>ડૉ.&nbsp;જીનલ નિખિલ લાલવાણી</p>',
     'બહેન</span>ડૉ.&nbsp;જીનલ નિખિલ લાલવાણી</p>\n'
     '          <p class="kin"><span>મૂળ વતન</span>ભૂપગઢ, હાલ આણંદ</p>', 1),
]

VERSIONS = [
    {'name': 'bride', 'folder': '', 'en': [], 'gu': []},          # the main invitation, at the site's root
    {'name': 'groom', 'folder': 'groom', 'en': GROOM_EN, 'gu': GROOM_GU},
]
