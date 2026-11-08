#!/usr/bin/env python3
"""Safely post-process the exported Satin Groups page.

This deliberately avoids the old DOM monkey-patch, polling loop, fake branch
directory, sample phone numbers, and made-up testimonials.

Run from the repository root: python process.py
"""
from pathlib import Path
import re

EMAIL = "cosmetics@satingroups.com"
HEADLINE = "Satin Groups: Cosmetics, Beauty, Fashion & Salon"
MAPS_URL = (
    "https://www.google.com/maps/search/?api=1&query="
    "Satin+Cosmetics%2C+Harmony+Plaza%2C+Tarapur+Road%2C+opposite+SBI+Bank%2C+"
    "Boisar+West%2C+Palghar%2C+Maharashtra+401501"
)
ADDRESS = (
    "Harmony Plaza, Tarapur Road, opposite SBI Bank, Boisar West, "
    "Palghar, Maharashtra 401501"
)

LOCATION_SECTION = f"""
<section id="satin-locations-section" aria-labelledby="satin-locations-title">
  <h2 id="satin-locations-title">Satin Groups</h2>
  <div class="satin-divisions">
    <article class="satin-division"><h3>Satin Cosmetics</h3><p>Discover curated beauty essentials, everyday favourites and trending cosmetics. Ask our team about products available in-store or by request.</p></article>
    <article class="satin-division"><h3>Satin Beauty &amp; Fashion Academy</h3><p>Professional beauty and fashion learning. Contact us for current course and enrolment information.</p></article>
    <article class="satin-division"><h3>Satin Salon</h3><p>Beauty and salon services. Contact our team for service details and appointments.</p></article>
  </div>
  <div class="satin-location" style="max-width:900px;margin:42px auto 0;padding:30px;border:1px solid #444;border-radius:14px;background:#111;text-align:left">
    <p style="font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#aaa;margin:0 0 10px">Boisar Branch</p>
    <h3 style="font-size:24px;color:#c0c0c0;margin:0 0 12px">Harmony Plaza</h3>
    <p style="font-size:15px;color:#ddd;line-height:1.7;margin:0 0 18px">{ADDRESS}</p>
    <a href="{MAPS_URL}" target="_blank" rel="noopener noreferrer" style="color:#c0c0c0;text-decoration:underline">Open Satin Cosmetics in Google Maps ↗</a>
  </div>
</section>
"""

SITE_CSS = """
<style id="satin-site-fixes">
  [data--name="Our Divisions"],[data--name="Service"],[data--name="Approach"],
  [data--name="Bento"],[data--name="Support"],[data--name="Testimonials"],
  [data--name="Blog"],[data--name="FAQs"],[data--name="Team"] {
    display:none !important;
  }
  #satin-locations-section{padding:90px 24px;background:#0a0a0a;color:#f2f2f2;text-align:center}
  #satin-locations-section h2{font-size:clamp(30px,4vw,46px);letter-spacing:-.03em;margin:0 0 42px;color:#c0c0c0}
  #satin-locations-section .satin-divisions{gap:20px}
  #satin-locations-section .satin-division{border-color:#3d3d3d;background:#111}
  #satin-locations-section .satin-location a{font-size:14px}
  /* Render Framer's above-the-fold copy immediately, without waiting for entrance hydration. */
  #main [data--appear-id]{opacity:1!important;transform:none!important;animation:none!important}
  html{scroll-behavior:smooth}
  #contact{scroll-margin-top:84px}
  #satin-locations-section{scroll-margin-top:84px}
</style>
"""

RUNTIME_FIX = f"""
<script id="satin-runtime-fixes">
(() => {{
  const EMAIL = "{EMAIL}";
  const MAPS = "{MAPS_URL}";
  const HEADLINE = "{HEADLINE}";
  const patch = root => {{
    if (!root) return;
    if (root.nodeType === Node.TEXT_NODE) {{
      root.nodeValue = root.nodeValue.replaceAll("Get in Touch Us", "Get in Touch");
      return;
    }}
    if (root.nodeType === Node.ELEMENT_NODE) {{
      if (root.matches("h1")) root.textContent = HEADLINE;
      root.querySelectorAll("h1").forEach(el => el.textContent = HEADLINE);
      root.querySelectorAll('a[href^="mailto:"],a[data--name="Email"]').forEach(a => a.href = "mailto:" + EMAIL);
      root.querySelectorAll('a[href*="google.com/maps"]').forEach(a => a.href = MAPS);
      root.querySelectorAll("form").forEach(form => {{
        form.action = "mailto:" + EMAIL;
        form.method = "POST";
        form.enctype = "text/plain";
      }});
      root.querySelectorAll("img").forEach(img => {{
        if (!img.hasAttribute("fetchpriority") && !img.src.startsWith("data:") && img.width !== 136) img.loading = "lazy";
      }});
    }}
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    let node;
    while ((node = walker.nextNode())) {{
      node.nodeValue = node.nodeValue.replaceAll("Get in Touch Us", "Get in Touch");
    }}
  }};
  const run = () => {{
    document.title = "Satin Groups";
    patch(document.body);
    new MutationObserver(records => records.forEach(record => record.addedNodes.forEach(patch)))
      .observe(document.body, {{childList:true,subtree:true}});
  }};
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", run, {{once:true}});
  else run();
}})();
</script>
"""

def process_html(filepath: str = "index.html") -> None:
    path = Path(filepath)
    html = path.read_text(encoding="utf-8")

    # Remove the legacy encoded text-rewriter and its one-second full-page poll.
    html = re.sub(
        r"<script>\s*eval\(atob\('[\s\S]*?'\)\);\s*</script>",
        "",
        html,
        count=1,
        flags=re.I,
    )
    timer_start = re.search(
        r"<script>\s*document\.addEventListener\('DOMContentLoaded'[\s\S]*?setInterval\(",
        html,
        flags=re.I,
    )
    if timer_start:
        timer_end = html.find("</script>", timer_start.start())
        if timer_end >= 0 and "Get it for FREE" in html[timer_start.start():timer_end]:
            html = html[:timer_start.start()] + html[timer_end + len("</script>"):]

    html = re.sub(
        r'<script async src="https://events\.\.com/script\?v=2"[^>]*></script>',
        "",
        html,
        flags=re.I,
    )

    # Rebrand the server-rendered metadata before any client-side scripts execute.
    html = re.sub(r"\bDermato\b(?!-wbs)", "Satin Groups", html, flags=re.I)
    html = re.sub(r"<title\b[^>]*>[\s\S]*?</title>", "<title>Satin Groups</title>", html, count=1, flags=re.I)
    html = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="Satin Groups">', html, count=1, flags=re.I)
    html = re.sub(r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="Satin Groups">', html, count=1, flags=re.I)
    description = "Satin Groups — Satin Cosmetics, Satin Beauty & Fashion Academy, and Satin Salon."
    html = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{description}">', html, count=1, flags=re.I)
    html = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{description}">', html, count=1, flags=re.I)
    html = re.sub(r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{description}">', html, count=1, flags=re.I)
    html = re.sub(r'<link rel="canonical" href="[^"]*">', "", html, flags=re.I)
    html = re.sub(r'<meta property="og:url" content="[^"]*">', "", html, flags=re.I)

    # Remove invented template review identities and roles, even when sections are hidden.
    for fake_name in ("Sofia Hale", "Olivia Chen", "Priya Mehta", "Daniel Brooks"):
        html = html.replace(fake_name, "Customer")
    for fake_role in ("Actress", "Creative Director", "Product Manager", "Entrepreneur"):
        html = html.replace(fake_role, "Customer feedback")
    for fake_quote in (
        "The doctors really listened to my concerns and explained every step.",
        "I was nervous about aesthetic treatments, but the results look completely natural.",
        "Professional, clean clinic with advanced technology. The laser treatment was comfortable, and the results.",
    ):
        html = html.replace(fake_quote, "Customer feedback will be added when genuine reviews are available.")

    html = html.replace("satincosmetics.contact@gmail.com", EMAIL)
    html = html.replace("satincosmetics.Get in Touch@gmail.com", EMAIL)
    html = html.replace("Shop No 50, Arihant Market, Ostwal Empire", "Harmony Plaza")
    html = html.replace(
        "Tarapur Road, Boisar West, 401501",
        "Tarapur Road, opposite SBI Bank, Boisar West, Palghar, Maharashtra 401501",
    )
    # Keep navigation on this single-page export rather than sending users to missing Framer routes.
    html = re.sub(
        r'href="\./(?:Our Divisions|service(?:/[^"]*)?|#service|blog(?:/[^"]*)?)"',
        'href="#satin-locations-section"',
        html,
        flags=re.I,
    )
    html = re.sub(r'href="\./(?:Get in Touch)"', 'href="#contact"', html, flags=re.I)
    html = re.sub(r'href="\./(?:404|legal-pages/privacy-policy)"', 'href="#contact"', html, flags=re.I)
    html = html.replace(
        '<section class="-nb6602" data--name="Get in Touch">',
        '<section id="contact" class="-nb6602" data--name="Get in Touch">',
    )
    # Remove unsupported clinic-template metrics and replace them with Satin division copy.
    for old, new in (
        ("Since 2016", "Satin Groups"),
        (">10+</h3>", ">3</h3>"),
        ("Years of medical excellence", "Satin divisions"),
        ("2,000+ Procedures", "Three group divisions"),
        ("50+ Locations", "Boisar branch"),
        (">99%</div>", ">3</div>"),
        ("2k+ Global trusted customers", "Cosmetics · Academy · Salon"),
        (">5.0</p>", ">Satin</p>"),
        ("A highly skilled and certified expert team", "Teams across Satin divisions"),
        ("24/7 consultation support available", "Contact our team for information"),
        ("We believe good skin starts with understanding. Every service begins with a detailed consultation, a long-term plan, and science-backed care.", "Satin Groups brings cosmetics, beauty education and salon services together."),
        ("Expert Care for Every Skin Journey", "Beauty, Fashion & Salon"),
        ("Transform your skin with us", "Discover Satin Groups"),
        ("Book Appointment", "Get in Touch"),
        ("Book an Session", "Contact our team"),
        ("Expert consultation at no cost", "Contact our team for enquiries"),
        ("Skin analysis", "Beauty information"),
    ):
        html = html.replace(old, new)

    html = html.replace(">medical</div>", ">beauty</div>")
    html = html.replace("Medical Beauty & Fashion", "Beauty & Fashion")
    html = html.replace(
        "During your consultation, our Stylist evaluates your skin concerns, goals, and medical history to recommend the most suitable service.",
        "Tell us what you need and our team will direct your enquiry to the right Satin division.",
    )
    html = html.replace("Get in Touch Us", "Get in Touch")
    html = html.replace("Our Divisions Us", "Our Divisions")
    html = html.replace("6 Convenient Locations", "Visit Our Boisar Branch")
    html = html.replace("Therapy*", "Division*").replace('name="Therapy"', 'name="Division"')
    html = html.replace("Skin Consultation", "General Enquiry")
    html = html.replace(
        "I agree to allow the Group to Get in Touch me regarding my Get in Touch.",
        "I agree that Satin Groups may contact me about this enquiry.",
    )
    html = re.sub(r'href="mailto:[^"]+"', f'href="mailto:{EMAIL}"', html, flags=re.I)
    html = re.sub(
        r'href="https://www\.google\.com/maps[^"]*"',
        f'href="{MAPS_URL}"',
        html,
        flags=re.I,
    )

    # Keep the hero image eager/high priority; defer non-critical images.
    def lazy_image(match: re.Match[str]) -> str:
        tag = match.group(0)
        lower = tag.lower()
        if 'fetchpriority="high"' in lower or "fetchpriority='high'" in lower:
            return tag
        if re.search(r'\bwidth=["\']?136\b', tag, flags=re.I):
            return tag
        if re.search(r'\bloading=', tag, flags=re.I):
            return tag
        return re.sub(r"^<img\b", '<img loading="lazy"', tag, count=1, flags=re.I)

    html = re.sub(r"<img\b[^>]*>", lazy_image, html, flags=re.I)

    if 'rel="preconnect" href="https://framerusercontent.com"' not in html:
        html = html.replace(
            "</head>",
            '<link rel="preconnect" href="https://framerusercontent.com" crossorigin>\n</head>',
        )
    if 'id="satin-site-fixes"' not in html:
        html = html.replace("</head>", SITE_CSS + "\n</head>")

    if 'id="satin-locations-section"' in html:
        html = re.sub(
            r'<section id="satin-locations-section"[^>]*>[\s\S]*?</section>',
            lambda _: LOCATION_SECTION,
            html,
            count=1,
            flags=re.I,
        )
    else:
        html = html.replace("</body>", LOCATION_SECTION + "\n</body>")

    if 'id="satin-runtime-fixes"' not in html:
        html = html.replace("</body>", RUNTIME_FIX + "\n</body>")

    path.write_text(html, encoding="utf-8")
    print(f"Updated {path}: Satin branding, contact, branch details, and loading hints.")

if __name__ == "__main__":
    process_html()
