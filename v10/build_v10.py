"""Build landing draft v10 from v9-green: business model of 2 December 2026, the loop graphic, a pricing page."""
import re, pathlib

HERE = pathlib.Path(__file__).parent
SRC = HERE.parent / 'v9-green'
loops = (HERE.parent / 'flow-concepts' / 'b' / 'index.html').read_text()
svgs = re.findall(r'<svg viewBox="0 0 1140 600".*?</svg>', loops, re.S)
LOOP = svgs[0].replace('../../v9/img/brand/', 'img/brand/')  # D1 base: developer, architect, engineer
# three partners: the client advisor sits with the developer, not as its own node or band
LOOP = re.sub(r'<rect x="319" y="320" width="502" height="170"[^>]*/><text[^>]*>Client advisor</text>', '', LOOP)
LOOP = LOOP.replace('<text x="570.0" y="34.0" font-size="15.5" font-weight="500" text-anchor="middle">Developer</text>',
    '<text x="570.0" y="24.0" font-size="15.5" font-weight="500" text-anchor="middle">Developer</text>'
    '<text x="570.0" y="44.0" font-size="12.5" fill="#8F8F8F" text-anchor="middle">Own team and/or client advisor</text>')
LOOP = re.sub(r'aria-label="[^"]*"', 'aria-label="Velto in the middle, plugged into the developer (own team and/or client advisor), the architect and the engineer, who pass the project round a loop"', LOOP, count=1)
LOOP = LOOP.replace('viewBox="0 0 1140 600"', 'viewBox="0 0 1140 470"', 1)
# architect first in the clockwise flow: developer -> architect (bottom right) -> engineer (bottom left)
LOOP = LOOP.replace('text-anchor="end">Architect</text>', 'text-anchor="end">@@ENG@@</text>').replace('text-anchor="start">Engineer</text>', 'text-anchor="start">Architect</text>').replace('@@ENG@@', 'Engineer')
LOOP = LOOP.replace('text-anchor="end">Revit · Archicad</text>', 'text-anchor="end">@@YT@@</text>').replace('text-anchor="start">Your tools</text>', 'text-anchor="start">Revit · Archicad</text>').replace('@@YT@@', 'Your tools')
LOOP = LOOP.replace('the developer (own team and/or client advisor), the architect and the engineer', 'the developer (own team and/or client advisor), then the architect, then the engineer')
assert 'Client advisor</text>' not in LOOP and 'Own team and/or client advisor' in LOOP

DRAFT = '<div class="draft">Draft v10 · 7 December 2026 · business model of 2 December, the loop graphic, a pricing page · not the live page</div>'
NAV = ('<div class="right"><a href="index.html#how">How it works</a><a href="index.html#build">Velto Build</a>'
       '<a href="index.html#deliver">Velto Deliver</a><a href="pricing.html">Pricing</a><a href="about.html">About</a>'
       '<a href="https://app.velto.build/login">Log in</a><a class="btn s" href="https://app.velto.build/signup">Check your plot</a></div>')
FOOT_LINKS = '<span><a href="pricing.html" style="text-decoration:underline">Pricing</a> · <a href="about.html" style="text-decoration:underline">About Velto</a> · velto.build</span>'
CTA = 'Check your plot for free'
TALK = '<a class="btn o" href="mailto:filip@velto.build?subject=Velto">Talk to us</a>'

CSS = """
/* v10 */
.loop{margin-top:40px;border:1px solid #ECECEC;border-radius:20px;background:#FAFAFA;padding:12px 8px}
.loop svg{width:100%;height:auto;font-family:Inter,sans-serif}
.lsteps{display:grid;grid-template-columns:repeat(3,1fr);gap:28px;margin-top:36px}
.lsteps b{display:block;color:var(--accent,#2F5640);font-size:14px;margin-bottom:6px}
.lsteps h3{font-size:19px;margin:0 0 6px}
.lsteps p{font-size:15.5px;color:#6B6B6B;margin:0}
.market .mcols{display:grid;grid-template-columns:repeat(3,1fr);gap:28px;margin-top:36px}
.market .mcols b{display:block;color:#2F5640;font-size:14px;margin-bottom:6px}
.market h3{font-size:19px;margin:0 0 6px}
.market .mcols p{font-size:15.5px;color:#6B6B6B;margin:0}
.principles{display:grid;grid-template-columns:repeat(2,1fr);gap:28px 56px;margin-top:32px}
.principles h3{font-size:19px;margin:0 0 6px}
.principles p{font-size:16px;color:#6B6B6B;margin:0}
.ctx{margin-top:28px;font-size:15px;color:#6B6B6B;max-width:820px}
.plans{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:44px}
.plan{border:1px solid #ECECEC;border-radius:18px;padding:26px 22px;display:flex;flex-direction:column;background:#fff}
.plan.hl{border:1.5px solid #2F5640;box-shadow:0 8px 28px rgba(47,86,64,.10)}
.plan .tag{display:inline-block;font-size:12px;font-weight:600;letter-spacing:.4px;color:#2F5640;background:#EAF2EC;border-radius:999px;padding:3px 10px;margin-bottom:12px;align-self:flex-start}
.plan h3{font-size:21px;margin:0 0 4px}
.plan .who{font-size:14px;color:#6B6B6B;margin:0 0 18px}
.plan .price{font-size:30px;font-weight:600;letter-spacing:-.5px;margin:0}
.plan .per{font-size:13.5px;color:#6B6B6B;margin:2px 0 18px}
.plan ul{list-style:none;padding:0;margin:0 0 22px;font-size:15px}
.plan li{padding:6px 0 6px 22px;position:relative;border-top:1px solid #F2F2F2}
.plan li:before{content:"";position:absolute;left:2px;top:13px;width:9px;height:5px;border-left:2px solid #2F5640;border-bottom:2px solid #2F5640;transform:rotate(-45deg)}
.plan .btn{margin-top:auto;text-align:center}
.tiers{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:22px}
.tier{border:1px solid #ECECEC;border-radius:18px;padding:24px 22px;background:#FAFAFA}
.tier h3{font-size:19px;margin:0 0 6px}.tier p{font-size:15px;color:#6B6B6B;margin:0 0 14px}
.addons{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:22px}
.addons div{border-top:2px solid #2F5640;padding-top:14px}
.addons b{font-size:16px}.addons p{font-size:15px;color:#6B6B6B;margin:4px 0 0}
.faq{display:grid;grid-template-columns:1fr 1fr;gap:26px 56px;margin-top:30px}
.faq h3{font-size:17px;margin:0 0 6px}.faq p{font-size:15.5px;color:#6B6B6B;margin:0}
@media (max-width:900px){.lsteps,.market .mcols,.principles,.plans,.tiers,.addons,.faq{grid-template-columns:1fr}}
"""

def common(s):
    s = re.sub(r'<div class="draft">.*?</div>', DRAFT, s, count=1)
    s = re.sub(r'<div class="right">.*?</div>', NAV, s, count=1)
    s = re.sub(r'<span><a href="about.html" style="text-decoration:underline">About Velto</a> · velto.build</span>', FOOT_LINKS, s)
    s = s.replace('Try Velto free for 7 days', CTA)
    return s

def rep(s, old, new):
    assert old in s, old[:70]
    return s.replace(old, new)

# ---------- index ----------
s = common((SRC / 'index.html').read_text())
s = s.replace('<title>Velto · landing draft v9 (green)</title>', '<title>Velto · landing draft v10</title>')
s = rep(s, '<p class="lead" style="margin-top:24px">Velto is the AI-assisted platform where developers and their partners optimise their building projects together, early, when every choice is worth the most.</p>',
        '<p class="lead" style="margin-top:24px">Velto is the AI assistant for the developer and the client advisor. Start from an address, bring the architect and the engineer in early, and agree on one baseline for cost, time and CO₂ while every choice is still worth the most.</p>')
s = rep(s, '<div class="parts"><div><b>Velto Build</b>Get the project right early, together.</div><div class="dl"><b>Velto Deliver</b>Carry the decisions on into your own tools.</div></div>',
        '<div class="parts"><div><b>Velto Build</b>Get the project right early, together.</div><div class="dl"><b>Velto Deliver</b>Carry the decisions on into your own tools.</div></div>')
s = rep(s, ' <h3 style="margin-top:56px;font-size:22px">With Velto, early on, you can:</h3>',
        ' <p class="ctx"><b style="color:#0D0D0D">And the rules are tightening.</b> Denmark has capped the CO₂ of new buildings since 2023, with stricter limits in 2027 and 2029. From 2028 the EU makes the calculation mandatory in every member state, and green financing already asks for it.</p>\n <h3 style="margin-top:56px;font-size:22px">With Velto, early on, you can:</h3>')
# how it works: the loop
s = re.sub(r'<section><div class="w">\n <div class="eb">How Velto works</div>.*?</div></section>',
    '<section id="how"><div class="w">\n <div class="eb">How Velto works</div>\n'
    ' <h2>One project, one baseline, everyone in their own tools.</h2>\n'
    ' <p class="lead" style="margin-top:20px">The developer and the client advisor shape the project in Velto. The architect and the engineer join early. Velto sits in the middle and plugs into each party, so the project goes round between them while everyone keeps working the way they already do. Your data stays with you.</p>\n'
    f' <div class="loop">{LOOP}</div>\n'
    ' <div class="lsteps"><div><b>1</b><h3>Start from an address</h3><p>Velto does the plot homework and puts a first building on the site.</p></div>'
    '<div><b>2</b><h3>Decide together</h3><p>Invite the advisor, architect and engineer. Compare options on cost, time and CO₂ and lock one baseline.</p></div>'
    '<div><b>3</b><h3>Carry it on</h3><p>The baseline travels into the tools each party already uses, through design, tender and delivery.</p></div></div>\n'
    ' <p class="solo">Start on your own and invite your partners when you are ready.</p>\n</div></section>', s, count=1, flags=re.S)
s = rep(s, '<section><div class="w">\n <div class="eb">Velto Build</div>', '<section id="build"><div class="w">\n <div class="eb">Velto Build</div>')
s = rep(s, '<p class="lead" style="margin-top:20px">The developer, the architect and the engineer configure and compare alternatives on the same basis, and Velto helps you optimise between cost, time, buildability, sustainability and livability, in line with your ambitions.</p>',
        '<p class="lead" style="margin-top:20px">The developer and the client advisor, with the architect and the engineer, configure and compare alternatives on the same basis. The Velto agent helps you optimise between cost, time, buildability, sustainability and livability, in line with your ambitions, and together you lock the baseline.</p>')
# deliver: integration first, honest about status
s = rep(s, '<section class="deliver"><div class="w">', '<section class="deliver" id="deliver"><div class="w">')
s = re.sub(r'<div class="dcols">.*?</div></div>\n', '<div class="dcols"><div><b>01</b><h3>In your own tools</h3><p>The baseline and the model go into the tools each party already uses, and changes flow back. Everyone on the project connects for free.</p></div>'
           '<div><b>02</b><h3>One basis all the way</h3><p>The architect and the engineer finish the design on what was decided, so choices are not argued again at every handover.</p></div>'
           '<div><b>03</b><h3>Modules for your job</h3><p>Own prices and build-ups, tenders, social housing: modules built together with partners and switched on per company.</p></div></div>\n'
           ' <p style="margin-top:28px;font-size:15px;opacity:.8">Velto Deliver is being built with our first partners.</p>\n', s, count=1, flags=re.S)
# marketplace section before the closing CTA
s = rep(s, '<section><div class="w" style="text-align:center">',
        '<section class="market" id="marketplace"><div class="w">\n <div class="eb">Marketplace</div>\n'
        ' <h2>For manufacturers: be in the specification when it is decided.</h2>\n'
        ' <p class="lead" style="margin-top:20px">Put your verified products and build-ups into Velto, with EPD, LCA and price. They appear in the configurator, and the Velto agent can propose the best price, the best LCA, or both.</p>\n'
        ' <div class="mcols"><div><b>01</b><h3>Verified by Velto</h3><p>Every product is checked before it appears.</p></div><div><b>02</b><h3>No paid ranking</h3><p>Payment never buys a better place in a comparison.</p></div><div><b>03</b><h3>Your advantage, early</h3><p>A low-CO₂ product shows its strength while the choice is still open.</p></div></div>\n'
        ' <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:40px"><a class="btn o" href="mailto:filip@velto.build?subject=Velto%20Marketplace">Talk to us about the Marketplace</a></div>\n'
        '</div></section>\n\n<section><div class="w" style="text-align:center">')
s = rep(s, '<p class="lead" style="margin:18px auto 0">Check your plot for free.</p>', '<p class="lead" style="margin:18px auto 0">Check your plot for free, and see the <a href="pricing.html" style="text-decoration:underline">prices</a> when you want to do more.</p>')
assert '7 days' not in s
(HERE / 'index.html').write_text(s)

# ---------- about ----------
a = common((SRC / 'about.html').read_text())
a = a.replace('<title>About Velto · draft v6</title>', '<title>About Velto · draft v10</title>')
a = re.sub(r'<section><div class="w">\n <div class="eb">How Velto fits in</div>.*?</div></section>',
    '<section><div class="w">\n <div class="eb">How Velto fits in</div>\n'
    ' <h2>Velto in the middle, everyone in their own tools.</h2>\n'
    ' <p class="lead" style="margin-top:18px">Velto is the AI assistant to the developer and the client advisor. It brings the architect and the engineer in early, keeps one baseline, and plugs into the tools each party already uses.</p>\n'
    f' <div class="loop">{LOOP}</div>\n</div></section>\n\n'
    '<section><div class="w">\n <div class="eb">How we work</div>\n <h2>Five principles.</h2>\n <div class="principles">'
    '<div><h3>Follow the money</h3><p>The developer pays for certainty and brings the others in. Everyone wins, and the developer wins most.</p></div>'
    '<div><h3>The person has to win</h3><p>Velto is bought by companies and used by people. If the architect or engineer at the desk gets nothing out of it, it has failed.</p></div>'
    '<div><h3>Complex inside, simple outside</h3><p>The AI does the hard part, so nobody needs special skills to work together.</p></div>'
    '<div><h3>Your data stays yours</h3><p>Each party works in its own tools and keeps its own data and prices.</p></div>'
    '<div><h3>Partners, not rivals</h3><p>The design and project platforms are where the project goes next. Velto owns the start, where every project begins.</p></div>'
    '</div>\n</div></section>', a, count=1, flags=re.S)
assert '7 days' not in a and 'not as integrations' not in a
(HERE / 'about.html').write_text(a)

# ---------- pricing ----------
head = re.search(r'^.*?</nav>', s, re.S).group(0).replace('<title>Velto · landing draft v10</title>', '<title>Velto · pricing · draft v10</title>')
foot = re.search(r'<footer>.*$', s, re.S).group(0)
def plan(name, who, price, per, items, btn, href, hl=False, tag=''):
    t = f'<span class="tag">{tag}</span>' if tag else ''
    lis = ''.join(f'<li>{i}</li>' for i in items)
    cls = 'btn' if hl else 'btn o'
    return f'<div class="plan{" hl" if hl else ""}">{t}<h3>{name}</h3><p class="who">{who}</p><p class="price">{price}</p><p class="per">{per}</p><ul>{lis}</ul><a class="{cls}" href="{href}">{btn}</a></div>'
signup = 'https://app.velto.build/signup'
plans = ''.join([
    plan('Plot check', 'See what your plot allows', 'Free', 'one address, with an account',
         ['Plot insight from the address', 'Local plan, area and demand', 'Surroundings and transport'], CTA, signup),
    plan('Pro', 'For the developer, advisor, architect or engineer', 'DKK 995', 'per user a month, or DKK 9,950 a year',
         ['Unlimited projects', 'Configurator: CLT, hybrid, concrete', 'The Velto agent, 300 credits a month', 'Invite collaborators'], 'Buy Pro', signup, True),
    plan('Business', 'For teams and firms', 'DKK 1,995', 'per user a month',
         ['Everything in Pro', 'Shared company workspace', 'Company build-ups and private price lists', 'Shared credit pool, admin', 'Baseline reports included'], 'Buy Business', signup),
    plan('Enterprise', 'For large advisors and developers', 'Talk to us', 'firm-wide agreement',
         ['Your own Velto engine', 'Your data and prices', 'Modules for your workflows', 'Onboarding and support'], 'Talk to us', 'mailto:filip@velto.build?subject=Velto%20Enterprise'),
])
body = f'''
<header style="padding:80px 0 40px"><div class="w" style="text-align:center">
 <div class="eb">Pricing</div>
 <h1 style="margin:0 auto;max-width:820px">Start with your plot. Pay when you want to do more.</h1>
 <p class="lead" style="margin:22px auto 0">Velto Build is bought online. Velto Deliver, industry modules and the Marketplace are set up with you.</p>
</div></header>

<section style="padding-top:0"><div class="w">
 <div class="eb">Velto Build</div>
 <div class="plans">{plans}</div>
 <div class="addons">
  <div><b>Extra credits</b><p>DKK 200 per 100 credits, when the monthly allowance runs out.</p></div>
  <div><b>Baseline report</b><p>250 credits or DKK 1,500 per locked report on Pro. Included in Business.</p></div>
  <div><b>Yearly billing</b><p>Two months free on Pro when paid yearly.</p></div>
 </div>
 <p class="note" style="margin-top:22px">All prices in DKK excluding VAT.</p>
</div></section>

<section><div class="w">
 <div class="eb">Beyond Build</div>
 <h2>Carry the project on, with us.</h2>
 <div class="tiers">
  <div class="tier"><h3>Velto Deliver</h3><p>Your baseline in Revit, Archicad and Rhino, and back. Priced per project and paid by the developer or advisor at the go decision. Everyone else on the project connects for free.</p><a class="btn o" href="mailto:filip@velto.build?subject=Velto%20Deliver">Contact us</a></div>
  <div class="tier"><h3>Industry modules</h3><p>Built with you for a specific job: social housing, tenders and pricing, your own build-ups. A co-creation project, then a subscription.</p><a class="btn o" href="mailto:filip@velto.build?subject=Velto%20modules">Contact us</a></div>
  <div class="tier"><h3>Marketplace</h3><p>For manufacturers and suppliers. Verified products with EPD, LCA and price in the configurator. No paid ranking.</p><a class="btn o" href="mailto:filip@velto.build?subject=Velto%20Marketplace">Contact us</a></div>
 </div>
</div></section>

<section><div class="w">
 <div class="eb">Questions</div>
 <div class="faq">
  <div><h3>What is a credit?</h3><p>One piece of work by the Velto agent, such as setting up a building, comparing options or answering a question about your project.</p></div>
  <div><h3>Is there a free trial?</h3><p>The plot check is free for as long as you like. When you want the configurator, the agent and the report, you choose Pro or Business.</p></div>
  <div><h3>Who owns my data?</h3><p>You do. Your project, prices and build-ups stay yours and are never shown to other customers. Anonymised data may be used to improve Velto, as set out in the terms.</p></div>
  <div><h3>Can I cancel?</h3><p>Monthly plans can be cancelled at the end of any month. Yearly plans run for the year.</p></div>
  <div><h3>Do my partners need to pay?</h3><p>To work in Velto Build, each person needs a seat. With Velto Deliver, everyone on the project connects for free.</p></div>
  <div><h3>Do you work with large firms?</h3><p>Yes. Talk to us about Enterprise, Velto Deliver and modules built for your workflows.</p></div>
 </div>
</div></section>
'''
(HERE / 'pricing.html').write_text(head + body + foot)

css = (SRC / 'style.css').read_text()
(HERE / 'style.css').write_text(css + CSS)
print('v10 built')
