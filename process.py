#!/usr/bin/env python3
"""Safely post-process the exported Satin Groups page.

This script deliberately avoids the old global DOM monkey-patch, polling loop,
fabricated six-location directory, sample phone numbers, and sample reviews.
Run it from the repository root: python process.py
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
</style>
"""

RUNTIME_FIX = f"""
<script id="satin-runtime-fixes">
(() => {{
  const EMAIL = "{EMAIL}";
  const MAPS = "{MAPS_URL}";
  const HEADLINE = "{HEADLINE}";
  const fixText = node => {{
    node.nodeValue = node.nodeValue
      .replaceAll("satincosmetics.Get in Touch@gmail.com", EMAIL)
      .replaceAll("satincosmetics.contact@gmail.com", EMAIL)
      .replaceAll("Get in Touch Us", "Get in Touch");
  }};
  const patch = root => {{
    if (!root) return;
    if (root.nodeType === Node.TEXT_NODE) return fixText(root);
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
    let node; while ((node = walker.nextNode())) fixText(node);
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

    # Remove the legacy 17 KB eval(atob(...)) rebranding hack and 1-second DOM poll.
    html = re.sub(r"<script>eval\\(atob\\('[\\s\\S]*?'\\)\\);\\s*</script>", "", html, flags=re.I)
    html = re.sub(
        r"<script>\\s*document\\.addEventListener\\('DOMContentLoaded'.*?"
        r"setInterval\\(.*?Get it for FREE.*?</script>",
        "",
        html,
        flags=re.I | re.S,
    )
    html = re.sub(r'<script async src="https://events\\.\\.com/script\\?v=2"[^>]*></script>', "", html, flags=re.I)

    html = html.replace("satincosmetics.contact@gmail.com", EMAIL)
    html = html.replace("satincosmetics.Get in Touch@gmail.com", EMAIL)
    html = html.replace("Shop No 50, Arihant Market, Ostwal Empire", "Harmony Plaza")
    html = html.replace("Tarapur Road, Boisar West, 401501", "Tarapur Road, opposite SBI Bank, Boisar West, Palghar, Maharashtra 401501")
    html = html.replace("Get in Touch Us", "Get in Touch")
    html = html.replace("Our Divisions Us", "Our Divisions")
    html = html.replace("6 Convenient Locations", "Visit Our Boisar Branch")
    html = html.replace("Therapy*", "Division*").replace('name="Therapy"', 'name="Division"')
    html = html.replace("Skin Consultation", "General Enquiry")
    html = html.replace("I agree to allow the Group to Get in Touch me regarding my Get in Touch.", "I agree that Satin Groups may contact me about this enquiry.")
    html = re.sub(r'href="mailto:[^"]+"', f'href="mailto:{EMAIL}"', html, flags=re.I)
    html = re.sub(r'href="https://www\\.google\\.com/maps[^"]*"', f'href="{MAPS_URL}"', html, flags=re.I)

    # Preserve the hero's high-priority image and keep the small header wordmark eager.
    def lazy_image(match):
        tag = match.group(0)
        if re.search(r'fetchpriority=["\\\']high["\\\']', tag, re.I) or re.search(r'width=["\\\']?136\\b', tag, re.I):
            return tag
        if re.search(r'\\bloading=', tag, re.I):
            return tag
        return re.sub(r'^<img\\b', '<img loading="lazy"', tag, count=1, flags=re.I)
    html = re.sub(r'<img\\b[^>]*>', lazy_image, html, flags=re.I)

    if 'rel="preconnect" href="https://framerusercontent.com"' not in html:
        html = html.replace("</head>", '<link rel="preconnect" href="https://framerusercontent.com" crossorigin>\\n</head>')
    if 'id="satin-site-fixes"' not in html:
        html = html.replace("</head>", SITE_CSS + "\\n</head>")
    html = re.sub(r'<section id="satin-locations-section"[^>]*>.*?</section>', LOCATION_SECTION, html, flags=re.I | re.S)
    if 'id="satin-locations-section"' not in html:
        html = html.replace("</body>", LOCATION_SECTION + "\\n</body>")
    if 'id="satin-runtime-fixes"' not in html:
        html = html.replace("</body>", RUNTIME_FIX + "\\n</body>")

    path.write_text(html, encoding="utf-8")
    print(f"Updated {path}: Satin Groups copy, contact, branch details, and loading hints.")

if __name__ == "__main__":
    process_html()
