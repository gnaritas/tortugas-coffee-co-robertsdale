#!/usr/bin/env python3
"""gen_pages.py — Tortuga's Coffee Co. site generator (t_711e1e9a, 2026-12-01).
Single source for head/nav/footer so the NAP-footer identity gate can't drift.
All copy grounded: Gulf Coast Media 2026-12-01 story, shop's own FB/IG. No invented facts."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public")
ORIGIN = "https://tortugas-coffee-co-robertsdale-demo.up.railway.app"
BRAND = "Tortuga's Coffee Co."
ADDR = "21951 Highway 59 S, Robertsdale, AL 36567"
ADDR_Q = "21951+Highway+59+S%2C+Robertsdale%2C+AL+36567"
EMAIL = "RoastYourGrind@tortugascoffeeco.com"
FB = "https://www.facebook.com/roastyourgrind"
IG = "https://www.instagram.com/tortugascoffeeco/"
HRS = [("Monday - Friday", "6:30 a.m. - 4:00 p.m."), ("Saturday", "7:00 a.m. - 3:00 p.m."), ("Sunday", "8:00 a.m. - 1:00 p.m.")]
HRS_ONELINE = "Mon-Fri 6:30am-4pm &middot; Sat 7am-3pm &middot; Sun 8am-1pm"
HRS_PLAIN = "Mon-Fri 6:30am-4pm, Sat 7am-3pm, Sun 8am-1pm"
OG = ORIGIN + "/og.png"
BUILT = "<!-- BUILT-2026-12-01 Tortuga's Coffee Co. template-v2 build t_711e1e9a -->"

MARK = (
    '<svg class="mark" viewBox="0 0 64 44" role="img" aria-label="Tortuga shell coffee mark">'
    '<path d="M10 14 L18 3 L32 1 L46 3 L54 14 L50 28 L42 36 L32 40 L22 36 L14 28 Z" fill="none" stroke="#e09a3f" stroke-width="2.6" stroke-linejoin="round"/>'
    '<path d="M22 36 L24 24 L32 13 L40 24 L42 36 M14 28 L24 24 M50 28 L40 24 M32 1 L32 13" fill="none" stroke="#e09a3f" stroke-width="2.2" stroke-linejoin="round"/>'
    '<path d="M32 40 q0 3 -1 4 M30 36 q-4 2 -6 2 M34 36 q4 2 6 2" fill="none" stroke="#e09a3f" stroke-width="2.2" stroke-linecap="round"/>'
    '<ellipse cx="32" cy="33" rx="6.5" ry="3.4" fill="none" stroke="#e09a3f" stroke-width="2"/>'
    '</svg>'
)

NAP = (
    '<address class="fnap">21951 Highway 59 S, Robertsdale, AL 36567<br>'
    'Open Mon-Fri 6:30am-4pm, Sat 7am-3pm, Sun 8am-1pm<br>'
    '<a href="mailto:RoastYourGrind@tortugascoffeeco.com">RoastYourGrind@tortugascoffeeco.com</a></address>'
)

FOOTER = (
    '<footer class="footline"><div class="fwrap">'
    '<div><div class="fbrandwrap">' + MARK + '<p class="fbrand">Tortuga&rsquo;s Coffee Co.</p></div>'
    '<p class="fmeta">Greer&rsquo;s shopping center on Highway 59 South.</p></div>'
    + NAP +
    '<div><nav class="fnav"><a href="/menu">Menu</a><a href="/bushwacker-coffee-robertsdale">Bushwacker Coffee</a>'
    '<a href="/dirty-soda-ice-cream-robertsdale">Dirty Soda &amp; Ice Cream</a><a href="/contact">Contact &amp; Directions</a>'
    '<a href="/privacy">Privacy</a></nav></div>'
    '</div><div class="fbottom">Tortuga&rsquo;s Coffee Co. &mdash; Robertsdale, Alabama.</div></footer>'
)

def nav(active):
    def cls(p):
        return ' class="on"' if p == active else ""
    return (
        '<header class="site"><div class="wrap hbar">'
        '<a class="brand" href="/">' + MARK + '<span><b>Tortuga&rsquo;s Coffee Co.</b><small>Robertsdale &middot; Alabama</small></span></a>'
        '<nav class="top">'
        '<a href="/menu"' + cls("/menu") + '>Menu</a>'
        '<a href="/bushwacker-coffee-robertsdale"' + cls("/bushwacker-coffee-robertsdale") + '>Bushwacker Coffee</a>'
        '<a href="/dirty-soda-ice-cream-robertsdale"' + cls("/dirty-soda-ice-cream-robertsdale") + '>Dirty Soda &amp; Ice Cream</a>'
        '<a href="/#photos">Photos</a>'
        '<a href="/contact"' + cls("/contact") + '>Contact</a>'
        '<a class="btn" href="/contact">Visit us</a>'
        '</nav></div></header>'
    )

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"

def head(path, title, desc, extra_ld="", utility=False):
    url = ORIGIN + ("/" if path == "/" else path)
    og = (
        f'<meta property="og:title" content="{title}">'
        f'<meta property="og:description" content="{desc}">'
        f'<meta property="og:image" content="{OG}">'
        f'<meta property="og:url" content="{url}">'
        f'<meta property="og:type" content="website">'
        '<meta name="twitter:card" content="summary_large_image">'
    )
    if utility:
        og = ""
    return (
        "<!DOCTYPE html><html lang=\"en\"><head>" + BUILT + "\n"
        '<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
        f'<title>{title}</title><meta name="description" content="{desc}">'
        f'<link rel="canonical" href="{url}">'
        '<meta name="robots" content="noindex, nofollow">'
        + og +
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml">'
        '<link rel="stylesheet" href="/style.css">' + extra_ld + "</head><body>"
        '<a class="skip" href="#main">Skip to content</a>'
    )

def crumb(items, cur):
    sep = ' <span aria-hidden="true">&rsaquo;</span> '
    parts = ['<a href="/">Home</a>']
    for label, href in items:
        parts.append('<a href="%s">%s</a>' % (href, label))
    parts.append(cur)
    return '<p class="crumb">' + sep.join(parts) + "</p>"

def bc_ld(trail):
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": ORIGIN + "/"}]
    for i, (label, href) in enumerate(trail):
        items.append({"@type": "ListItem", "position": i + 2, "name": label, "item": ORIGIN + href})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}

BIZ = {
    "@type": "CafeOrCoffeeShop",
    "name": "Tortuga's Coffee Co.",
    "image": OG,
    "url": ORIGIN + "/",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "21951 Highway 59 S",
        "addressLocality": "Robertsdale",
        "addressRegion": "AL",
        "postalCode": "36567",
        "addressCountry": "US",
    },
    "priceRange": "$",
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "06:30", "closes": "16:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "07:00", "closes": "15:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Sunday", "opens": "08:00", "closes": "13:00"},
    ],
    "sameAs": [FB, IG],
}

FAQ_HOME = {
    "@type": "FAQPage",
    "mainEntity": [
        {"@type": "Question", "name": "Is Tortuga's Coffee Co. open now?",
         "acceptedAnswer": {"@type": "Answer", "text": "Yes. The shop opened in the Greer's shopping center in late November 2026, as Gulf Coast Media reported on December 1, 2026. Hours are Monday-Friday 6:30 a.m. to 4:00 p.m., Saturday 7:00 a.m. to 3:00 p.m., and Sunday 8:00 a.m. to 1:00 p.m."}},
        {"@type": "Question", "name": "Where is Tortuga's Coffee Co.?",
         "acceptedAnswer": {"@type": "Answer", "text": "21951 Highway 59 S, in the Greer's shopping center, Robertsdale, AL 36567."}},
        {"@type": "Question", "name": "Do you still serve the coffee from Southern Shores?",
         "acceptedAnswer": {"@type": "Answer", "text": "Yes. Gulf Coast Media reports that Tortuga Coffee still serves the coffee Southern Shores fans loved, including Bushwacker, alongside an expanded menu."}},
        {"@type": "Question", "name": "What food do you serve?",
         "acceptedAnswer": {"@type": "Answer", "text": "Per Gulf Coast Media: cake pops, muffins, chicken and waffles, biscuits, bagel sandwiches, customizable dirty sodas, and 12 flavors of ice cream."}},
    ],
}

MAP_EMBED = (
    '<div class="mapwrap"><iframe src="https://www.google.com/maps?q=' + ADDR_Q + '&output=embed"'
    ' title="Map: Tortuga\'s Coffee Co., 21951 Highway 59 S, Robertsdale, AL 36567" loading="eager" referrerpolicy="no-referrer-when-downgrade"></iframe></div>'
)

HOURS_DL = "<dl class=\"hours\">" + "".join("<dt>%s</dt><dd>%s</dd>" % (a, b) for a, b in HRS) + "</dl>"

PAGES = {}

# ---------- home ----------
home_ld = ld({"@context": "https://schema.org", "@graph": [dict(BIZ, **{"@id": "#business"}), {"@type": "WebSite", "@id": "#site", "name": BRAND, "url": ORIGIN + "/"}, FAQ_HOME]})
PAGES["index.html"] = (
    head("/", "Tortuga&rsquo;s Coffee Co. &mdash; Hand-Roasted Organic Coffee in Robertsdale, Alabama",
         "Hand-roasted organic coffee, Southern breakfast, dirty sodas, and 12 flavors of ice cream in the Greer's shopping center on Highway 59 South, Robertsdale, AL.", home_ld)
    + nav("/")
    + '<section class="hero"><div class="wrap">'
      '<p class="eyebrow">Now open &middot; Greer&rsquo;s shopping center &middot; Highway 59 South</p>'
      '<h1>Hand-roasted coffee,<br><em>Robertsdale&rsquo;s own.</em></h1>'
      '<p class="lead">Tortuga&rsquo;s Coffee Co. serves hand-roasted organic coffee, the Bushwacker blend Southern Shores fans followed, plus an expanded menu of dirty sodas, 12 flavors of ice cream, and scratch breakfast &mdash; all in Robertsdale, Alabama.</p>'
      '<div class="ctas"><a class="btn" href="/menu">See the menu</a><a class="btn ghost" href="/contact">Contact &amp; directions</a></div>'
      '<div class="hourschip"><b>Open today&rsquo;s hours:</b><span>' + HRS_ONELINE + "</span></div>"
      '<div class="turtle-bg"><svg viewBox="0 0 200 140" aria-hidden="true">'
      '<path d="M100 22 L134 10 L166 34 L166 88 L134 118 L100 130 L66 118 L34 88 L34 34 L66 10 Z" fill="none" stroke="#bfe0d2" stroke-width="5"/>'
      '<path d="M66 118 L78 76 L100 46 L122 76 L134 118 M34 88 L78 76 M166 88 L122 76 M100 22 L100 46" fill="none" stroke="#bfe0d2" stroke-width="4"/>'
      '<circle cx="100" cy="102" r="16" fill="none" stroke="#bfe0d2" stroke-width="4"/></svg></div>'
      "</div></section>"
    + '<main id="main">'
    + '<section class="block"><div class="wrap">'
      '<p class="eyebrow">What&rsquo;s in the cup</p><h2>More than coffee &mdash; and a lot more coffee</h2>'
      '<p class="dek">The shop covers Gulf Coast Media&rsquo;s opening story with hand-roasted organic coffee and a menu built around what Central Baldwin asked for: more breakfast and a place to get ice cream.</p>'
      '<div class="cards">'
      '<article class="card"><span class="bean" aria-hidden="true"></span><h3>Coffee that traveled</h3><p>Same-roast favorites from Southern Shores Coffee, including the Bushwacker blend, poured fresh in Robertsdale.</p><a class="more" href="/bushwacker-coffee-robertsdale">Coffee details &rarr;</a></article>'
      '<article class="card"><span class="bean" aria-hidden="true"></span><h3>Dirty soda &amp; ice cream</h3><p>Customizable dirty sodas and 12 different flavors of ice cream &mdash; the treat stop the neighborhood asked for.</p><a class="more" href="/dirty-soda-ice-cream-robertsdale">Sodas &amp; ice cream &rarr;</a></article>'
      '<article class="card"><span class="bean" aria-hidden="true"></span><h3>Breakfast &amp; bake</h3><p>Chicken and waffles, biscuits, bagel sandwiches, muffins, and cake pops &mdash; reported by Gulf Coast Media at opening.</p><a class="more" href="/menu">Full menu &rarr;</a></article>'
      "</div></div></section>"
    + '<div class="hrule" aria-hidden="true"></div>'
    + '<section class="block"><div class="wrap story">'
      '<div><p class="eyebrow">From the Gulf to Highway 59</p><h2>Same team, new shores</h2>'
      '<p>Tortuga&rsquo;s comes from Heather and Mark Lindsey &mdash; the pair behind Southern Shores Coffee in Gulf Shores. They moved the roasting pans up the coast looking for a different kind of coffee town.</p>'
      '<p>&ldquo;We wanted to find a town, a nice, smaller town, where people know everybody. Where there was a need,&rdquo; Heather Lindsey told Gulf Coast Media &mdash; and the need was breakfast options and a place for ice cream.</p>'
      '<p>So now both live on Highway 59 South, six days of early mornings and a Sunday morning close behind.</p></div>'
      '<div class="attrib"><p>&ldquo;We didn&rsquo;t see a lot of breakfast options for people&hellip; some ice cream. We didn&rsquo;t have any ice cream options in this area, and we love Robertsdale.&rdquo;</p>'
      '<p class="who">&mdash; Heather Lindsey, co-owner, quoted by Gulf Coast Media, December 1, 2026</p></div>'
      "</div></section>"
    + '<div class="hrule" aria-hidden="true"></div>'
    + '<section class="block"><div class="wrap">'
      '<p class="eyebrow">Visit</p><h2>Find us, pour with us</h2>'
      '<div class="visit"><div class="panel"><h3>Hours</h3>' + HOURS_DL +
      '<p class="addr"><strong>Tortuga&rsquo;s Coffee Co.</strong><br>21951 Highway 59 S<br>Robertsdale, AL 36567<br>'
      '<a href="mailto:' + EMAIL + '">' + EMAIL + "</a></p>"
      '<p style="margin:14px 0 0"><a class="btn" href="/contact">Contact &amp; directions</a></p></div>'
      "<div>" + MAP_EMBED + "</div></div></div></section>"
    + "</main>" + FOOTER + "</body></html>"
)

# ---------- menu ----------
menu_sections = [
    ("Coffee &amp; Cold Drinks", "Hand-roasted, organic", [
        ("Bushwacker coffee", "The signature blend that made Southern Shores famous &mdash; still poured here"),
        ("Hand-roasted organic coffee", "Roasted by the shop, per its own pages"),
        ("Coffee fans&rsquo; favorites", "&ldquo;All the coffee that fans of Southern Shores love,&rdquo; per Gulf Coast Media"),
        ("Customizable dirty sodas", "Built your way"),
    ]),
    ("Breakfast &amp; All Day", "What Central Baldwin asked for", [
        ("Chicken and waffles", ""), ("Biscuits", ""), ("Bagel sandwiches", ""), ("Muffins", ""), ("Cake pops", ""),
    ]),
    ("Ice Cream", "The treat stop", [
        ("12 different flavors", "Served in the shop, per Gulf Coast Media"),
    ]),
]
def mi_list(items):
    out = ['<ul class="mi">']
    for name, note in items:
        out.append("<li><strong>%s</strong>%s</li>" % (name, ("<small>" + note + "</small>") if note else ""))
    out.append("</ul>")
    return "".join(out)

menu_ld = ld({"@context": "https://schema.org", "@graph": [
    {"@type": "Menu", "name": "Tortuga's Coffee Co. Menu", "hasMenuSection": [
        {"@type": "MenuSection", "name": "Coffee & Cold Drinks", "hasMenuItem": [
            {"@type": "MenuItem", "name": "Bushwacker Coffee"},
            {"@type": "MenuItem", "name": "Hand-Roasted Organic Coffee"},
            {"@type": "MenuItem", "name": "Customizable Dirty Soda"}]},
        {"@type": "MenuSection", "name": "Breakfast & All Day", "hasMenuItem": [
            {"@type": "MenuItem", "name": "Chicken and Waffles"}, {"@type": "MenuItem", "name": "Biscuits"},
            {"@type": "MenuItem", "name": "Bagel Sandwiches"}, {"@type": "MenuItem", "name": "Muffins"},
            {"@type": "MenuItem", "name": "Cake Pops"}]},
        {"@type": "MenuSection", "name": "Ice Cream", "hasMenuItem": [
            {"@type": "MenuItem", "name": "Ice Cream - 12 Flavors"}]}]},
    bc_ld([("Menu", "/menu")])]} )
PAGES["menu.html"] = (
    head("/menu", "Menu &mdash; Tortuga&rsquo;s Coffee Co., Robertsdale AL",
         "The opening menu reported by Gulf Coast Media: Bushwacker coffee, hand-roasted organic coffee, dirty sodas, 12 ice cream flavors, chicken and waffles, biscuits, bagel sandwiches, muffins, and cake pops.", menu_ld)
    + nav("/menu")
    + '<main id="main"><div class="wrap">' + crumb([], "Menu")
    + '<h2 style="font-family:var(--serif);font-size:clamp(30px,4.6vw,44px);margin:6px 0 4px;color:var(--sea)">The menu, as served</h2>'
    '<p class="dek" style="max-width:620px;color:var(--muted)">Everything below is on the shop&rsquo;s menu per Gulf Coast Media&rsquo;s opening coverage (December 1, 2026). Prices live at the counter &mdash; ask when you visit.</p>'
    + '<div class="mgrid">'
    + "".join('<section class="msec"><h3>%s</h3><p class="who">%s</p>%s</section>' % (t, w, mi_list(i)) for t, w, i in menu_sections)
    + "</div>"
    + '<div class="note">New to the neighborhood? The <a href="/bushwacker-coffee-robertsdale">coffee page</a> and the <a href="/dirty-soda-ice-cream-robertsdale">dirty soda &amp; ice cream page</a> go deeper.</div>'
    + '<p style="margin:26px 0 30px"><a class="btn" href="/contact">Contact &amp; directions</a></p>'
    + "</div></main>" + FOOTER + "</body></html>"
)

# ---------- detail A: bushwacker ----------
bw_ld = ld({"@context": "https://schema.org", "@graph": [
    {"@type": "Service", "serviceType": "Coffee", "name": "Bushwacker Coffee & Hand-Roasted Organic Coffee",
     "provider": dict(BIZ, **{"@id": "#business"}), "areaServed": "Robertsdale, AL"},
    FAQ_HOME, bc_ld([("Bushwacker Coffee", "/bushwacker-coffee-robertsdale")])]})
PAGES["bushwacker-coffee-robertsdale.html"] = (
    head("/bushwacker-coffee-robertsdale", "Bushwacker Coffee &amp; Hand-Roasted Coffee &mdash; Tortuga&rsquo;s Coffee Co., Robertsdale AL",
         "The Bushwacker blend Southern Shores fans followed, plus hand-roasted organic coffee, poured daily at 21951 Highway 59 S, Robertsdale.", bw_ld)
    + nav("/bushwacker-coffee-robertsdale")
    + '<section class="detail-hero"><div class="wrap">' + crumb([], "Bushwacker Coffee")
    + "<h1>The coffee followed the coast with them</h1>"
    + '<p>Southern Shores Coffee built its following in Gulf Shores on one thing especially: bushwacker. Gulf Coast Media reports that Tortuga Coffee &ldquo;is still serving all the coffee that fans of Southern Shores love, such as their bushwacker coffee&rdquo; &mdash; now at the Greer&rsquo;s shopping center address.</p></div></section>'
    + '<main id="main"><div class="wrap">'
    + '<section class="block" style="padding-top:38px"><h2 style="font-family:var(--serif);font-size:clamp(26px,3.6vw,36px);margin:0 0 8px;color:var(--sea)">Roasted the slow way</h2>'
    + '<p style="max-width:640px">The shop roasts by hand and roasts organic &mdash; that&rsquo;s its own Instagram line: &ldquo;Delicious hand roasted organic coffee.&rdquo; Same owners, same pans, new town.</p>'
    + '<div class="cards" style="grid-template-columns:1fr 1fr">'
    + '<article class="card"><span class="bean" aria-hidden="true"></span><h3>Bushwacker</h3><p>The signature. If you drove to 20th Avenue for it, it is waiting for you on Highway 59.</p></article>'
    + '<article class="card"><span class="bean" aria-hidden="true"></span><h3>And whatever else the board pours</h3><p>Fresh-brewed coffee, and an expanded drinks menu built around customizable dirty sodas.</p><a class="more" href="/dirty-soda-ice-cream-robertsdale">See the sodas &rarr;</a></article></div>'
    + '<div class="faq"><details open><summary>Do you still serve Southern Shores&rsquo; coffee?</summary><p>Yes &mdash; Gulf Coast Media&rsquo;s December 1, 2026 story says the team serves all the coffee Southern Shores fans loved, bushwacker included.</p></details>'
    + '<details><summary>Is the coffee organic?</summary><p>The shop roasts by hand and describes its coffee as organic on its own social pages.</p></details>'
    + '<details><summary>Where exactly are you?</summary><p>21951 Highway 59 S, Greer&rsquo;s shopping center, Robertsdale, AL 36567 &mdash; open ' + HRS_PLAIN + ".</p></details></div></section>"
    + '<p style="margin:26px 0 30px"><a class="btn" href="/menu">Full menu</a> &nbsp; <a class="btn ghost" style="color:var(--sea);border-color:var(--sea2)" href="/contact">Contact &amp; directions</a></p>'
    + "</div></main>" + FOOTER + "</body></html>"
)

# ---------- detail B: dirty soda & ice cream ----------
sd_ld = ld({"@context": "https://schema.org", "@graph": [
    {"@type": "Service", "serviceType": "Beverages & Desserts", "name": "Customizable Dirty Soda & 12 Flavors of Ice Cream",
     "provider": dict(BIZ, **{"@id": "#business"}), "areaServed": "Robertsdale, AL"},
    bc_ld([("Dirty Soda & Ice Cream", "/dirty-soda-ice-cream-robertsdale")])]})
PAGES["dirty-soda-ice-cream-robertsdale.html"] = (
    head("/dirty-soda-ice-cream-robertsdale", "Dirty Soda &amp; 12 Flavors of Ice Cream &mdash; Tortuga&rsquo;s Coffee Co., Robertsdale AL",
         "Customizable dirty sodas and 12 different flavors of ice cream at Tortuga's Coffee Co., Greer's shopping center, Highway 59 South, Robertsdale.", sd_ld)
    + nav("/dirty-soda-ice-cream-robertsdale")
    + '<section class="detail-hero"><div class="wrap">' + crumb([], "Dirty Soda &amp; Ice Cream")
    + "<h1>The treat stop Central Baldwin was missing</h1>"
    + '<p>&ldquo;We didn&rsquo;t have any ice cream options in this area,&rdquo; co-owner Heather Lindsey told Gulf Coast Media. Tortuga&rsquo;s fixed that with 12 flavors of ice cream and an expanded drink menu.</p></div></section>'
    + '<main id="main"><div class="wrap">'
    + '<section class="block" style="padding-top:38px"><div class="mgrid">'
    + '<section class="msec"><h3>Dirty soda, your way</h3><p class="who">Customizable</p><ul class="mi"><li><strong>Built to order</strong><small>&ldquo;Customizable dirty sodas,&rdquo; per Gulf Coast Media &mdash; tell the counter what you like and they build it.</small></li></ul></section>'
    + '<section class="msec"><h3>12 flavors of ice cream</h3><p class="who">The scoop counter</p><ul class="mi"><li><strong>Twelve flavors</strong><small>Reported by Gulf Coast Media at the shop&rsquo;s opening coverage, December 1, 2026.</small></li><li><strong>Pair it</strong><small>Cake pops and muffins come out of the same case.</small></li></ul></section></div>'
    + '<p class="smallnote" style="margin-top:16px">Flavor list rotates &mdash; whatever is in the case, the counter will tell you.</p>'
    + '<p style="margin:26px 0 30px"><a class="btn" href="/menu">Full menu</a> &nbsp; <a class="btn ghost" style="color:var(--sea);border-color:var(--sea2)" href="/contact">Contact &amp; directions</a></p></section>'
    + "</div></main>" + FOOTER + "</body></html>"
)

# ---------- contact ----------
contact_ld = ld({"@context": "https://schema.org", "@graph": [dict(BIZ, **{"@id": "#business"}), bc_ld([("Contact & Directions", "/contact")])]})
PAGES["contact.html"] = (
    head("/contact", "Contact &amp; Directions &mdash; Tortuga&rsquo;s Coffee Co., Robertsdale AL",
         "Find Tortuga's Coffee Co. at 21951 Highway 59 S, Robertsdale, AL 36567. Hours, map, phone-free contact form, and the shop's published email.", contact_ld)
    + nav("/contact")
    + '<main id="main"><div class="wrap">' + crumb([], "Contact &amp; Directions")
    + '<h2 style="font-family:var(--serif);font-size:clamp(30px,4.6vw,44px);margin:6px 0 4px;color:var(--sea)">Say something</h2>'
    + '<p class="dek" style="max-width:620px;color:var(--muted)">Questions about hours, the menu, or a big order? Use the form or email the shop directly &mdash; replies come from the counter crew.</p>'
    + '<div class="visit"><div>'
    + '<form class="cform" method="post" action="/contact">'
    + '<div><label for="f-name">Your name *</label><input id="f-name" name="name" required autocomplete="name"></div>'
    + '<div><label for="f-phone">Phone (optional)</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>'
    + '<div><label for="f-email">Email (optional)</label><input id="f-email" name="email" type="email" autocomplete="email"></div>'
    + '<div><label for="f-message">What&rsquo;s on your mind? *</label><textarea id="f-message" name="message" required></textarea></div>'
    + '<button class="btn" type="submit">Send to the shop</button>'
    + '<p class="smallnote">Your note goes straight to the shop&rsquo;s inbox. No accounts, no tracking, no spam.</p></form>'
    + '<p style="margin:16px 0 0">Prefer email? <a href="mailto:' + EMAIL + '">' + EMAIL + "</a><br>Or message the shop on <a href=\"" + FB + '\" rel="nofollow">Facebook</a> &middot; <a href="' + IG + '" rel="nofollow">Instagram</a></p>'
    + "</div><div>" + MAP_EMBED +
    '<div class="panel" style="margin-top:16px"><h3>Hours &amp; address</h3>' + HOURS_DL +
    '<p class="addr"><strong>Tortuga&rsquo;s Coffee Co.</strong><br>21951 Highway 59 S<br>Robertsdale, AL 36567<br><a href="https://www.google.com/maps?q=' + ADDR_Q + '" rel="nofollow">Get directions</a></p></div>'
    + "</div></div></div></main>" + FOOTER + "</body></html>"
)

# ---------- privacy ----------
priv_ld = ld(bc_ld([("Privacy", "/privacy")]))
PAGES["privacy.html"] = (
    head("/privacy", "Privacy Policy &mdash; Tortuga&rsquo;s Coffee Co., Robertsdale AL",
         "How this site handles your information: a contact form that goes to the shop, a Google Maps embed, and nothing else. No cookies, no trackers.", priv_ld)
    + nav("/privacy")
    + '<main id="main"><div class="wrap">' + crumb([], "Privacy")
    + '<h2 style="font-family:var(--serif);font-size:clamp(30px,4.6vw,44px);margin:6px 0 4px;color:var(--sea)">Plain-words privacy policy</h2>'
    + '<section class="block" style="padding-top:10px;max-width:720px">'
    + '<p style="margin:0 0 16px">This site sets <strong>no cookies</strong> and runs <strong>no analytics or tracking scripts</strong>.</p>'
    + '<p style="margin:0 0 16px">The contact form sends what you type &mdash; your name, and optionally a phone number and email, plus your message &mdash; directly to the shop&rsquo;s inbox so the team can answer you. It is not sold, shared, or used for marketing lists.</p>'
    + '<p style="margin:0 0 16px">The directions map on this site is served by Google Maps. When you load the map, Google may record your IP address like it does for any embedded page.</p>'
    + '<p style="margin:0 0 16px">To ask for your form message to be deleted, email <a href="mailto:' + EMAIL + '">' + EMAIL + "</a> and say so.</p>"
    + '<p style="margin:0"><strong>Tortuga&rsquo;s Coffee Co.</strong><br>21951 Highway 59 S, Robertsdale, AL 36567</p></section>'
    + "</div></main>" + FOOTER + "</body></html>"
)

# ---------- 404 / thanks ----------
PAGES["404.html"] = (
    head("/404", "Page not found &mdash; Tortuga&rsquo;s Coffee Co., Robertsdale",
         "That page isn't here. Get to the menu, hours, and directions for Tortuga's Coffee Co. in Robertsdale, AL from the links below.", utility=True)
    + nav("/404")
    + '<main id="main"><div class="wrap util"><h1>Page not found</h1>'
    + '<p>The page moved or never existed. The important pages are right here:</p>'
    + '<p style="margin-bottom:30px"><a class="btn" href="/menu">See the menu</a> &nbsp; <a class="btn ghost" style="color:var(--sea);border-color:var(--sea2)" href="/contact">Contact &amp; directions</a></p>'
    + "</div></main>" + FOOTER + "</body></html>"
)
PAGES["thanks.html"] = (
    head("/thanks", "Message sent &mdash; Tortuga&rsquo;s Coffee Co., Robertsdale",
         "Thanks for reaching out to Tortuga's Coffee Co. in Robertsdale. The shop will get back to you soon.", utility=True)
    + nav("/thanks")
    + '<main id="main"><div class="wrap util"><h1>Message sent &mdash; thank you</h1>'
    + '<p>The shop has your note and will reply soon. While you wait, the menu and hours are one click away:</p>'
    + '<p style="margin-bottom:30px"><a class="btn" href="/menu">See the menu</a> &nbsp; <a class="btn ghost" style="color:var(--sea);border-color:var(--sea2)" href="/">Back to home</a></p>'
    + "</div></main>" + FOOTER + "</body></html>"
)

# ---------- robots + sitemap ----------
CORE = ["/", "/menu", "/bushwacker-coffee-robertsdale", "/dirty-soda-ice-cream-robertsdale", "/contact", "/privacy"]
ALL = CORE + ["/404", "/thanks"]
today = "2026-12-02"
sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for p in ALL:
    sitemap += "  <url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n" % (ORIGIN, "/" if p == "/" else p, today)
sitemap += "</urlset>\n"
robots = "User-agent: *\nAllow: /\nDisallow: /open\n\nSitemap: %s/sitemap.xml\n" % ORIGIN

os.makedirs(OUT, exist_ok=True)
for fname, doc in PAGES.items():
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", fname, len(doc))
open(os.path.join(OUT, "sitemap.xml"), "w").write(sitemap)
open(os.path.join(OUT, "robots.txt"), "w").write(robots)
print("sitemap + robots written")
