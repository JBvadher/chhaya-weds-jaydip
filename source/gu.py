# Make the Gujarati page from the English source: same design, Gujarati words
import json, pathlib, re
GU = json.load(open(pathlib.Path(__file__).with_name('words_gu.json'), encoding='utf-8'))
BASE = 'https://jbvadher.github.io/chhaya-weds-jaydip/'

W_GU = r"""const W = {
  bride: 'છાયા', groom: 'જયદીપ',
  target: '2027-01-28T12:35:00+05:30',
  url: 'https://jbvadher.github.io/chhaya-weds-jaydip/gu/',
  ics: 'chhaya-weds-jaydip.ics',
  venue: { name: 'જલારામ મંદિર પાર્ટી પ્લોટ', address: 'રાધનપુર રોડ, હારીજ, ગુજરાત', maps: 'https://www.google.com/maps/place/jalaram+mandir+harij/data=!4m2!3m1!1s0x395b86e72ebf1ad9:0xf802360d1b108d32' },
  days: [
    { tab: 'બુધ, 27 જાન્યુ.', date: '2027-01-27', title: 'બુધવાર, 27 જાન્યુઆરી 2027', tithi: 'પોષ વદ છઠ, વિક્રમ સંવત 2083', start: '08:00', end: '23:30',
      events: [
        { at: '08:00', t: 'સવારે 8:00', n: 'ગણેશ સ્થાપના', d: 'શુભ દિવસોના આશીર્વાદ માટે ગણપતિનું સ્થાપન.', i: 'kalash' },
        { at: '08:30', t: 'સવારે 8:30', n: 'લગ્ન લેખન', d: 'લગ્ન પત્રિકા, એટલે કે લગ્નનો શુભ પત્ર લખાય છે.', i: 'scroll' },
        { at: '10:35', t: 'સવારે 10:35', n: 'મંડપ મુહૂર્ત', d: 'શુભ ઘડીએ માંડવો રોપાય છે.', i: 'mandap' },
        { at: '11:00', till: '13:00', t: 'સવારે 11:00 થી બપોરે 1:00', n: 'ગ્રહ શાંતિ', d: 'સુખ, શાંતિ અને આશીર્વાદ માટે નવગ્રહ પૂજન.', i: 'havan' },
        { at: '11:00', till: '13:30', t: 'સવારે 11:00', n: 'ભોજન', i: 'thali', meal: true },
        { at: '16:00', till: '18:00', t: 'સાંજે 4:00', n: 'પીઠી', d: 'હળદર, ફૂલો અને ખૂબ બધું હાસ્ય.', dress: 'ડ્રેસ કોડ: ગલગોટા પીળો', i: 'haldi' },
        { at: '19:30', till: '21:00', t: 'સાંજે 7:30', n: 'રાત્રિ ભોજન', i: 'thali', meal: true },
        { at: '20:30', till: '23:30', t: 'રાત્રે 8:30', n: 'રાસ ગરબા અને સંગીત', d: 'દાંડિયા, ઢોલ અને મોડી રાત સુધી રાસ ગરબા.', i: 'dandiya' }
      ] },
    { tab: 'ગુરુ, 28 જાન્યુ.', date: '2027-01-28', title: 'ગુરુવાર, 28 જાન્યુઆરી 2027', tithi: 'પોષ વદ સાતમ, વિક્રમ સંવત 2083', start: '07:00', end: '17:00',
      events: [
        { at: '07:00', till: '09:00', t: 'સવારે 7:00', n: 'જાન આગમન', d: 'વાજતે ગાજતે વરરાજાની જાનનું આગમન.', i: 'dhol' },
        { at: '07:00', till: '09:30', t: 'સવારે 7:00', n: 'નાસ્તો', i: 'thali', meal: true },
        { at: '11:00', till: '13:30', t: 'સવારે 11:00', n: 'ભોજન', i: 'thali', meal: true },
        { at: '12:35', till: '16:30', t: 'બપોરે 12:35', n: 'હસ્ત મેળાપ', d: 'શુભ ઘડીએ છાયા અને જયદીપનો હસ્ત મેળાપ.', i: 'knot', main: true },
        { at: '16:30', till: '17:30', t: 'સાંજે 4:30', n: 'કન્યા વિદાય', d: 'પ્રેમ અને આશીર્વાદ સાથે છાયાની વિદાય.', i: 'doli' }
      ] }
  ]
};"""

L_GU = r"""const L = {
  blessCount: n => `છાયા &amp; જયદીપને <b>${n.toLocaleString('en-IN')}</b> આશીર્વાદ ${n === 1 ? 'મળ્યો' : 'મળ્યા'}`,
  blessFirst: 'છાયા &amp; જયદીપને સૌથી પહેલા આશીર્વાદ આપો',
  locale: 'gu-IN', day: 'દિવસ', gcal: 'Google Calendar', ics: 'Apple / Outlook', now: 'અત્યારે ચાલુ', next: 'હવે પછી',
  hmSk: '<p class="ev-sk" lang="sa">गृभ्णामि ते सौभगत्वाय हस्तं</p><p class="ev-sk-en">“સૌભાગ્ય માટે હું તારો હાથ ગ્રહણ કરું છું.” ઋગ્વેદ 10.85.36</p>',
  directions: 'રસ્તો જુઓ', shareLoc: 'સ્થળ શેર કરો',
  units: [['દિવસ', 'દિવસ'], ['કલાક', 'કલાક'], ['મિનિટ', 'મિનિટ'], ['સેકન્ડ', 'સેકન્ડ']],
  married: 'શુભ લગ્ન સંપન્ન', thanks: 'આપના આશીર્વાદ બદલ આભાર',
  tz: (s, z) => `તમારા સમય મુજબ: ${s}${z ? ' (' + z + ')' : ''}`,
  play: 'સંગીત ચાલુ કરો', pause: 'સંગીત બંધ કરો',
  calTitle: 'છાયા & જયદીપના શુભ લગ્ન', calDay: n => ' (દિવસ ' + n + ')', calSoon: ' આવતીકાલે',
  invite: u => `*છાયા & જયદીપના શુભ લગ્ન*\nહસ્ત મેળાપ: ગુરુવાર, 28 જાન્યુઆરી 2027, બપોરે 12:35\nજલારામ મંદિર પાર્ટી પ્લોટ, હારીજ\n\nઆમંત્રણ જુઓ:\n${u}`,
  shareInv: 'આમંત્રણ શેર કરો', shareInvSub: 'WhatsApp પર મોકલો અથવા લિંક કૉપિ કરો.', copyLink: 'લિંક કૉપિ કરો', linkCopied: 'લિંક કૉપિ થઈ ગઈ',
  shareVenue: 'સ્થળ શેર કરો', copyLoc: 'સ્થળ કૉપિ કરો', locCopied: 'સ્થળ કૉપિ થઈ ગયું', copyBelow: 'નીચેથી કૉપિ કરો'
};
"""

PAIRS = [
  ('<html lang="en">', '<html lang="gu">', 1),
  ('<title>Chhaya weds Jaydip</title>', '<title>છાયા & જયદીપ | શુભ લગ્ન</title>', 1),
  ('<meta name="description" content="Chhaya weds Jaydip. Hast Melap on Thursday, 28 January 2027 at 12:35 PM, Jalaram Mandir Party Plot, Harij, Gujarat.">',
   '<meta name="description" content="છાયા & જયદીપના શુભ લગ્ન. હસ્ત મેળાપ: ગુરુવાર, 28 જાન્યુઆરી 2027, બપોરે 12:35, જલારામ મંદિર પાર્ટી પ્લોટ, હારીજ, ગુજરાત.">', 1),
  ('<meta property="og:title" content="Chhaya weds Jaydip">', '<meta property="og:title" content="છાયા & જયદીપ | શુભ લગ્ન">', 1),
  ('<meta property="og:description" content="27 and 28 January 2027, Jalaram Mandir Party Plot, Harij. Hast Melap at 12:35 PM. Open the invitation.">',
   '<meta property="og:description" content="27 અને 28 જાન્યુઆરી 2027, જલારામ મંદિર પાર્ટી પ્લોટ, હારીજ. હસ્ત મેળાપ બપોરે 12:35. આમંત્રણ ખોલો.">', 1),
  ('<meta property="og:url" content="https://jbvadher.github.io/chhaya-weds-jaydip/">', '<meta property="og:url" content="https://jbvadher.github.io/chhaya-weds-jaydip/gu/">', 1),
  ('<meta property="og:image" content="https://jbvadher.github.io/chhaya-weds-jaydip/og-image.jpg">', '<meta property="og:image" content="https://jbvadher.github.io/chhaya-weds-jaydip/gu/og-image.jpg">', 1),
  ('<link rel="apple-touch-icon" href="apple-touch-icon.png">', '<link rel="apple-touch-icon" href="../apple-touch-icon.png">', 1),
  ('<audio id="song" src="song.mp3"', '<audio id="song" src="../song.mp3"', 1),
  ('aria-label="Ganpati"', 'aria-label="ગણપતિ"', 2),
  ('<span id="openLabel">Open the invitation</span>', '<span id="openLabel">આમંત્રણ ખોલો</span>', 1),
  ('<a class="lang" href="gu/" hreflang="gu" lang="gu">ગુજરાતી</a>', '<a class="lang" href="../" hreflang="en" lang="en">English</a>', 1),
  ('<p class="tog">Together with their families</p>', '<p class="tog">પરિવારજનોના આશીર્વાદ સાથે</p>', 1),
  ('<p class="inv">invite you to bless their wedding</p>', '<p class="inv">ના શુભ લગ્ન પ્રસંગે આપ સહકુટુંબ પધારશોજી</p>', 1),
  ('<p class="wd">Wednesday &amp; Thursday</p>', '<p class="wd">બુધવાર અને ગુરુવાર</p>', 1),
  ('aria-label="27 and 28"', 'aria-label="27 અને 28"', 1),
  ('<p class="dm">January 2027</p>', '<p class="dm">જાન્યુઆરી 2027</p>', 1),
  ('<p class="sr">Countdown to the wedding on Thursday, 28 January 2027 at 12:35 PM India time.</p>', '<p class="sr">ગુરુવાર, 28 જાન્યુઆરી 2027, બપોરે 12:35 (ભારતીય સમય) સુધીનું કાઉન્ટડાઉન.</p>', 1),
  ('<p class="cd-t" id="cdT">Counting down to the wedding</p>', '<p class="cd-t" id="cdT">શુભ લગ્નને બાકી</p>', 1),
  ('<span id="lbD">days</span>', '<span id="lbD">દિવસ</span>', 1), ('<span id="lbH">hours</span>', '<span id="lbH">કલાક</span>', 1),
  ('<span id="lbM">minutes</span>', '<span id="lbM">મિનિટ</span>', 1), ('<span id="lbS">seconds</span>', '<span id="lbS">સેકન્ડ</span>', 1),
  ('<a class="cue" href="#blessing">Scroll down<svg', '<a class="cue" href="#blessing">નીચે જુઓ<svg', 1),
  ('Her name means shade, the gentle kind that shelters you on a bright day.', 'છાયા એટલે શીતળ છાંયડો, જે તડકામાં પણ ઠંડક અને રક્ષણ આપે.', 1),
  ('His name means a lamp of victory.', 'જયદીપ એટલે વિજયનો દીપ.', 1),
  ('Auspicious is Lord Vishnu, auspicious is the one whose banner bears Garuda, auspicious is the lotus-eyed one: Hari is the home of all that is auspicious.',
   'ભગવાન વિષ્ણુ મંગલમય છે, ગરુડધ્વજ મંગલમય છે, કમળ સમાન નેત્રવાળા પ્રભુ મંગલમય છે; શ્રી હરિ સર્વ મંગલનું ધામ છે.', 1),
  ('<h2 class="cap rv">The Couple</h2>', '<h2 class="cap rv">વર-કન્યા</h2>', 1),
  ('<p class="who">The bride</p>', '<p class="who">કન્યા</p>', 1), ('<p class="who">The groom</p>', '<p class="who">વર</p>', 1),
  ('<p class="meaning">shade that shelters</p>', '<p class="meaning">શીતળ છાંયડો</p>', 1), ('<p class="meaning">lamp of victory</p>', '<p class="meaning">વિજયનો દીપ</p>', 1),
  ('<p class="kin"><span>Daughter of</span>Smt.&nbsp;Lilaben &amp; Shri&nbsp;Manubhai Ratubhai Sendhav</p>', '<p class="kin"><span>માતા-પિતા</span>શ્રીમતી&nbsp;લીલાબેન અને શ્રી&nbsp;મનુભાઈ રતુભાઈ સેંધવ</p>', 1),
  ('<p class="kin"><span>Sister of</span>Dr.&nbsp;Gaurav Manubhai Sendhav</p>', '<p class="kin"><span>ભાઈ</span>ડૉ.&nbsp;ગૌરવ મનુભાઈ સેંધવ</p>', 1),
  ('<p class="kin"><span>Son of</span>Smt.&nbsp;Ramaben &amp; Dr.&nbsp;Bhupatbhai Mavjibhai Vadher</p>', '<p class="kin"><span>માતા-પિતા</span>શ્રીમતી&nbsp;રમાબેન અને ડૉ.&nbsp;ભૂપતભાઈ માવજીભાઈ વાઢેર</p>', 1),
  ('<p class="kin"><span>Brother of</span>Dr.&nbsp;Jinal Nikhil Lalvani</p>', '<p class="kin"><span>બહેન</span>ડૉ.&nbsp;જીનલ નિખિલ લાલવાણી</p>', 1),
  ('Light and shade have always belonged together. On 28 January, they make it official.', 'પ્રકાશ અને છાંયો હંમેશાંથી સાથે જ છે. 28 જાન્યુઆરીએ બંને જીવનભરના સાથી બનશે.', 1),
  ('With seven steps together, become my friend.', 'સાત પગલાં સાથે ચાલીને મારો સખા બન.', 1),
  ('<h2 class="cap rv">Celebrations</h2>', '<h2 class="cap rv">શુભ પ્રસંગો</h2>', 1),
  ('<p class="sub rv">Two days of rituals, music and blessings</p>', '<p class="sub rv">વિધિ, સંગીત અને આશીર્વાદના બે દિવસ</p>', 1),
  ('<h3>Save both days</h3>', '<h3>બંને દિવસ કેલેન્ડરમાં સાચવો</h3>', 1),
  ('<p>One tap adds the whole wedding, 27 and 28 January, to your calendar.</p>', '<p>એક ટેપમાં 27 અને 28 જાન્યુઆરીના બધા પ્રસંગો તમારા કેલેન્ડરમાં ઉમેરાશે.</p>', 1),
  ('<h2 class="cap rv">Venue</h2>', '<h2 class="cap rv">સ્થળ</h2>', 1),
  ('aria-label="Open Jalaram Mandir Party Plot in Google Maps"', 'aria-label="જલારામ મંદિર પાર્ટી પ્લોટ Google Mapsમાં ખોલો"', 1),
  ('<span class="mlab town" aria-hidden="true">Harij</span>', '<span class="mlab town" aria-hidden="true">હારીજ</span>', 1),
  ('<span class="mlab road" aria-hidden="true">Radhanpur Road</span>', '<span class="mlab road" aria-hidden="true">રાધનપુર રોડ</span>', 1),
  ('<span class="mlab pin" aria-hidden="true">Jalaram Mandir Party Plot</span>', '<span class="mlab pin" aria-hidden="true">જલારામ મંદિર પાર્ટી પ્લોટ</span>', 1),
  ('</svg>Open in Google Maps</span>', '</svg>Google Mapsમાં ખોલો</span>', 1),
  ('<use href="#i-bloom"/></svg>Give your blessings</button>', '<use href="#i-bloom"/></svg>આશીર્વાદ આપો</button>', 1),
  ('<use href="#i-share"/></svg>Share the invitation</button>', '<use href="#i-share"/></svg>આમંત્રણ શેર કરો</button>', 1),
  ('<p class="sign">With love,</p>', '<p class="sign">સ્નેહ સહ,</p>', 1),
  ('<p class="sign-n">Chhaya &amp; Jaydip</p>', '<p class="sign-n">છાયા &amp; જયદીપ</p>', 1),
  ('<p class="sign-f">and the Sendhav and Vadher families</p>', '<p class="sign-f">તથા સેંધવ અને વાઢેર પરિવાર</p>', 1),
  ('<p class="foot num">27 and 28 January 2027 · Harij, Gujarat</p>', '<p class="foot num">27 અને 28 જાન્યુઆરી 2027 · હારીજ, ગુજરાત</p>', 1),
  ('<p class="sh-t" id="shTitle">Share the invitation</p>', '<p class="sh-t" id="shTitle">આમંત્રણ શેર કરો</p>', 1),
  ('<span id="shCopyL">Copy link</span>', '<span id="shCopyL">લિંક કૉપિ કરો</span>', 1),
  ('<button type="button" class="sh-x" data-close>Close</button>', '<button type="button" class="sh-x" data-close>બંધ કરો</button>', 1),
  ('aria-label="Play music"', 'aria-label="સંગીત ચાલુ કરો"', 1),
  ("const OPEN_KEY = 'cjOpen',", "const OPEN_KEY = 'cjOpenGu',", 1),
]

CSS_GU = """<style>
html[lang=gu]{--serif:"Noto Serif Gujarati","Cormorant Garamond",Georgia,serif;--caps:"Noto Serif Gujarati","Cinzel",Georgia,serif;--script:"Rasa","Great Vibes",serif}
html[lang=gu] *{letter-spacing:0!important;font-style:normal!important}
html[lang=gu] body{line-height:1.62}
html[lang=gu] .u b,html[lang=gu] .dn,html[lang=gu] .wed{font-family:"Cormorant Garamond",Georgia,serif}
html[lang=gu] .pname,html[lang=gu] .sign-n{font-weight:700;line-height:1.3}
html[lang=gu] .pname{margin-top:4px;font-size:clamp(48px,13.6vw,80px)}
html[lang=gu] .couple .cm{font-size:clamp(16px,4.4vw,21px)}
html[lang=gu] .sign-n{font-size:clamp(34px,9.4vw,52px)}
html[lang=gu] .names{font-size:clamp(70px,20vw,128px)}
@media (min-width:760px){html[lang=gu] .names{font-size:96px}}
html[lang=gu] .big{font-size:min(10.6vw,70px)}
html[lang=gu] .cap{font-size:clamp(28px,7.6vw,42px);line-height:1.35}
html[lang=gu] .who{font-size:14.5px}
html[lang=gu] .meaning{font-size:16px}
html[lang=gu] .kin{font-size:15px}
html[lang=gu] .kin span{font-size:14px}
html[lang=gu] .cd-t{font-size:13.5px}
html[lang=gu] .u span{font-size:12.5px}
html[lang=gu] .dm{font-size:17px;padding-left:0}
html[lang=gu] .wd,html[lang=gu] .tog,html[lang=gu] .inv{font-size:17.5px}
html[lang=gu] .tab .tn{font-size:15px}
html[lang=gu] .tab .td{font-size:16px}
html[lang=gu] .ev-t{font-size:15px}
html[lang=gu] .evb h4{font-size:21px}
html[lang=gu] .evb .d{font-size:16px}
html[lang=gu] .btn{font-size:16px}
html[lang=gu] .open-btn{font-size:18px}
html[lang=gu] .mlab{font-size:12.5px}
html[lang=gu] .mopen{font-size:13px}
html[lang=gu] .cue{font-size:14px}
html[lang=gu] .foot{font-size:14px}
html[lang=gu] .sh-t{font-size:17px}
html[lang=gu] .skip{font-size:14px}
html[lang=gu] .cal h3{font-size:18px}
html[lang=gu] .badge{font-size:12px}
html[lang=gu] .ls{font-size:19px}
html[lang=gu] .bcount{font-size:16px}
</style>
"""

def make(s):
    for a, b, n in PAIRS:
        c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
    a = s.index('const W = {'); b = s.index('\n};', a) + 3; s = s[:a] + W_GU + s[b:]
    a = s.index('const L = {'); b = s.index('/* ---------- end of words ---------- */'); s = s[:a] + L_GU + s[b:]
    def wsvg(w, extra): return w['svg'].replace('style="--w:', f'style="{extra}--w:', 1)
    a = s.index('<h1 class="names"><span class="sr">Chhaya and Jaydip</span>'); b = s.index('</h1>', a) + 5
    s = s[:a] + '<h1 class="names"><span class="sr">છાયા અને જયદીપ</span>' + wsvg(GU['chhaya'], '--d0:1s;--step:.25s;--dur:.7s;') + wsvg(GU['amp'], '--d0:2.1s;--dur:.8s;') + wsvg(GU['jaydip'], '--d0:2.4s;--step:.25s;--dur:.7s;') + '</h1>' + s[b:]
    for key, en in (('chhaya', 'Chhaya'), ('jaydip', 'Jaydip')):
        a = s.index(f'<h3 class="pname"><span class="sr">{en}</span>'); b = s.index('</h3>', a) + 5
        s = s[:a] + f'<h3 class="pname"><span class="sr">{dict(chhaya="છાયા", jaydip="જયદીપ")[key]}</span>' + wsvg(GU[key], '--d0:.5s;--step:.3s;--dur:.85s;').replace('class="wr nm"', 'class="wr cpn"', 1) + '</h3>' + s[b:]
    a = s.index('<h2 class="big"><span class="sr">We look forward to celebrating with you</span>'); b = s.index('</h2>', a) + 5
    s = s[:a] + '<h2 class="big"><span class="sr">આપની પધરામણીની આતુરતાથી રાહ જોઈએ છીએ</span>' + wsvg(GU['l1'], '--d0:.15s;--step:.07s;--dur:.4s;') + wsvg(GU['l2'], '--d0:1.2s;--step:.06s;--dur:.4s;') + '</h2>' + s[b:]
    s = s.replace('</head>', CSS_GU + '</head>', 1)
    left = [m for m in ['Chhaya', 'Jaydip', 'Sendhav', 'Vadher', 'Harij'] if re.search(r'>[^<{]*\b' + m + r'\b[^<]*<', s)]
    return s, left
