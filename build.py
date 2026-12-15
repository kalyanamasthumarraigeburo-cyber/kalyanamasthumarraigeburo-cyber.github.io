"""Builds the static HTML pages for the Kalyanamasthu website.

Edit the content below, then run:  python3 build.py
The shared header/footer live here so every page stays in sync.
"""
from pathlib import Path
import time

ROOT = Path(__file__).parent
VER = time.strftime("%Y%m%d%H%M")  # cache-buster for css/js
PHONE = "9393933429"
WA = "919393933429"
EMAIL = "kalyanamasthumarraigeburo@gmail.com"
YOUTUBE = "https://youtube.com/@mevasu-3429"
ADDRESS_TE = "జె.పి. సెంటర్, మున్సిపల్ ఆఫీస్ ఎదురు రోడ్డు, జంగారెడ్డిగూడెం, ఏలూరు జిల్లా, ఆంధ్రప్రదేశ్"
MAP_Q = "J.P.+Center,+Jangareddygudem,+Andhra+Pradesh"

ICON_WA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.2-.3-.3-.6-.4zM12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2z"/></svg>'
ICON_CALL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1l-2.3 2.2z"/></svg>'
ICON_YT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12a31 31 0 0 0 .5 4.8 3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1c.4-1.6.5-4.8.5-4.8s0-3.2-.5-4.8zM9.7 15V9l5.8 3-5.8 3z"/></svg>'
ICON_MAIL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm0 4-8 5-8-5V6l8 5 8-5v2z"/></svg>'

# Sri Venkateswara Swamy emblem: Shankha, Srivari Namam and Chakra.
VENKATESWARA_SVG = '''<svg viewBox="0 0 300 300" role="img" aria-label="శ్రీ వేంకటేశ్వర స్వామి నామం, శంఖు చక్రాలు">
  <circle cx="150" cy="150" r="140" fill="none" stroke="#fff3c4" stroke-width="3" stroke-dasharray="4 8"/>
  <g transform="translate(150 70)">
    <path d="M-30 30 L0 -22 L30 30 Z" fill="#f6c443" stroke="#7a1424" stroke-width="4"/>
    <circle cx="0" cy="-26" r="8" fill="#f6c443" stroke="#7a1424" stroke-width="3"/>
    <rect x="-36" y="28" width="72" height="12" rx="4" fill="#f6c443" stroke="#7a1424" stroke-width="3"/>
  </g>
  <path d="M112 118 C112 200 132 232 150 232 C168 232 188 200 188 118 L168 118 C168 186 160 206 150 206 C140 206 132 186 132 118 Z" fill="#ffffff" stroke="#7a1424" stroke-width="3"/>
  <path d="M150 122 L150 214" stroke="#d61f26" stroke-width="12" stroke-linecap="round"/>
  <path d="M140 238 Q150 252 160 238" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/>
  <g transform="translate(58 150)">
    <circle r="30" fill="#fff6d6" stroke="#7a1424" stroke-width="4"/>
    <g stroke="#7a1424" stroke-width="3">
      <line x1="0" y1="-28" x2="0" y2="28"/><line x1="-28" y1="0" x2="28" y2="0"/>
      <line x1="-20" y1="-20" x2="20" y2="20"/><line x1="-20" y1="20" x2="20" y2="-20"/>
    </g>
    <circle r="9" fill="#d61f26"/>
  </g>
  <g transform="translate(242 150)">
    <path d="M0 -34 C22 -30 26 -6 18 10 C12 22 4 30 0 34 C-4 30 -12 22 -18 10 C-26 -6 -22 -30 0 -34 Z" fill="#fffdf6" stroke="#7a1424" stroke-width="4"/>
    <path d="M-10 -12 Q0 -22 10 -12 Q0 -2 -8 4" fill="none" stroke="#c9932b" stroke-width="3"/>
  </g>
</svg>'''

NAV = [
    ("index.html", "Home"),
    ("services.html", "Services"),
    ("gallery.html", "Gallery"),
    ("contact.html", "Contact"),
]


def header(active):
    active_attr = ' class="active" aria-current="page"'
    links = "".join(
        f'<li><a href="{href}"{active_attr if href == active else ""}>{label}</a></li>'
        for href, label in NAV
    )
    return f'''<div class="invocation"><span>ఓం నమో వేంకటేశాయ</span><span>•</span><span>శ్రీ గురు దత్తాత్రేయాయ నమః</span><span>•</span><span>సర్వేజనా సుఖినో భవంతు</span></div>
<header class="site-header">
  <nav class="container nav" aria-label="Main">
    <a class="brand" href="index.html">
      <img src="images/logo.jpg" alt="కళ్యాణమస్తు లోగో" width="52" height="52">
      <span class="brand-text"><strong>కళ్యాణమస్తు</strong><small>Marriage Bureau · Reg. No. 483/2021</small></span>
    </a>
    <button class="menu-btn" aria-label="Open menu" aria-expanded="false" aria-controls="nav-links">☰</button>
    <ul class="nav-links" id="nav-links">{links}<li><a class="nav-cta" href="contact.html#register">Register</a></li></ul>
  </nav>
</header>
<div class="toran" aria-hidden="true"></div>'''


def footer():
    quick = "".join(f'<li><a href="{h}">{l}</a></li>' for h, l in NAV)
    return f'''<section class="cta-band">
  <div class="container">
    <h2>మీ పిల్లలకు సరైన సంబంధం కోసం<br>ఈరోజే సంప్రదించండి</h2>
    <div class="hero-actions" style="margin:0">
      <a class="btn btn-maroon" href="tel:+91{PHONE}">{ICON_CALL} Call {PHONE}</a>
      <a class="btn btn-wa" href="https://wa.me/{WA}" target="_blank" rel="noopener">{ICON_WA} WhatsApp</a>
    </div>
  </div>
</section>
<footer class="site-footer">
  <div class="container footer-grid">
    <div>
      <div class="footer-brand"><img src="images/logo.jpg" alt="" width="56" height="56"><strong>కళ్యాణమస్తు</strong></div>
      <p>మ్యారేజ్ మీడియేటర్స్ వెల్ఫేర్ అసోసియేషన్ – ఆంధ్రప్రదేశ్<br>Reg. No. 483/2021</p>
      <p style="margin-top:8px">సర్వేజనా సుఖినో భవంతు… సుఖమేవ జీవితం… మా ప్రాధాన్యత.</p>
      <div class="socials">
        <a href="{YOUTUBE}" target="_blank" rel="noopener" aria-label="YouTube">{ICON_YT}</a>
        <a href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="WhatsApp">{ICON_WA}</a>
        <a href="mailto:{EMAIL}" aria-label="Email">{ICON_MAIL}</a>
      </div>
    </div>
    <div>
      <h4>Quick Links</h4>
      <ul>{quick}<li><a href="contact.html#register">Register Profile</a></li></ul>
    </div>
    <div>
      <h4>Contact</h4>
      <ul>
        <li><a href="tel:+91{PHONE}">📞 {PHONE}</a></li>
        <li><a href="mailto:{EMAIL}" style="word-break:break-all">✉️ {EMAIL}</a></li>
        <li>📍 {ADDRESS_TE}</li>
      </ul>
    </div>
  </div>
  <div class="copyright">© <span id="year">2026</span> Kalyanamasthu Marriage Bureau, Jangareddygudem. All rights reserved.</div>
</footer>
<div class="float-btns">
  <a class="f-wa" href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{ICON_WA}</a>
  <a class="f-call" href="tel:+91{PHONE}" aria-label="Call {PHONE}">{ICON_CALL}</a>
</div>
<div class="lightbox" role="dialog" aria-modal="true" aria-label="Photo"><button aria-label="Close">✕</button><img alt=""></div>
<script src="js/main.js?v={VER}"></script>'''


def page(filename, title, description, body):
    html = f'''<!doctype html>
<html lang="te">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="images/anniversary-banner.jpg">
<meta name="theme-color" content="#7a1424">
<link rel="icon" href="images/logo.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Telugu:wght@400;600;700&family=Ramabhadra&family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css?v={VER}">
</head>
<body>
{header(filename)}
<main>
{body}
</main>
{footer()}
</body>
</html>
'''
    (ROOT / filename).write_text(html, encoding="utf-8")
    print("wrote", filename)


# ---------------------------------------------------------------- HOME
HOME = f'''<section class="hero">
  <div class="container hero-inner">
    <div>
      <span class="eyebrow">🙏 ఓం నమో వేంకటేశాయ 🙏</span>
      <h1>కళ్యాణమస్తు</h1>
      <h2>మ్యారేజ్ మీడియేటర్స్ వెల్ఫేర్ అసోసియేషన్ – ఆంధ్రప్రదేశ్</h2>
      <p>ప్రతి కుటుంబం నమ్మకం కోసం వెతికే చోట – అత్యంత విశ్వసనీయతతో, మంచి కుటుంబాల నుండి వధూవరులను ఎంపిక చేసి అందిస్తున్నాం. అన్ని కులముల వారికి సంబంధాలు చూడబడును.</p>
      <p class="reg">Reg. No. 483/2021 · Jangareddygudem, Eluru District</p>
      <div class="hero-actions">
        <a class="btn btn-gold" href="contact.html#register">Register Now</a>
        <a class="btn btn-wa" href="https://wa.me/{WA}" target="_blank" rel="noopener">{ICON_WA} WhatsApp Us</a>
        <a class="btn btn-outline" href="tel:+91{PHONE}">{ICON_CALL} {PHONE}</a>
      </div>
    </div>
    <div class="hero-photo">
      <div class="frame"><img src="images/vasu-portrait.jpg" alt="ముద్దం వాసు గారు, కళ్యాణమస్తు ఆంధ్రరాష్ట్ర అధ్యక్షులు" width="640" height="800"></div>
      <div class="tag">ముద్దం వాసు · అధ్యక్షులు</div>
    </div>
  </div>
</section>

<div class="container">
  <div class="stats">
    <div class="stat reveal"><b>500+</b><span>సభ్యులు (మీడియేటర్లు)</span></div>
    <div class="stat reveal"><b>2021</b><span>నుండి సేవలో</span></div>
    <div class="stat reveal"><b>100%</b><span>అన్ని కులాల వారికి</span></div>
    <div class="stat reveal"><b>FREE</b><span>నిరుపేదలకు ఉచిత వివాహాలు</span></div>
  </div>
</div>

<section id="about">
  <div class="container about-grid">
    <div class="reveal"><img src="images/vasu-felicitation-b.jpg" alt="కళ్యాణమస్తు అధ్యక్షులు ముద్దం వాసు గారికి సన్మానం" loading="lazy"></div>
    <div class="about-text reveal">
      <span class="section-head" style="margin:0;text-align:left"><span class="kicker">About Us</span></span>
      <h3>మా గురించి</h3>
      <p>నమస్కారం! <b>కళ్యాణమస్తు మ్యారేజ్ మీడియేటర్స్ వెల్ఫేర్ అసోసియేషన్, ఆంధ్రప్రదేశ్</b> ద్వారా మేము మరియు మా అసోసియేషన్ సభ్యులు సమాజంలో వివాహ వేడుకలను పారదర్శకంగా, నమ్మకంతో నిర్వహిస్తున్నాము.</p>
      <p>వివాహ సేవలతో పాటు, ఎన్నో గొప్ప సామాజిక సేవా కార్యక్రమాలను చేపడుతూ, మరెన్నో కుటుంబాలకు అండగా నిలవడమే మా లక్ష్యం. జంగారెడ్డిగూడెం కేంద్రంగా ఆంధ్రప్రదేశ్ అంతటా మా సేవలు అందిస్తున్నాము.</p>
      <div class="quote">“సర్వేజనా సుఖినో భవంతు… సుఖమేవ జీవితం… మా ప్రాధాన్యత.”</div>
    </div>
  </div>
</section>

<section class="alt" id="aims">
  <div class="container">
    <div class="section-head">
      <span class="kicker">Our Mission</span>
      <h2>మా సంస్థ లక్ష్యాలు</h2>
      <div class="divider">✦</div>
    </div>
    <div class="cards">
      <article class="card reveal"><div class="icon">🤝</div><span class="en">Trusted Platform</span><h3>నమ్మకమైన వేదిక</h3><p>ప్రతి కుటుంబం నమ్మకం కోసం వెతికే చోట, అత్యంత విశ్వసనీయతతో మంచి కుటుంబాల నుండి వధూవరులను ఎంపిక చేసి అందించడం.</p></article>
      <article class="card reveal"><div class="icon">💍</div><span class="en">Free Marriages</span><h3>ఉచిత వివాహాలు</h3><p>ఆర్థికంగా వెనుకబడిన, లేనివారికి ఉచితంగా వివాహాలు జరిపించడం ద్వారా ఎంతోమంది నిరుపేద కుటుంబాలకు అండగా నిలవడం.</p></article>
      <article class="card reveal"><div class="icon">👥</div><span class="en">Members Welfare</span><h3>సభ్యుల సంక్షేమం</h3><p>500 మందికి పైగా సభ్యులను (మీడియేటర్లను) ఒక తాటిపైకి తెచ్చి, వారి మధ్య ఐక్యతను పెంపొందించడం మరియు వారి సంక్షేమం కోసం పాటుపడటం.</p></article>
      <article class="card reveal"><div class="icon">🌼</div><span class="en">Social Service</span><h3>సేవా కార్యక్రమాలు</h3><p>వివాహ సేవలతో సరిపెట్టకుండా, సమాజ శ్రేయస్సే లక్ష్యంగా వివిధ సోషల్ వెల్ఫేర్ పనులను చురుగ్గా నిర్వహించడం.</p></article>
    </div>
  </div>
</section>

<section id="founder">
  <div class="container leader">
    <div class="leader-photos reveal">
      <img src="images/vasu-portrait.jpg" alt="ముద్దం వాసు గారు" loading="lazy">
      <img src="images/vasu-felicitation-a.jpg" alt="ముద్దం వాసు గారికి సన్మానం" loading="lazy">
    </div>
    <div class="reveal">
      <span class="section-head" style="margin:0;text-align:left"><span class="kicker">Founder &amp; President</span></span>
      <h3>ముద్దం శ్రీ రామ వేంకటాద్రి నాయుడు (వాసు)</h3>
      <span class="role">కళ్యాణమస్తు ఆంధ్రరాష్ట్ర అధ్యక్షులు · ప్రొప్రయిటర్</span>
      <p>శ్రీ వేంకటేశ్వర స్వామి మరియు శ్రీ దత్తాత్రేయ స్వామి వారి ఆశీస్సులతో, ముద్దం వాసు గారి నాయకత్వంలో కళ్యాణమస్తు అసోసియేషన్ ఎంతో మంది కుటుంబాలకు నమ్మకమైన వేదికగా నిలుస్తోంది.</p>
      <ul>
        <li>2021లో రిజిస్టర్డ్ అసోసియేషన్ స్థాపన (Reg. No. 483/2021)</li>
        <li>ఆంధ్రప్రదేశ్ వ్యాప్తంగా 500+ మ్యారేజ్ మీడియేటర్లతో ఐక్య వేదిక</li>
        <li>3వ వార్షికోత్సవ వేడుక ఘనంగా నిర్వహణ</li>
        <li>నిరుపేద కుటుంబాలకు ఉచిత వివాహాలు</li>
      </ul>
      <div class="hero-actions"><a class="btn btn-maroon" href="contact.html">Contact Vasu Garu</a><a class="btn btn-outline-dark" href="{YOUTUBE}" target="_blank" rel="noopener">YouTube Channel</a></div>
    </div>
  </div>
</section>

<section class="divine" id="blessings">
  <div class="container">
    <div class="section-head">
      <span class="kicker">Divine Blessings</span>
      <h2>దైవ ఆశీస్సులతో…</h2>
      <p>శ్రీ వేంకటేశ్వర స్వామి వారి కళ్యాణ వైభోగం స్ఫూర్తిగా, శ్రీ దత్తాత్రేయ స్వామి కృపతో ప్రతి జంట జీవితం సుఖసంతోషాలతో నిండాలని కోరుకుంటున్నాము.</p>
    </div>
    <div class="divine-grid">
      <div class="divine-card reveal"><div class="venkateswara-art">{VENKATESWARA_SVG}</div><div class="cap"><b>శ్రీ వేంకటేశ్వర స్వామి</b><small>OM NAMO VENKATESAYA</small></div></div>
      <div class="divine-card reveal"><img src="images/dattatreya-1.jpg" alt="శ్రీ దత్తాత్రేయ స్వామి వారి సన్నిధిలో ముద్దం వాసు గారు" loading="lazy"><div class="cap"><b>శ్రీ దత్తాత్రేయ స్వామి</b><small>SRI GURU DATTA</small></div></div>
      <div class="divine-card reveal"><img src="images/dattatreya-2.jpg" alt="శ్రీ దత్తాత్రేయ స్వామి వారికి పూజ" loading="lazy"><div class="cap"><b>దత్త కృప</b><small>DIGAMBARA DIGAMBARA</small></div></div>
    </div>
  </div>
</section>

<section class="alt">
  <div class="container">
    <div class="section-head">
      <span class="kicker">What We Do</span>
      <h2>మా సేవలు</h2>
      <div class="divider">✦</div>
    </div>
    <div class="cards">
      <article class="card reveal"><div class="icon">💑</div><span class="en">Matchmaking</span><h3>అన్ని కులముల వారికి సంబంధాలు</h3><p>మంచి కుటుంబాల నుండి నమ్మకమైన వధూవరుల సంబంధాలు.</p></article>
      <article class="card reveal"><div class="icon">🎊</div><span class="en">Wedding Events</span><h3>శుభకార్యాలకు ఈవెంట్స్</h3><p>వివాహాది శుభకార్యములకు పూర్తి ఈవెంట్ ఏర్పాట్లు.</p></article>
      <article class="card reveal"><div class="icon">📷</div><span class="en">Photography</span><h3>ఫోటోగ్రఫీ సేవలు</h3><p>మీ శుభకార్యాల మధుర క్షణాలను అందంగా బంధిస్తాం.</p></article>
    </div>
    <div style="text-align:center;margin-top:30px"><a class="btn btn-maroon" href="services.html">View All Services →</a></div>
  </div>
</section>'''

# ---------------------------------------------------------------- SERVICES
SERVICES = '''<section class="page-banner"><div class="container"><h1>Our Services</h1><p>మా సేవలు – ఒకే చోట అన్ని శుభకార్య సేవలు</p></div></section>

<section>
  <div class="container">
    <div class="section-head">
      <span class="kicker">Marriage Bureau</span>
      <h2>వివాహ సంబంధ సేవలు</h2>
      <div class="divider">✦</div>
    </div>
    <div class="cards">
      <article class="card reveal"><div class="icon">💑</div><span class="en">All Communities</span><h3>అన్ని కులముల వారికి సంబంధాలు చూడబడును</h3><p>500+ మీడియేటర్ల నెట్‌వర్క్ ద్వారా మంచి కుటుంబాల నుండి సరైన సంబంధాలు.</p></article>
      <article class="card reveal"><div class="icon">🔍</div><span class="en">Verified Families</span><h3>నమ్మకమైన కుటుంబ వివరాలు</h3><p>ప్రతి సంబంధాన్ని పారదర్శకంగా, విశ్వసనీయతతో పరిశీలించి అందిస్తాం.</p></article>
      <article class="card reveal"><div class="icon">🎁</div><span class="en">Free Marriages</span><h3>నిరుపేదలకు ఉచిత వివాహాలు</h3><p>ఆర్థికంగా వెనుకబడిన కుటుంబాలకు ఉచితంగా వివాహాలు జరిపిస్తాం.</p></article>
      <article class="card reveal"><div class="icon">🎊</div><span class="en">Event Management</span><h3>వివాహాది శుభకార్యములకు ఈవెంట్లు చేయబడును</h3><p>పెళ్లి, నిశ్చితార్థం, ఇతర శుభకార్యాలకు పూర్తి ఏర్పాట్లు.</p></article>
    </div>
  </div>
</section>

<section class="alt">
  <div class="container">
    <div class="section-head">
      <span class="kicker">How It Works</span>
      <h2>సంబంధం ఎలా కుదురుతుంది?</h2>
      <div class="divider">✦</div>
    </div>
    <div class="cards">
      <article class="card reveal"><div class="icon">1</div><span class="en">Register</span><h3>వివరాలు నమోదు</h3><p>ఫోన్, WhatsApp లేదా ఆఫీస్‌కు వచ్చి వధువు/వరుడి వివరాలు ఇవ్వండి.</p></article>
      <article class="card reveal"><div class="icon">2</div><span class="en">Matching</span><h3>సరైన సంబంధాల ఎంపిక</h3><p>మీ అభిరుచులకు తగిన సంబంధాలను మేము ఎంపిక చేసి చూపిస్తాం.</p></article>
      <article class="card reveal"><div class="icon">3</div><span class="en">Family Meeting</span><h3>పెళ్లి చూపులు</h3><p>ఇరు కుటుంబాల మధ్య సమావేశం ఏర్పాటు చేస్తాం.</p></article>
      <article class="card reveal"><div class="icon">4</div><span class="en">Kalyanam</span><h3>కళ్యాణమస్తు!</h3><p>ముహూర్తం నుండి వేడుక వరకు మా తోడ్పాటు మీకు ఉంటుంది.</p></article>
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head">
      <span class="kicker">Other Services</span>
      <h2>ఇతర సేవలు</h2>
      <div class="divider">✦</div>
    </div>
    <div class="cards">
      <article class="card reveal"><div class="icon">🏡</div><span class="en">Real Estate</span><h3>స్థలాలు అమ్మబడును, కొనబడును</h3><p>నమ్మకమైన స్థలాల కొనుగోలు మరియు అమ్మకాలు.</p></article>
      <article class="card reveal"><div class="icon">🔋</div><span class="en">Batteries &amp; Inverters</span><h3>బ్యాటరీలు మరియు ఇన్వర్టర్లు</h3><p>అమ్మకాలు &amp; సర్వీసులు.</p></article>
      <article class="card reveal"><div class="icon">📷</div><span class="en">Photography</span><h3>ఫోటోగ్రఫీ సేవలు</h3><p>పెళ్లి, ఫంక్షన్లకు ఫోటో &amp; వీడియో సేవలు.</p></article>
      <article class="card reveal"><div class="icon">🛡️</div><span class="en">Life Insurance</span><h3>TATA AIA లైఫ్ ఇన్సూరెన్స్</h3><p>మీ కుటుంబ భవిష్యత్తుకు భరోసా – లైఫ్ ఇన్సూరెన్స్ సేవలు.</p></article>
    </div>
  </div>
</section>'''

# ---------------------------------------------------------------- GALLERY
GALLERY = f'''<section class="page-banner"><div class="container"><h1>Gallery</h1><p>మా కార్యక్రమాలు – మధుర జ్ఞాపకాలు</p></div></section>

<section>
  <div class="container">
    <div class="section-head">
      <span class="kicker">Event Video</span>
      <h2>3వ వార్షికోత్సవ వేడుక</h2>
      <p>అతిరథమహారథులకు మరియు మ్యారేజ్ మీడియేటర్స్‌కు స్వాగతం – సుస్వాగతం</p>
    </div>
    <div class="video-wrap reveal">
      <video controls preload="none" poster="images/event-poster.jpg" playsinline>
        <source src="videos/anniversary-event.mp4" type="video/mp4">
      </video>
    </div>
    <div class="yt-card reveal">
      <div class="yt-logo">{ICON_YT}</div>
      <div><h3>Watch more on YouTube</h3><p>మా అన్ని వీడియోల కోసం మా YouTube ఛానెల్‌ను సబ్‌స్క్రైబ్ చేయండి.</p></div>
      <a class="btn btn-maroon" href="{YOUTUBE}" target="_blank" rel="noopener">Subscribe</a>
    </div>
  </div>
</section>

<section class="alt">
  <div class="container">
    <div class="section-head">
      <span class="kicker">Photos</span>
      <h2>ఫోటో గ్యాలరీ</h2>
      <div class="divider">✦</div>
    </div>
    <div class="gallery">
      <figure class="reveal"><img src="images/anniversary-banner.jpg" alt="కళ్యాణమస్తు 3వ వార్షికోత్సవ వేడుక" loading="lazy"><figcaption>3వ వార్షికోత్సవ వేడుక</figcaption></figure>
      <figure class="reveal"><img src="images/vasu-felicitation-b.jpg" alt="ముద్దం వాసు గారికి సన్మానం" loading="lazy"><figcaption>సన్మాన కార్యక్రమం</figcaption></figure>
      <figure class="reveal"><img src="images/office.jpg" alt="జంగారెడ్డిగూడెం కళ్యాణమస్తు ఆఫీస్" loading="lazy"><figcaption>మా ఆఫీస్ – జె.పి. సెంటర్, జంగారెడ్డిగూడెం</figcaption></figure>
      <figure class="reveal"><img src="images/dattatreya-1.jpg" alt="శ్రీ దత్తాత్రేయ స్వామి" loading="lazy"><figcaption>శ్రీ దత్తాత్రేయ స్వామి వారి ఆశీస్సులు</figcaption></figure>
      <figure class="reveal"><img src="images/vasu-felicitation-a.jpg" alt="ముద్దం వాసు గారికి శాలువా సన్మానం" loading="lazy"><figcaption>శాలువాతో సత్కారం</figcaption></figure>
      <figure class="reveal"><img src="images/dattatreya-2.jpg" alt="దత్తాత్రేయ స్వామి పూజ" loading="lazy"><figcaption>దత్త పూజ</figcaption></figure>
    </div>
  </div>
</section>'''

# ---------------------------------------------------------------- CASTES
# Andhra Pradesh & Telangana castes and sub-castes for the registration form.
# Each group: (English name, Telugu name, [(sub-caste English, sub-caste Telugu), ...])
CASTES = [
    ("Brahmin", "బ్రాహ్మణ", [
        ("Vaidiki", "వైదికి"), ("Niyogi", "నియోగి"), ("Aruvela Niyogi", "ఆరువేల నియోగి"),
        ("Velanadu", "వెలనాడు"), ("Mulakanadu", "ములకనాడు"), ("Telaganya", "తెలగాణ్య"),
        ("Kasalanadu", "కాసలనాడు"), ("Pakanadu", "పాకనాడు"), ("Dravida", "ద్రావిడ"),
        ("Karnakamma", "కర్ణకమ్మ"), ("Nandavarika", "నందవరీక"), ("Golconda Vyapari", "గోల్కొండ వ్యాపారి"),
        ("Madhwa", "మాధ్వ"), ("Smartha", "స్మార్త"), ("Srivaishnava", "శ్రీవైష్ణవ"),
    ]),
    ("Kshatriya / Raju", "క్షత్రియ / రాజు", [
        ("Raju (Kshatriya)", "రాజు (క్షత్రియ)"), ("Suryavamsi", "సూర్యవంశి"), ("Chandravamsi", "చంద్రవంశి"),
    ]),
    ("Kamma", "కమ్మ", [
        ("Kamma", "కమ్మ"), ("Kamma Chowdary", "కమ్మ చౌదరి"),
    ]),
    ("Reddy", "రెడ్డి", [
        ("Reddy", "రెడ్డి"), ("Pakanati Reddy", "పాకనాటి రెడ్డి"), ("Motati Reddy", "మోటాటి రెడ్డి"),
        ("Panta Reddy", "పంట రెడ్డి"), ("Desuri Reddy", "దేసూరి రెడ్డి"),
    ]),
    ("Velama", "వెలమ", [
        ("Padmanayaka Velama", "పద్మనాయక వెలమ"), ("Velama Dora", "వెలమ దొర"),
        ("Koppula Velama", "కొప్పుల వెలమ"), ("Polinati Velama", "పొలినాటి వెలమ"),
    ]),
    ("Kapu / Balija", "కాపు / బలిజ", [
        ("Kapu", "కాపు"), ("Telaga", "తెలగ"), ("Balija", "బలిజ"), ("Ontari", "ఒంటరి"),
        ("Munnuru Kapu", "మున్నూరు కాపు"), ("Turpu Kapu", "తూర్పు కాపు"), ("Gajula Balija", "గాజుల బలిజ"),
        ("Naidu", "నాయుడు"),
    ]),
    ("Vysya", "వైశ్య", [
        ("Arya Vysya", "ఆర్య వైశ్య"), ("Komati", "కోమటి"), ("Kalinga Vysya", "కళింగ వైశ్య"),
        ("Beri Vysya", "బేరి వైశ్య"), ("Trivarnika Vysya", "త్రివర్ణిక వైశ్య"),
    ]),
    ("Viswabrahmin", "విశ్వబ్రాహ్మణ", [
        ("Kamsali (Goldsmith)", "కంసాలి"), ("Kammari (Blacksmith)", "కమ్మరి"), ("Vadrangi (Carpenter)", "వడ్రంగి"),
        ("Kanchari (Brass)", "కంచరి"), ("Silpi (Sculptor)", "శిల్పి"),
    ]),
    ("Yadava / Golla", "యాదవ / గొల్ల", [
        ("Yadav", "యాదవ్"), ("Golla", "గొల్ల"), ("Kuruma", "కురుమ"), ("Kuruba", "కురుబ"),
    ]),
    ("Goud", "గౌడ", [
        ("Goud", "గౌడ్"), ("Setti Balija", "శెట్టి బలిజ"), ("Gamalla", "గమళ్ల"), ("Idiga", "ఈడిగ"),
        ("Srisayana", "శ్రీశయన"), ("Yata", "యాత"),
    ]),
    ("Padmasali / Weavers", "పద్మశాలి / చేనేత", [
        ("Padmasali", "పద్మశాలి"), ("Devanga", "దేవాంగ"), ("Thogata", "తొగట"), ("Pattusali", "పట్టుశాలి"),
        ("Kurni", "కుర్ని"), ("Swakulasali", "స్వకులసాలి"),
    ]),
    ("Mudiraj", "ముదిరాజ్", [
        ("Mudiraj", "ముదిరాజ్"), ("Mutrasi", "ముత్రాసి"), ("Tenugollu", "తెనుగోళ్లు"),
    ]),
    ("Fishermen communities", "మత్స్యకార", [
        ("Agnikula Kshatriya", "అగ్నికుల క్షత్రియ"), ("Vadabalija", "వాడబలిజ"), ("Gangaputra", "గంగపుత్ర"),
        ("Besta", "బెస్త"), ("Pallekaru", "పల్లెకారు"),
    ]),
    ("Other BC communities", "ఇతర బీసీ కులాలు", [
        ("Gavara", "గవర"), ("Kalinga", "కళింగ"), ("Segidi", "సెగిడి"), ("Perika", "పెరిక"),
        ("Gandla / Telikula", "గాండ్ల / తెలికుల"), ("Uppara / Sagara", "ఉప్పర / సగర"), ("Vaddera", "వడ్డెర"),
        ("Rajaka (Chakali)", "రజక (చాకలి)"), ("Nayee Brahmin", "నాయీ బ్రాహ్మణ"),
        ("Kummari / Shalivahana", "కుమ్మరి / శాలివాహన"), ("Medari", "మేదరి"), ("Boya / Valmiki", "బోయ / వాల్మీకి"),
        ("Bhatraju", "భట్రాజు"), ("Satani", "సాతాని"), ("Nagavasam", "నగవాసం"), ("Arekatika", "ఆరెకటిక"),
        ("Kunchitiga", "కుంచిటిగ"), ("Dasari", "దాసరి"),
    ]),
    ("Lingayat / Veerashaiva", "లింగాయత్ / వీరశైవ", [
        ("Lingayat", "లింగాయత్"), ("Veerashaiva", "వీరశైవ"), ("Jangam", "జంగం"),
    ]),
    ("Scheduled Castes", "షెడ్యూల్డ్ కులాలు", [
        ("Mala", "మాల"), ("Madiga", "మాదిగ"), ("Adi Andhra", "ఆది ఆంధ్ర"), ("Adi Dravida", "ఆది ద్రావిడ"),
        ("Relli", "రెల్లి"),
    ]),
    ("Scheduled Tribes", "షెడ్యూల్డ్ తెగలు", [
        ("Lambada / Banjara / Sugali", "లంబాడ / బంజారా / సుగాలి"), ("Koya", "కోయ"), ("Yerukula", "ఎరుకల"),
        ("Yanadi", "యానాది"), ("Gond", "గోండ్"), ("Chenchu", "చెంచు"), ("Konda Dora", "కొండ దొర"),
        ("Savara", "సవర"),
    ]),
    ("Christian", "క్రైస్తవ", [
        ("Christian – Roman Catholic", "రోమన్ కాథలిక్"), ("Christian – Protestant / CSI", "ప్రొటెస్టంట్ / CSI"),
        ("Christian – Pentecost", "పెంతెకోస్తు"), ("Christian – Other", "ఇతర క్రైస్తవ"),
    ]),
    ("Muslim", "ముస్లిం", [
        ("Muslim – Sunni", "సున్నీ"), ("Muslim – Shia", "షియా"), ("Dudekula", "దూదేకుల"),
    ]),
]


def caste_options():
    out = ['<option value="">– Select / ఎంచుకోండి –</option>',
           '<option value="కులం పట్టింపు లేదు (Caste No Bar)">Caste No Bar – కులం పట్టింపు లేదు</option>']
    for en, te, subs in CASTES:
        out.append(f'<optgroup label="{en} – {te}">')
        for s_en, s_te in subs:
            out.append(f'<option value="{te} – {s_te} ({s_en})">{s_en} – {s_te}</option>')
        out.append('</optgroup>')
    out.append('<option value="__other">Other / ఇతర కులం (type below)</option>')
    return "\n".join(out)


# ---------------------------------------------------------------- CONTACT
CONTACT = f'''<section class="page-banner"><div class="container"><h1>Contact Us</h1><p>మమ్మల్ని సంప్రదించండి – మీ సేవలో ఎల్లప్పుడూ</p></div></section>

<section>
  <div class="container contact-grid">
    <div class="info-list">
      <div class="info-item reveal"><div class="ic">👤</div><div><h4>Proprietor</h4><p>ముద్దం శ్రీ రామ వేంకటాద్రి నాయుడు (వాసు)<br>కళ్యాణమస్తు ఆంధ్రరాష్ట్ర అధ్యక్షులు</p></div></div>
      <div class="info-item reveal"><div class="ic">📞</div><div><h4>Phone / WhatsApp</h4><p><a href="tel:+91{PHONE}">+91 {PHONE}</a></p></div></div>
      <div class="info-item reveal"><div class="ic">✉️</div><div><h4>Email</h4><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div></div>
      <div class="info-item reveal"><div class="ic">📍</div><div><h4>Office Address</h4><p>{ADDRESS_TE}</p></div></div>
      <div class="info-item reveal"><div class="ic">▶️</div><div><h4>YouTube</h4><p><a href="{YOUTUBE}" target="_blank" rel="noopener">@mevasu-3429</a></p></div></div>
    </div>

    <form class="form-card reveal" id="register">
      <h3>Register Your Profile</h3>
      <p class="sub">వివరాలు నింపి “Send on WhatsApp” నొక్కండి – మీ వివరాలు నేరుగా మా WhatsApp కు వస్తాయి.</p>
      <div class="form-row">
        <div class="field"><label for="f-name">Name / పేరు *</label><input id="f-name" name="name" required autocomplete="name"></div>
        <div class="field"><label for="f-phone">Phone / ఫోన్ *</label><input id="f-phone" name="phone" type="tel" required inputmode="tel" pattern="[0-9+ ]{{10,14}}" autocomplete="tel"></div>
      </div>
      <div class="form-row">
        <div class="field"><label for="f-for">Looking for / ఎవరి కోసం</label>
          <select id="f-for" name="for"><option>వధువు కోసం (Bride)</option><option>వరుడు కోసం (Groom)</option><option>Event / ఇతర సేవలు</option></select></div>
        <div class="field"><label for="f-age">Age / వయస్సు</label><input id="f-age" name="age" type="number" min="18" max="80" inputmode="numeric"></div>
      </div>
      <div class="field"><label for="f-caste">Caste / కులం</label>
        <select id="f-caste" name="caste">
{caste_options()}
        </select></div>
      <div class="field" id="caste-other-field" hidden><label for="f-caste-other">Your caste / మీ కులం</label><input id="f-caste-other" name="casteOther" placeholder="కులం / ఉపకులం టైప్ చేయండి"></div>
      <div class="field"><label for="f-place">Place / ఊరు</label><input id="f-place" name="place"></div>
      <div class="field"><label for="f-msg">Message / వివరాలు</label><textarea id="f-msg" name="message" rows="3" placeholder="చదువు, ఉద్యోగం, ఇతర వివరాలు…"></textarea></div>
      <button class="btn btn-wa" type="submit">{ICON_WA} Send on WhatsApp</button>
    </form>
  </div>
  <div class="container">
    <div class="map reveal">
      <iframe title="Kalyanamasthu office location, Jangareddygudem" src="https://maps.google.com/maps?q={MAP_Q}&amp;z=15&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
    </div>
  </div>
</section>'''

DESC = "కళ్యాణమస్తు మ్యారేజ్ బ్యూరో – మ్యారేజ్ మీడియేటర్స్ వెల్ఫేర్ అసోసియేషన్ ఆంధ్రప్రదేశ్ (Reg. 483/2021), జంగారెడ్డిగూడెం. అన్ని కులముల వారికి సంబంధాలు. Call 9393933429."

page("index.html", "Kalyanamasthu Marriage Bureau | కళ్యాణమస్తు – Jangareddygudem", DESC, HOME)
page("services.html", "Services | Kalyanamasthu Marriage Bureau", DESC, SERVICES)
page("gallery.html", "Gallery | Kalyanamasthu Marriage Bureau", DESC, GALLERY)
page("contact.html", "Contact & Register | Kalyanamasthu Marriage Bureau", DESC, CONTACT)
