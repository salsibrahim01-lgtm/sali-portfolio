"""Builds Sali Ibraheem's portfolio as static HTML. All copy lives here.
Edit PROJECTS or BRANDS, then run: python3 build.py
A result is only shown when it is filled in. Leave result=None to hide it until real numbers arrive."""
import os

SITE = os.path.dirname(os.path.abspath(__file__))
LINKEDIN = "https://www.linkedin.com/in/sali-ibraheem-362b3218b/"
EMAIL = "salsibrahim01@gmail.com"
INSTAGRAM = "https://www.instagram.com/secondhouseagency/"
FONTS = "https://fonts.googleapis.com/css2?family=Ultra&family=Chivo:wght@400;500;700&display=swap"

PROJECTS = [
 dict(slug="rose-co", kind="Creator partnerships", title="Rose &amp; Co Media", when="PR and Marketing Assistant, January to June 2026",
      fact="80+ personalised pitches a week for 10 creators.",
      plate=("5", "signed brand deals a week", "spot"),
      problem="Ten creator clients needed brand deals, week after week.",
      facts=[("10 creators", "The roster I managed."), ("80+ a week", "Personalised pitches, never one template."), ("Meta and Google", "Ad campaigns run beside the outreach."), ("5 a week", "Signed brand collaborations.")],
      beats=[("The problem", "Ten creator clients needed brand collaborations, and the search for them could not stall."),
             ("What I noticed", "Brands reply when a pitch is written for that creator, so the work has to stay personal and weekly."),
             ("What I did", "I managed 10 creator clients, sent 80+ personalised pitches a week, and ran Meta and Google Ads campaigns beside the outreach."),
             ("The result", "That work closed 5 signed brand collaborations a week."),
             ("What I would do next", "Track which pitch and which ad sat behind each signed deal, so each week starts from what already worked.")]),
 dict(slug="retention-model", kind="MSc dissertation", title="Who buys again", when="MSc Marketing dissertation, Birkbeck",
      fact="A Python model on 31M+ H&amp;M purchases.",
      plate=("31M+", "H&amp;M purchases modelled", "ink"),
      problem="A better recommendation only matters if people come back and buy again.",
      facts=[("31M+", "H&amp;M transactions."), ("Repeat buying", "Predicted for each customer."), ("Lifetime value", "Predicted for each customer."), ("The test", "Do better picks lead to more repeat buying?")],
      beats=[("The problem", "Retailers spend on better product recommendations, but a recommendation only pays off if the customer comes back."),
             ("What I noticed", "So the test should be repeat buying and lifetime value, not only whether a pick was accurate."),
             ("What I did", "I built a Python pipeline on 31M+ H&amp;M transactions that predicts repeat purchases and customer lifetime value, then tests whether more accurate recommendations lead to more repeat buying."),
             ("The result", None),
             ("What I would do next", "Turn the model into a simple view a marketing team could use to choose which customers to win back first.")]),
 dict(slug="starbeam", kind="Launch emails", title="Starbeam", when="July 2025 to January 2026",
      fact="HubSpot segments and nurture emails for a launch.",
      plate=("1 to 1", "emails for every kind of early fan", "paper"),
      problem="People who signed up early needed a next step after they joined.",
      facts=[("HubSpot", "Early adopters grouped by need."), ("Nurture emails", "An automated journey for each group."), ("Multi channel", "Built for a launch across channels."), ("Seven months", "July 2025 to January 2026.")],
      beats=[("The problem", "Early adopters were joining an AI wellness startup ahead of launch, and a sign up alone is not an active user."),
             ("What I noticed", "People join for different reasons, so one email for everyone would not move them all."),
             ("What I did", "I split early adopters into segments in HubSpot and built automated nurture emails for a multi channel launch."),
             ("The result", None),
             ("What I would do next", "Give each journey one clear goal, so every email is judged by whether people went on to use the product.")]),
 dict(slug="second-house", kind="My agency", title="The Second House", when="Founder, 2026 to now",
      fact="Turning one time clients into repeat revenue.",
      plate=("II", "a second visit, by design", "ink"),
      problem="Wellness businesses pay to win a first visit, and many first time clients never return.",
      facts=[("Three tiers", "The Foundation, The Return, The Full House."), ("Retention kit", "For Pilates studios, in progress."), ("Who it serves", "Med spas, salons and studios."), ("Founder", "Built and run by me.")],
      beats=[("The problem", "Wellness businesses pay to win a first visit, and many first time clients never return."),
             ("What I noticed", "Coming back should be built into the offer, so the next step is already waiting."),
             ("What I did", "I started an agency that helps med spa owners turn one time clients into repeat revenue, with a three tier menu from a single service to an ongoing plan. I am also building a self serve kit that helps Pilates studios turn intro offer clients into members."),
             ("The result", None),
             ("What I would do next", "Launch the Pilates kit with a first group of studios and count how many intro clients become members.")]),
 dict(slug="fine-weather", kind="My hair brand", title="Fine Weather", when="Founder, in progress",
      fact="Forecast, a blowout mist for fine hair, and its tennis campaign.",
      plate=("img/fw/flip.jpg", "", "photo"),
      problem="Fine hair loses a fresh blowout too fast.",
      facts=[("Forecast", "An all weather blowout mist."), ("From scratch", "Name, mark and products."), ("TikTok and Instagram", "A build a hair brand with me series."), ("Tennis campaign", "The first creative shoot.")],
      beats=[("The problem", "Fine hair loses a fresh blowout fast, and the women who love a blowout feel it most."),
             ("What I noticed", "Build the audience before the product, so the launch has people waiting for it."),
             ("What I did", "I built a hair care brand from scratch: the name, the FW mark, and Forecast, an all weather blowout mist. I am growing an audience on TikTok and Instagram with a build a hair brand with me series, and the tennis campaign is the first shoot."),
             ("The result", None),
             ("What I would do next", "Open the waitlist and test which videos bring in the most sign ups.")],
      pics=[("flip", "Game day hair"), ("basket", "Forecast in the ball basket"), ("mist", "One spray before play"), ("bow", "Ponytail, red bow"), ("net", "Court side"), ("court", "Campaign still")]),
]
BY = {p["slug"]: p for p in PROJECTS}

# kind: brand, venture, shop. style: spot, ink, paper or blank
BRANDS = [
 dict(name="Fine Weather", kind="brand", label="Hair care", line="Forecast: good hair. A blowout mist for fine hair.", link=("work/fine-weather.html", "See the campaign"), style="ink", mark="img/fw/mark-paper.jpg"),
 dict(name="The Second House", kind="brand", label="Agency", line="Retention for med spas, salons and studios.", link=(INSTAGRAM, "@secondhouseagency"), style="paper"),
 dict(name="Little Hours", kind="brand", label="Dissolvable strips", line="Eight tins, First Light to Last Light. A little something for every hour.", link=None, style="spot"),
 dict(name="Aura + Essence", kind="brand", label="Skin", line="The Face Lamp, an LED mask for at home glow.", link=("https://auraessence.co.uk", "Visit the site"), style=""),
 dict(name="EquityPass", kind="venture", label="Fintech, co-founder", line="Money tools for student societies. Reached the ICE 2026 national final.", link=None, style="spot"),
 dict(name="Afterglow", kind="venture", label="Wellness app", line="Plans and books a whole self care day for you.", link=("https://afterglow-lake-omega.vercel.app", "Try the app"), style=""),
 dict(name="Oriel", kind="venture", label="Beauty and longevity", line="30 day marine collagen sachets. First Light, with yuzu.", link=None, style="paper"),
 dict(name="Lights Out Club", kind="venture", label="Sleep", line="A magnesium sleep club, navy with one bright pop.", link=None, style="ink"),
 dict(name="Colouring book", kind="shop", label="Amazon KDP", line="Designed, written and self published.", link=None, style=""),
 dict(name="Etsy kits", kind="shop", label="Digital products", line="Printable kits made to sell while I sleep.", link=None, style="paper"),
 dict(name="Ornaments", kind="shop", label="Printify", line="Print on demand designs, no stock to hold.", link=None, style="spot"),
 dict(name="By Salie", kind="shop", label="Substack", line="Where I write about building brands.", link=("https://bysalie.substack.com", "Read it"), style="ink"),
]

LOADER_HEAD = """<script>(() => { const d = document.documentElement; d.classList.add('js'); const q = new URLSearchParams(location.search).get('loader'); let seen = null; try { seen = sessionStorage.getItem('sali-loaded'); } catch (e) {} if (q === 'off' || (seen && !q)) return; d.classList.add('is-loading'); d.dataset.loader = ['wave', 'doors', 'sun'].includes(q) ? q : 'wave'; })();</script>"""

LOADER = """<div class="loader">
<span class="visually-hidden" role="status">Loading the site</span>
<div class="loader__take loader--wave"><div class="lw__pic"><span class="lw__dots"></span><img src="img/sali-wave.jpg" alt="" width="800" height="800"></div><p class="loader__count"><span data-count>0</span>%</p><p class="lw__line" data-lines="Warming up the sun|Fixing my hair|Ok, waving you in">Warming up the sun</p></div>
<div class="loader__take loader--doors"><span class="door door--l"></span><span class="door door--r"></span><div class="doors__text"><p class="doors__big">Hop in.</p><p class="doors__small"><span data-lines="Seatbelt on?|Windows down.|Let us go.">Seatbelt on?</span> <span class="loader__count"><span data-count>0</span>%</span></p></div></div>
<div class="loader__take loader--sun"><span class="sun"></span><p class="sun__big">Loading main character energy</p><p class="loader__count"><span data-count>0</span>%</p></div>
<button class="loader__skip" type="button">Skip</button>
</div>"""

def head(title, desc, depth, noindex=False):
    up = "../" * depth
    loader_head = LOADER_HEAD if depth == 0 else "<script>document.documentElement.classList.add('js')</script>"
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://sali-ibraheem.vercel.app/img/fw/flip.jpg">
<link rel="stylesheet" href="{up}style.css">
{loader_head}
</head>
<body id="top">"""

def nav(depth):
    up = "../" * depth
    home = "" if depth == 0 else up + "index.html"
    return f"""<header class="nav"><div class="container nav__in">
<a class="wordmark" href="{up}index.html">Sali Ibraheem</a>
<button class="nav__toggle" aria-expanded="false" aria-controls="nav" onclick="var n=document.getElementById('nav');n.classList.toggle('open');this.setAttribute('aria-expanded',n.classList.contains('open'))">Menu</button>
<nav id="nav" class="nav__links" aria-label="Main">
<a href="{home or "index.html"}#work">Work</a><a href="{home}#brands">Brands</a><a href="{home or "index.html"}#about">About</a>
<a class="btn" href="#contact">Email me</a>
</nav></div></header>"""

def footer(depth):
    up = "../" * depth
    return f"""<footer class="foot" id="contact"><div class="container">
<h2>Hiring a growth marketer? Write to me.</h2>
<a class="foot__mail" href="mailto:{EMAIL}">{EMAIL}</a>
<div class="foot__rows">
<div><p>LinkedIn</p><a href="{LINKEDIN}">Sali Ibraheem</a></div>
<div><p>Instagram</p><a href="{INSTAGRAM}">@secondhouseagency</a></div>
<div><p>CV</p><a href="{up}cv.pdf">Get the PDF</a></div>
<div><p>Based in</p><span>London, open to San Francisco and LA</span></div>
</div>
<div class="foot__base"><span>&copy; 2026 Sali Ibraheem</span><a href="#top">Back to top</a></div>
</div></footer>"""

SCRIPT = r"""<script>
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  // preloader: counts up, swaps its excuses, then leaves; once a session
  const root = document.documentElement;
  if (root.classList.contains('is-loading')) {
    const take = document.querySelector('.loader--' + root.dataset.loader);
    const counts = take.querySelectorAll('[data-count]');
    const liner = take.querySelector('[data-lines]');
    const lines = liner ? liner.dataset.lines.split('|') : [];
    const MIN = reduce ? 500 : 1900, start = performance.now();
    let loaded = document.readyState === 'complete', gone = false;
    window.addEventListener('load', () => { loaded = true; });
    const leave = () => {
      if (gone) return; gone = true;
      counts.forEach((c) => { c.textContent = '100'; });
      root.classList.add('is-leaving');
      try { sessionStorage.setItem('sali-loaded', '1'); } catch (e) {}
      setTimeout(() => root.classList.remove('is-loading', 'is-leaving'), reduce ? 220 : 800);
    };
    const tick = (now) => {
      if (gone) return;
      const t = Math.min(1, (now - start) / MIN);
      const shown = Math.round(100 * (1 - Math.pow(1 - t, 3)) * (loaded ? 1 : 0.92));
      counts.forEach((c) => { c.textContent = String(shown); });
      if (liner && lines.length) liner.textContent = lines[Math.min(lines.length - 1, Math.floor(t * lines.length))];
      if (t >= 1 && loaded) return leave();
      if (now - start > 5000) return leave();
      requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
    document.querySelector('.loader__skip').addEventListener('click', leave);
  }
  // hero deck: the top photo goes to the back
  const deck = document.querySelector('.deck');
  if (deck) {
    const cards = [...deck.querySelectorAll('figure')];
    const status = document.querySelector('[data-deck-status]');
    let busy = false, shown = 1;
    deck.addEventListener('click', () => {
      if (busy) return; busy = true;
      const top = cards.find((c) => c.dataset.pos === '0');
      const rotate = () => {
        cards.forEach((c) => { c.dataset.pos = String((+c.dataset.pos + cards.length - 1) % cards.length); });
        top.classList.remove('is-leaving');
        shown = shown % cards.length + 1;
        if (status) status.textContent = shown + ' of ' + cards.length;
        busy = false;
      };
      if (reduce) return rotate();
      top.classList.add('is-leaving');
      setTimeout(rotate, 220);
    });
  }
  // work index: the plate follows the row you point at or focus
  const rows = document.querySelectorAll('.work__row');
  const plates = document.querySelectorAll('.plate');
  const pick = (slug) => {
    rows.forEach((r) => r.classList.toggle('is-on', r.dataset.slug === slug));
    plates.forEach((p) => p.classList.toggle('is-on', p.dataset.slug === slug));
  };
  rows.forEach((r) => { r.addEventListener('mouseenter', () => pick(r.dataset.slug)); r.addEventListener('focus', () => pick(r.dataset.slug)); });
  // campaign strip arrows
  const strip = document.querySelector('.strip');
  document.querySelectorAll('[data-strip]').forEach((b) => b.addEventListener('click', () => {
    strip.scrollBy({ left: (+b.dataset.strip) * strip.clientWidth * 0.6, behavior: reduce ? 'auto' : 'smooth' });
  }));
  // brand filters
  const chips = document.querySelectorAll('.chip');
  const tiles = document.querySelectorAll('.tile');
  chips.forEach((c) => c.addEventListener('click', () => {
    chips.forEach((x) => x.setAttribute('aria-pressed', String(x === c)));
    tiles.forEach((t) => { t.hidden = !(c.dataset.kind === 'all' || t.dataset.kind === c.dataset.kind); });
  }));
  // one reveal: the brand tiles, once
  const grid = document.querySelector('.tiles');
  if (grid && 'IntersectionObserver' in window && !reduce) {
    grid.classList.add('is-armed');
    const io = new IntersectionObserver((es) => es.forEach((e) => {
      if (e.isIntersecting) { grid.classList.add('is-seen'); io.disconnect(); }
    }), { rootMargin: '0px 0px -15%' });
    io.observe(grid);
  }
})();
</script>"""

def plate(p, i):
    big, say, style = p["plate"]
    on = " is-on" if i == 0 else ""
    if style == "photo":
        return f'<div class="plate{on}" data-slug="{p["slug"]}" aria-hidden="true"><img src="{big}" alt="" loading="lazy"></div>'
    dots = '<span class="plate__dots"></span>' if style == "paper" else ""
    return f'<div class="plate plate--{style}{on}" data-slug="{p["slug"]}" aria-hidden="true">{dots}<span class="plate__big">{big}</span><span class="plate__say">{say}</span></div>'

def home():
    deck_imgs = [("flip", "A player flips her hair mid game, visor on, red racket in hand"),
                 ("basket", "A Forecast bottle in a basket of tennis balls on a red striped towel"),
                 ("mist", "A hand sprays mist over blonde hair"),
                 ("bow", "A blonde ponytail tied with a red bow, in tennis whites")]
    figs = "\n".join(f'<figure data-pos="{i}"><img src="img/fw/{f}.jpg" alt="{a}" width="1000" height="1250"{"" if i == 0 else " loading=lazy"}></figure>' for i, (f, a) in enumerate(deck_imgs))
    rows = "\n".join(f"""<li><a class="work__row{' is-on' if i == 0 else ''}" data-slug="{p['slug']}" href="work/{p['slug']}.html">
<h3>{p['title']}</h3><span class="work__kind">{p['kind']}</span><span class="work__fact">{p['fact']}</span></a></li>""" for i, p in enumerate(PROJECTS))
    plates = "\n".join(plate(p, i) for i, p in enumerate(PROJECTS))
    fw = BY["fine-weather"]
    strip = "\n".join(f'<figure><img src="img/fw/{f}.jpg" alt="{c}, Fine Weather tennis campaign" loading="lazy"><figcaption>{c}</figcaption></figure>' for f, c in fw["pics"])
    tiles = []
    for i, b in enumerate(BRANDS):
        st = f" tile--{b['style']}" if b["style"] else ""
        mark = f'<img class="tile__mark" src="{b["mark"]}" alt="The FW monogram" width="72" height="72" loading="lazy">' if b.get("mark") else ""
        link = f'<a class="link-u" href="{b["link"][0]}">{b["link"][1]}</a>' if b["link"] else "<span></span>"
        tiles.append(f"""<li class="tile{st}" data-kind="{b['kind']}" style="--i:{i}">
<div><span class="tile__kind">{b['label']}</span></div>
<div>{mark}<h3>{b['name']}</h3><p>{b['line']}</p></div>
{link}</li>""")
    tiles = "\n".join(tiles)
    body = f"""{head("Sali Ibraheem, growth and retention marketer", "Growth and retention marketer in London. Creator partnerships, lifecycle email, and brands built from scratch.", 0)}
{LOADER}
{nav(0)}
<main>
<section class="hero"><div class="container hero__grid">
<div class="hero__text">
<h1 style="--i:0">Marketing that brings people back.</h1>
<p class="lead" style="--i:1">Growth and retention marketer in London, building brands people return to.</p>
<div class="hero__actions" style="--i:2"><a class="btn" href="#work">See the work</a><a class="btn btn--plain" href="mailto:{EMAIL}">Email me</a></div>
</div>
<div class="hero__art">
<span class="hero__dots" aria-hidden="true"></span>
<button class="deck" type="button" aria-label="Show the next photo from the Fine Weather tennis campaign">
{figs}
</button>
<p class="deck__cap"><strong>Fine Weather tennis campaign</strong><span>Tap to shuffle, <span data-deck-status role="status">1 of 4</span></span></p>
</div>
</div></section>

<section class="block" id="work"><div class="container">
<div class="head"><h2>Five pieces of work</h2></div>
<div class="work">
<ol class="work__list">
{rows}
</ol>
<div class="work__peek">{plates}</div>
</div>
</div></section>

<section class="block--l" id="fine-weather"><div class="container">
<div class="strip__top">
<div class="head"><h2>A tennis campaign for fine hair</h2><p>Forecast: good hair. My first shoot for Fine Weather.</p></div>
<div class="strip__ctrl"><button type="button" data-strip="-1" aria-label="Scroll the photos back">Back</button><button type="button" data-strip="1" aria-label="Scroll the photos on">Next</button></div>
</div>
<div class="strip" tabindex="0" aria-label="Campaign photos">
{strip}
</div>
<div class="strip__foot"><a class="link-u" href="work/fine-weather.html">How I am building Fine Weather</a></div>
</div></section>

<section class="band" aria-labelledby="band-h"><div class="container band__in">
<span class="band__dots" aria-hidden="true"></span>
<div class="band__text"><h2 id="band-h">5 signed brand deals a week.</h2><p>For 10 creators at Rose &amp; Co Media, January to June 2026.</p></div>
</div></section>

<section class="block" id="brands"><div class="container">
<div class="head"><h2>Things I have started</h2><p>Brands, ventures and small shops, all mine.</p></div>
<div class="filters" role="group" aria-label="Filter">
<button class="chip" type="button" data-kind="all" aria-pressed="true">All 12</button>
<button class="chip" type="button" data-kind="brand" aria-pressed="false">Brands</button>
<button class="chip" type="button" data-kind="venture" aria-pressed="false">Ventures</button>
<button class="chip" type="button" data-kind="shop" aria-pressed="false">Small shops</button>
</div>
<ul class="tiles">
{tiles}
</ul>
</div></section>

<section class="block" id="about"><div class="container about">
<div class="about__lead">
<h2>Psychology first, then the numbers</h2>
<p>I studied why people buy, then learned to count it. Now I use both to win customers who stay.</p>
<a class="link-u" href="cv.pdf">Download my CV</a>
</div>
<dl class="panel">
<div><dt>Retention and email</dt><dd>HubSpot segments and nurture journeys.</dd></div>
<div><dt>Creator partnerships</dt><dd>Pitching brands for a roster of creators.</dd></div>
<div><dt>Paid social</dt><dd>Meta and Google Ads.</dd></div>
<div><dt>Data</dt><dd>Python, SQL, R, Tableau and Power BI.</dd></div>
<div><dt>Study</dt><dd>MSc Marketing, Birkbeck. BA Psychology, UC Davis.</dd></div>
</dl>
</div></section>
</main>
{footer(0)}
<script>window.hallmarkSlots = (m) => {{ for (const [k, v] of Object.entries(m)) {{ const s = document.querySelector(`[data-slot="${{k}}"]`); if (!s) continue; const im = new Image(); im.src = typeof v === 'string' ? v : v.src; im.alt = (typeof v === 'object' && v.alt) || s.dataset.alt || ''; s.querySelectorAll(':scope > img').forEach((o) => o.remove()); s.prepend(im); }} }};</script>
{SCRIPT}
</body></html>"""
    return body

def case(p, i):
    nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    facts = "\n".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in p["facts"])
    beats = "\n".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in p["beats"] if b)
    pics = ""
    if p.get("pics"):
        pics = '<section class="block--s"><div class="container case-pics">' + "\n".join(
            f'<figure><img src="../img/fw/{f}.jpg" alt="{c}, Fine Weather tennis campaign" loading="lazy"><figcaption>{c}</figcaption></figure>' for f, c in p["pics"]) + "</div></section>"
    return f"""{head(p['title'].replace('&amp;', '&') + ', Sali Ibraheem', p['problem'], 1)}
{nav(1)}
<main>
<section class="container case-hero">
<p class="meta">{p['kind']}. {p['when']}</p>
<h1>{p['title']}</h1>
<p class="lead">{p['problem']}</p>
<dl class="facts">
{facts}
</dl>
</section>
<section class="block--s"><div class="container"><dl class="beats">
{beats}
</dl></div></section>
{pics}
<section class="block--s"><div class="container">
<a class="next" href="{nxt['slug']}.html"><span>Next project</span><strong>{nxt['title']}</strong></a>
</div></section>
</main>
{footer(1)}
</body></html>"""

def write(rel, html):
    path = os.path.join(SITE, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(html)

write("index.html", home())
for i, p in enumerate(PROJECTS):
    write(f"work/{p['slug']}.html", case(p, i))
write("creative/index.html", f"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><title>Brands, Sali Ibraheem</title>
<meta http-equiv="refresh" content="0; url=../index.html#brands"><link rel="canonical" href="../index.html#brands"></head>
<body><p><a href="../index.html#brands">The brands now live on the home page.</a></p></body></html>""")
print("built")
