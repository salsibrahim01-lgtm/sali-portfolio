"""Builds Sali Ibraheem's portfolio as static HTML.
All copy lives in this file. Edit PROJECTS, CHARTS or the SECTIONS lists, then run: python3 build.py
Placeholders use ph("..."), which renders a signal colour chip so missing results are obvious."""
import os, shutil

SITE = os.path.dirname(os.path.abspath(__file__))
LINKEDIN = "https://www.linkedin.com/in/sali-ibraheem-362b3218b/"
EMAIL = "salsibrahim01@gmail.com"
INSTAGRAM = "https://www.instagram.com/secondhouseagency/"
PLACEHOLDERS = []

def ph(text, page):
    PLACEHOLDERS.append((page, text))
    return f'<span class="chip">[{text}]</span>'

# ---------- projects ----------
PROJECTS = [
 dict(slug="rose-co", tag="Creator partnerships", title="Rose &amp; Co Media",
      when="Rose &amp; Co Media, January to June 2026",
      problem="Ten creator clients needed brand deals, week after week.",
      result="5 signed brand collaborations a week.",
      beats=[("The problem","Ten creator clients needed brand collaborations, and the search for them could not stall."),
             ("My insight","Brands reply when a pitch is written for that creator, so the work has to stay personal and weekly."),
             ("What I built","From January to June 2026 at Rose &amp; Co Media I managed 10 creator clients, sent 80+ personalised pitches a week, and ran Meta and Google Ads campaigns beside the outreach."),
             ("The result","That work closed 5 signed brand collaborations a week."),
             ("What I would do next","Next I would mark which pitch and which ad sat behind each signed deal, so the following week starts from what already worked.")],
      stats=[("10 creator clients","The roster I managed."),("80+ pitches a week","Personalised, not one template for all."),("Meta and Google Ads","Campaigns run beside the outreach."),("5 signed a week","Brand collaborations closed.")]),
 dict(slug="retention-model", tag="MSc dissertation", title="Retention and lifetime value",
      when="MSc Marketing dissertation, Birkbeck",
      problem="A better product recommendation only matters if people buy again.",
      result=None, result_ph="ADD RESULT: dissertation findings",
      beats=[("The problem","Retailers invest in better product recommendations, but a recommendation only pays off if the customer comes back."),
             ("My insight","So the test should be repeat buying and lifetime value, not only whether a recommendation was accurate."),
             ("What I built","A Python pipeline on 31M+ H&amp;M transactions. It predicts repeat purchases and customer lifetime value, and tests whether more accurate product recommendations lead to more repeat buying."),
             ("The result",None),
             ("What I would do next","Turn the model into a simple view a marketing team could use to decide which customers to win back first.")],
      stats=[("31M+ transactions","H&amp;M purchase data."),("Repeat purchase","Predicted per customer."),("Lifetime value","Predicted per customer."),("Recommendation test","Does accuracy lead to repeat buying?")]),
 dict(slug="starbeam", tag="Launch nurture", title="Starbeam",
      when="Starbeam, July 2025 to January 2026",
      problem="Early adopters needed a next step after they joined.",
      result=None, result_ph="ADD RESULT: open rates / clicks / activations",
      beats=[("The problem","Early adopters were joining an AI wellness startup ahead of launch, and a sign up alone is not an active user."),
             ("My insight","People join for different reasons, so one email for everyone would not move them all."),
             ("What I built","I segmented early adopters in HubSpot and built automated nurture emails for a multi channel launch."),
             ("The result",None),
             ("What I would do next","Give each journey one clear activation goal, so every email is judged by whether people went on to use the product.")],
      stats=[("HubSpot segments","Early adopters grouped by need."),("Nurture emails","Automated journeys for each segment."),("Multi channel","Built for a launch across channels."),("Seven months","July 2025 to January 2026.")]),
 dict(slug="second-house", tag="Agency", title="The Second House",
      when="My agency, 2026 to now",
      problem="A first visit is not yet a customer who comes back.",
      result=None, result_ph="ADD RESULT",
      beats=[("The problem","Wellness businesses pay to win a first visit, and many first time clients never return."),
             ("My insight","Retention should be designed into the offer, so the next step is already there."),
             ("What I built","An agency built around turning first time clients into repeat revenue. A three tier service menu moves clients from one service to an ongoing plan. I am also building a self serve retention kit that helps Pilates studios turn intro offer clients into members."),
             ("The result",None),
             ("What I would do next","Launch the Pilates kit with a first group of studios and track how many intro clients become members.")],
      stats=[("Three tiers","From one service to an ongoing plan."),("Retention kit","For Pilates studios, in progress."),("Wellness focus","Med spas, salons and studios."),("Founder","Built and run by me.")]),
 dict(slug="fine-weather", tag="Brand in progress", title="Fine Weather",
      when="My hair care brand, in progress",
      problem="Fine hair loses a fresh blowout too fast.",
      result=None, result_ph="ADD RESULT: follower / waitlist numbers",
      beats=[("The problem","Fine hair loses a fresh blowout fast, and the women who love a blowout feel it most."),
             ("My insight","Build the audience before the product, so the launch has people waiting for it."),
             ("What I built","A hair care brand built from scratch. I am growing an audience on TikTok and Instagram with a build a hair brand with me series ahead of a waitlist launch. The tennis campaign is the creative proof. AI is a tool, not the hook."),
             ("The result",None),
             ("What I would do next","Open the waitlist and test which videos bring in the most sign ups.")],
      stats=[("Built from scratch","Name, identity and products."),("TikTok and Instagram","A build with me series."),("Tennis campaign","The creative proof."),("Waitlist next","Audience before launch.")],
      images=True),
 dict(slug="devin", tag="Draft", title="Devin onboarding teardown",
      when="Draft, not yet written",
      problem="Onboarding teardown of Devin by Cognition.",
      result=None, result_ph="ADD TEARDOWN", draft=True,
      beats=[(b, None) for b in ["The problem","My insight","What I built","The result","What I would do next"]],
      stats=[]),
]
BYSLUG = {p["slug"]: p for p in PROJECTS}

# Dissertation charts. Values stay empty until real findings exist; no fake bars are ever drawn.
CHARTS = [
 dict(title="Repeat purchase prediction", x="Model", y="Accuracy", values=None),
 dict(title="Customer lifetime value", x="Customer group", y="Predicted lifetime value", values=None),
]

# ---------- shared layout ----------
def page(title, desc, body, depth=0, noindex=False):
    p = "../" * depth
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
{robots}
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%235C1A1B'/%3E%3Cpath d='M11 26V14a5 5 0 0 1 10 0v12z' fill='%23F2EFE8'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@500;600&family=Instrument+Serif&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}style.css">
</head>
<body id="top">
<header class="top"><div class="wrap">
<div class="brandbox"><a class="brand" href="{p}index.html">Sali Ibraheem</a><span class="mono">Growth marketing</span></div>
<nav class="main" id="nav" aria-label="Main">
<a href="{p}index.html#work">Work</a>
<a href="{p}index.html#about">About</a>
<a href="#contact">Contact</a>
</nav>
<div class="right"><span><span class="dot"></span>Open to growth roles</span><a class="pill" href="{p}cv.pdf">Resume</a></div>
<button class="menu-btn" aria-expanded="false" aria-controls="nav" onclick="var n=document.getElementById('nav');n.classList.toggle('open');this.setAttribute('aria-expanded',n.classList.contains('open'))">Menu</button>
</div></header>
<main>
{body}
</main>
{footer(p)}
</body>
</html>
"""

def footer(p, num="06"):
    return f"""<footer class="contact" id="contact"><div class="wrap">
<div class="kicker mono"><span class="tag">{num}</span><span class="rule"></span>Contact</div>
<h2 class="serif">Hiring a growth marketer?<br>Write to me.</h2>
<a class="big" href="mailto:{EMAIL}">{EMAIL}</a>
<div class="links">
<div><span class="mono">LinkedIn</span><a href="{LINKEDIN}" target="_blank" rel="noopener">Sali Ibraheem ↗</a></div>
<div><span class="mono">Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></div>
<div><span class="mono">Instagram</span><a href="{INSTAGRAM}" target="_blank" rel="noopener">@secondhouseagency ↗</a></div>
<div><span class="mono">CV</span><a href="{p}cv.pdf">Download PDF ↓</a></div>
</div>
<div class="fine"><span>© 2026 Sali Ibraheem, London</span><span><a href="{p}creative/index.html">Brand first page</a> &nbsp; · &nbsp; <a href="#top">Back to top</a></span></div>
</div></footer>"""

def kicker(num, label):
    return f'<div class="kicker mono"><span class="tag">{num}</span><span class="rule"></span>{label}</div>'

# ---------- homepage sections ----------
def s_hero(pg, p):
    return f"""<section class="hero wrap">
<div class="kicker mono"><span class="tag">MSc</span><span class="rule"></span>Marketing, Birkbeck, University of London</div>
<h1 class="name serif">Sali Ibraheem</h1>
<p class="position serif">Growth marketer who turns first time users into repeat, paying customers.</p>
<p class="intro">I look for the moment someone tries a product and does not come back. Then I build the emails, offers and campaigns that ask them to stay, and I check whether they did.</p>
<div class="btns"><a class="btn solid" href="{p}cv.pdf">Resume</a><a class="btn" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a><a class="btn" href="mailto:{EMAIL}">Email</a></div>
</section>"""

def card(pr, pg, p):
    res = f'<p class="result">{pr["result"]}</p>' if pr["result"] else ph(pr["result_ph"], pg)
    return f"""<article class="card"><span class="mono">{pr["tag"]}</span>
<h3 class="serif">{pr["title"]}</h3><p>{pr["problem"]}</p>{res}<br>
<a class="more" href="{p}work/{pr["slug"]}.html">Read the case study</a></article>"""

def s_work(pg, p, num):
    sh, dv = BYSLUG["second-house"], BYSLUG["devin"]
    return f"""<section class="block wrap" id="work">{kicker(num,"Selected work")}
<h2 class="serif">Selected work</h2><p class="lead">What was the problem, what did I do, and what happened.</p>
<div class="cards">{"".join(card(BYSLUG[s], pg, p) for s in ["rose-co","retention-model","starbeam"])}</div>
<div class="minor">
<div><div class="arch-box"><div class="arch">II</div></div><span class="mono" style="color:var(--signal)">Agency</span>
<h3 class="serif" style="font-size:36px;line-height:1.1;margin:6px 0">The Second House</h3><p>{sh["problem"]}</p>{ph(sh["result_ph"], pg)}<br><a class="more" href="{p}work/second-house.html">Read the case study</a></div>
<div style="align-self:end"><span class="draft">DRAFT</span><p style="margin-top:8px">{dv["problem"]}</p>{ph(dv["result_ph"], pg)}<br><a class="more" href="{p}work/devin.html">Open the draft</a></div>
</div></section>"""

def chart_svg(c):
    # Empty, labelled frame. Bars are drawn only when c["values"] holds real numbers.
    return f"""<svg viewBox="0 0 400 220" role="img" aria-label="{c['title']}, values not added yet">
<line x1="50" y1="20" x2="50" y2="180" stroke="#141311"/><line x1="50" y1="180" x2="390" y2="180" stroke="#141311"/>
<text x="20" y="100" font-size="10" font-family="Inter" transform="rotate(-90 20 100)" text-anchor="middle">{c['y']}</text>
<text x="220" y="205" font-size="10" font-family="Inter" text-anchor="middle">{c['x']}</text>
<text x="220" y="100" font-size="11" font-family="Inter" fill="#5d5a55" text-anchor="middle">No values yet</text></svg>"""

def s_data(pg, p, num):
    charts = "".join(f'<div class="chart"><h4>{c["title"]}</h4>{chart_svg(c)}{ph("ADD RESULT: dissertation findings", pg)}</div>' for c in CHARTS)
    return f"""<section class="block wrap" id="data">{kicker(num,"Data case study")}
<h2 class="serif">The data case study</h2>
<p class="lead">The dissertation pipeline is real. The chart values are not filled in yet, so the frames stay empty.</p>
<div class="pipeline">
<div class="step"><span class="mono">01</span><h4>Transactions</h4><p>31M+ H&amp;M purchases</p></div>
<div class="step"><span class="mono">02</span><h4>Features</h4><p>From the transactions</p></div>
<div class="step"><span class="mono">03</span><h4>Prediction</h4><p>Repeat purchase and customer lifetime value</p></div>
<div class="step"><span class="mono">04</span><h4>Test</h4><p>Whether more accurate recommendations lead to more repeat buying</p></div>
</div>
<div class="charts">{charts}</div>
<a class="more" style="margin-top:24px" href="{p}work/retention-model.html">Read the dissertation case study</a>
</section>"""

def s_brand(pg, p, num):
    fw = BYSLUG["fine-weather"]
    tennis = "".join(f'<img src="{p}img/tennis-{i}.jpg" alt="Fine Weather tennis campaign, image {i} of 6" loading="lazy" width="171" height="219">' for i in range(1,7))
    return f"""<section class="block wrap" id="brand">{kicker(num,"Brand and creative")}
<h2 class="serif">Brand and creative</h2><p class="lead">Visual work, kept beside the growth cases.</p>
<div class="brands">
<div><img src="{p}img/fine-weather.jpg" alt="Fine Weather campaign photo, a fresh blowout on a tennis court" loading="lazy" width="350" height="220"><h3 class="serif">Fine Weather</h3><p>A hair care brand in progress. The tennis campaign is the creative proof. <a href="{p}work/fine-weather.html">Read the case study</a></p>{ph(fw["result_ph"], pg)}</div>
<div><img src="{p}img/afterglow.jpg" alt="Afterglow app screens, choosing a mood and a planned evening" loading="lazy" width="350" height="219"><h3 class="serif">Afterglow</h3><p>A wellness app that plans and books a self care day in one tap. <a href="https://afterglow-lake-omega.vercel.app" target="_blank" rel="noopener">See the prototype ↗</a></p></div>
<div><div class="swatches" aria-hidden="true"><div class="row"><span style="background:#F6E8C3"></span><span style="background:#F3DCA6"></span><span style="background:#EEC88A"></span><span style="background:#E8A877"></span><span style="background:#D9876E"></span><span style="background:#B8716C"></span><span style="background:#8A5B6A"></span><span style="background:#4E4462"></span></div><span>A little something for every hour.</span></div><h3 class="serif">Little Hours</h3><p>A little something for every hour.</p></div>
<div><img src="{p}img/aura-essence.jpg" alt="Aura + Essence store showing an LED face mask" loading="lazy" width="350" height="190"><h3 class="serif">Aura + Essence</h3><p>A skin care brand with a live store. <a href="https://auraessence.co.uk" target="_blank" rel="noopener">Visit the store ↗</a></p></div>
</div>
<div class="tennis">{tennis}</div>
<p class="caption">Fine Weather tennis campaign. AI is a tool, not the hook.</p>
</section>"""

def s_about(pg, p, num):
    return f"""<section class="block wrap about" id="about">{kicker(num,"About")}
<h2 class="serif">About</h2>
<p>I am Sali. I live in London and I am finishing an MSc in Marketing at Birkbeck.</p>
<p>I care about the moment after a first try. A first visit, a first email, a first purchase. That is where a business either earns a second one or loses the person. Most of this work sits in wellness, including Pilates studios and a hair brand I am building. I also run The Second House, an agency for that same problem.</p>
</section>"""

# Homepage section order is set here. /creative reuses the same sections, brand first.
SECTIONS_HOME = ["work", "data", "brand", "about"]
SECTIONS_CREATIVE = ["brand", "work", "about"]
FN = {"work": s_work, "data": s_data, "brand": s_brand, "about": s_about}

def build_home(order, pg, depth):
    p = "../" * depth
    parts = [s_hero(pg, p)] + [FN[k](pg, p, f"{i+1:02d}") for i, k in enumerate(order)]
    return "\n".join(parts)

# ---------- case study pages ----------
def build_case(pr, nxt):
    pg = f"/work/{pr['slug']}"
    beats = ""
    for label, text in pr["beats"]:
        if text is None:
            body = ph(pr["result_ph"], pg)
        else:
            body = f"<p>{text}</p>"
        beats += f'<div class="beat"><span class="label">{label}</span>{body}</div>'
    stats = ""
    if pr["stats"]:
        stats = '<div class="statrow">' + "".join(f'<div><span class="mono">{i+1:02d}</span><h4>{a}</h4><p>{b}</p></div>' for i,(a,b) in enumerate(pr["stats"])) + "</div>"
    imgs = ""
    if pr.get("images"):
        imgs = '<div class="tennis">' + "".join(f'<img src="../img/tennis-{i}.jpg" alt="Fine Weather tennis campaign, image {i} of 6" loading="lazy" width="171" height="219">' for i in range(1,7)) + '</div><p class="caption">Fine Weather tennis campaign.</p>'
    label = "Draft" if pr.get("draft") else "Case study"
    body = f"""<section class="cs wrap">
<div class="kicker mono"><span class="tag">{label}</span><span class="rule"></span>{pr["when"]}</div>
<h1 class="serif">{pr["title"]}</h1>
{beats}{stats}{imgs}
<a class="next" href="{nxt['slug']}.html"><span class="mono">Next</span><span class="serif">{nxt['title']}</span></a>
</section>"""
    return page(f"{pr['title']} | Sali Ibraheem", pr["problem"], body, 1, noindex=pr.get("draft", False))

def main():
    os.makedirs(f"{SITE}/work", exist_ok=True); os.makedirs(f"{SITE}/creative", exist_ok=True)
    with open(f"{SITE}/index.html", "w") as f:
        f.write(page("Sali Ibraheem | Growth marketer", "Growth marketer who turns first time users into repeat, paying customers.", build_home(SECTIONS_HOME, "/", 0)))
    with open(f"{SITE}/creative/index.html", "w") as f:
        f.write(page("Sali Ibraheem | Brand and creative", "Brand and creative work by Sali Ibraheem.", build_home(SECTIONS_CREATIVE, "/creative", 1), 1))
    order = [p for p in PROJECTS]
    for i, pr in enumerate(order):
        with open(f"{SITE}/work/{pr['slug']}.html", "w") as f:
            f.write(build_case(pr, order[(i+1) % len(order)]))
    seen = []
    for pg, t in PLACEHOLDERS:
        if (pg, t) not in seen: seen.append((pg, t))
    with open(os.path.join(SITE, "PLACEHOLDERS.txt"), "w") as f:
        f.write("\n".join(f"{pg}\t[{t}]" for pg, t in seen))
    print("built", len(seen), "placeholders")

main()
