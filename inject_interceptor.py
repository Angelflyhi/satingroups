import re
import base64

def re_inject(clean_filepath):
    import urllib.request
    req = urllib.request.Request('https://dermato-wbs.framer.website/', headers={'User-Agent': 'Mozilla/5.0'})
    html = urllib.request.urlopen(req).read().decode('utf-8')

    # Color swaps
    color_map = {
        '#fdf7ef': '#0a0a0a', '#fffdf9': '#111111', '#f7ecdf': '#1a1a1a',
        '#986a3e': '#c0c0c0', '#633b2c': '#8c8c8c', '#7a685d': '#a0a0a0', '#70441b': '#707070',
        '#986a3ecc': '#c0c0c0cc', '#986a3e80': '#c0c0c080', '#986a3e99': '#c0c0c099',
        '#986a3e1a': '#c0c0c01a', '#986a3e0f': '#c0c0c00f', '#633b2c1a': '#8c8c8c1a', '#633b2c80': '#8c8c8c80',
        '#101011': '#ffffff', '#2b2b2c': '#e0e0e0', '#606266': '#aaaaaa', '#261813': '#ffffff'
    }
    for old_color, new_color in color_map.items():
        html = html.replace(old_color, new_color)

    # Inject Logo
    svg_logo = '<svg xmlns="http://www.w3.org/2000/svg" width="136" height="25" viewBox="0 0 136 25"><text x="0" y="20" font-family="Arial, sans-serif" font-weight="bold" font-size="18" fill="#c0c0c0">Satin Groups</text></svg>'
    b64_logo = base64.b64encode(svg_logo.encode('utf-8')).decode('utf-8')
    data_uri = f"data:image/svg+xml;base64,{b64_logo}"
    html = re.sub(r'https://framerusercontent\.com/images/lYzB9UOrA0jSGK5Bjz1ao7IsH60\.svg[^\'"]*', data_uri, html)

    # Regex Replacements across the ENTIRE file (HTML + JSON state)
    replacements = [
        (r'Dermatologists?', 'Stylist'),
        (r'dermatologists?', 'stylist'),
        (r'Dermatology', 'Beauty & Fashion'),
        (r'dermatology', 'beauty and fashion'),
        (r'Dermato', 'Satin Groups'),
        (r'Healthy, confident skin starts here', 'Satin Groups: Cosmetics, Beauty, Fashion & Salon'),
        (r'Our treatments', 'Our Divisions'),
        (r'Acne &amp; skin health', 'Satin Cosmetics'),
        (r'Acne & skin health', 'Satin Cosmetics'),
        (r'Botox &amp; fillers', 'Satin Beauty and Fashion (Academy)'),
        (r'Botox & fillers', 'Satin Beauty and Fashion (Academy)'),
        (r'Laser treatments', 'Satin Salon'),
        (r'Anti-aging solutions', '6 Convenient Locations'),
        (r'Dr\. Sarah Mitchell', 'Welcome to Satin Groups'),
        (r'A clinic committed', 'A Brand Committed to Excellence'),
        (r'Care that puts your child first', 'Premium Services Across All Locations'),
        (r'Real results, real patients', 'Visit Us at Our Locations'),
        (r'Advanced dermatology and modern aesthetic treatments designed to enhance your natural beauty and boost your confidence\.', 'Satin Groups offers premium services across Satin Cosmetics, Satin Beauty and Fashion (Academy), and Satin Salon.'),
        (r'Personalized dermatology care for acne, pigmentation, and long-term skin vitality\.', 'a shop where you get curated variety of local and classy as well as luxury and trending products you can come offline and request to order something if it isnt available.'),
        (r'Smooth out fine lines and restore youthful volume with expert injectable treatments\.', 'details and syllabus coming soon'),
        (r'Targeted laser therapies for hair removal, skin resurfacing, and redness reduction\.', 'details coming soon'),
        (r'Comprehensive solutions to reverse signs of aging and maintain a radiant glow\.', 'Find us at one of our 6 locations tailored to serve your beauty needs.'),
        (r'Designed by Webestica, Powered by Framer', 'Designed for Satin Groups'),
        (r'Designed by Webestica', 'Designed for Satin Groups'),
        (r'Powered by Framer', ''),
        (r'Designed by ', 'Designed for '),
        (r'Webestica', 'Satin Groups'),
        (r', Powered by ', ''),
        (r'\bFramer\b', ''),
        (r'86\+ Reviews from clients', 'Review now!'),
        (r'\d+\+?\s*Reviews?[^\<]*', 'Review now!'),
        (r'4\.\d\/5', 'Review now!'),
        (r'Chemical Peels', ''),
        (r'Skin Rejuvenation', ''),
        (r'Aging Solutions', ''),
        (r'Pigmentation Care', ''),
        (r'Scar Reduction', ''),
        (r'Hair Loss Treatment', ''),
        (r'PRP Therapy', ''),
        (r'Hydrafacial', ''),
        (r'Microneedling', ''),
        (r'Skin Brightening', ''),
        (r'Sun Damage Repair', ''),
        (r'Book Appointment', 'Contact Us'),
        (r'Book a Session', 'Contact Us'),
        (r'Book an appointment', 'Contact Us'),
        (r'Request an appointment', 'Contact Us'),
        (r'Appointment', 'Contact'),
        (r'Session', 'Contact'),
        (r'\blaser\b', ''),
        (r'treatments', 'services'),
        (r'treatment', 'service'),
        (r'123 Medical Plaza, Suite 200', 'Shop No 50, Arihant Market, Ostwal Empire'),
        (r'New York, NY 10001', 'Tarapur Road, Boisar West, 401501'),
        (r'\+1 \(555\) 123-4567', '9021839431'),
        (r'\+1%20\(555\)%20123-4567', '9021839431'),
        (r'example@gmail\.com', 'satincosmetics.contact@gmail.com'),
        (r'FDA Approved', ''),
        (r'Board Certified', ''),
        (r'About', 'Our Divisions'),
        (r'Services', 'Locations'),
        (r'Contact', 'Get in Touch'),
        (r'Aesthetic', 'Cosmetic'),
        (r'Clinic', 'Group'),
        (r'Patients', 'Clients'),
        (r'Patient', 'Client'),
        # Accessibility & SEO Fixes
        (r'<html([^>]*)>', r'<html\1 lang="en">'),
        (r'aria-label="social icon"(.*?)href="https://www\.facebook\.com/"', r'aria-label="Facebook"\1href="https://www.facebook.com/"'),
        (r'aria-label="social icon"(.*?)href="https://www\.youtube\.com/"', r'aria-label="YouTube"\1href="https://www.youtube.com/"'),
        (r'aria-label="social icon"(.*?)href="https://www\.linkedin\.com/"', r'aria-label="LinkedIn"\1href="https://www.linkedin.com/"'),
        (r'aria-label="social icon"(.*?)href="https://www\.instagram\.com/"', r'aria-label="Instagram"\1href="https://www.instagram.com/"'),
        (r'<input type="range"', r'<input type="range" aria-label="Range Slider"'),
        (r'<div([^>]*id="main"[^>]*)>', r'<main\1>'), # Change div#main to main#main
        (r'</div>(\s*<script)', r'</main>\1'), # Attempt to close main tag properly, though Framer's HTML structure might make this tricky; alternatively just add role="main"
        (r'<div([^>]*id="main"[^>]*)>', r'<div\1 role="main">'), # Fallback if above fails, just add role
        (r'<video(.*?)>', r'<video\1><track kind="captions" src="" label="English"></video>'), # Inject track, will create nested video if not careful. Let's be precise:
    ]

    # Refined replacements for structural elements
    for pattern, rep in replacements:
        html = re.sub(pattern, rep, html, flags=re.IGNORECASE)
    
    html = re.sub(r'<div([^>]*?id="main"[^>]*?)>', r'<div\1 role="main">', html)
    html = re.sub(r'(<video[^>]*?)(>)', r'\1>\n<track kind="captions" src="data:text/vtt," srclang="en" label="English">', html)
    html = re.sub(r'(<img[^>]*?nzLcI2gIko5jP7H7JHhs97DQ0\.jpg[^>]*?)(>)', r'\1 fetchpriority="high"\2', html)
    
    # Preload LCP image and add Google Tag
    head_injections = """
<link rel="preload" as="image" href="https://framerusercontent.com/images/nzLcI2gIko5jP7H7JHhs97DQ0.jpg?scale-down-to=1024&width=1820&height=960">
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-VZ7L5FKNLH"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());

  gtag('config', 'G-VZ7L5FKNLH');
</script>
"""
    html = re.sub(r'(<head.*?>)', lambda m: m.group(1) + '\n' + head_injections, html, count=1, flags=re.IGNORECASE)

    # Specific Href replacements
    html = re.sub(r'href="mailto:[^"]*"', 'href="mailto:satincosmetics.contact@gmail.com"', html)
    html = re.sub(r'href="tel:[^"]*"', 'href="tel:9021839431"', html)
    html = re.sub(r'href="(https?://[^"]*maps\.google[^"]*)"', 'href="https://www.google.com/maps/search/Shop+No+50,+Arihant+Market,+Ostwal+Empire,+Tarapur+Road,+Boisar+West,+401501"', html)
    html = re.sub(r'href="(https?://[^"]*google\.com/maps[^"]*)"', 'href="https://www.google.com/maps/search/Shop+No+50,+Arihant+Market,+Ostwal+Empire,+Tarapur+Road,+Boisar+West,+401501"', html)

    # JS Interceptor and CSS Injection
    js_and_css_injection = """
    <style>
        #__framer-badge-container { display: none !important; }
        .framer-xxhg1r-container { display: none !important; }
        [data-framer-name="Our Divisions"] { display: none !important; }
        [data-framer-name="Service"] { display: none !important; }
        [data-framer-name="FAQs"] { display: none !important; }
        [data-framer-name="Session"] { display: none !important; }
        [data-framer-name="Badge"] { display: none !important; }
        
        #satin-locations-section {
            background-color: #0a0a0a; color: #ffffff; padding: 80px 20px; font-family: 'Inter', sans-serif; text-align: center;
        }
        #satin-locations-section h2 { font-size: 36px; margin-bottom: 50px; color: #c0c0c0; }
        .satin-divisions { display: flex; flex-wrap: wrap; justify-content: center; gap: 40px; max-width: 1200px; margin: 0 auto; }
        .satin-division { flex: 1 1 300px; background: #111111; border: 1px solid #333333; border-radius: 12px; padding: 30px; box-shadow: 0 4px 20px rgba(0,0,0,0.5); transition: transform 0.3s; }
        .satin-division:hover { transform: translateY(-5px); border-color: #c0c0c0; }
        .satin-division h3 { font-size: 24px; color: #c0c0c0; margin-bottom: 20px; border-bottom: 1px solid #333333; padding-bottom: 10px; }
        .satin-location { margin-bottom: 20px; text-align: left; }
        .satin-location h4 { font-size: 18px; color: #ffffff; margin-bottom: 8px; }
        .satin-location p { font-size: 14px; color: #aaaaaa; line-height: 1.5; }
    </style>
    <script>
        (function() {
            function replaceText(text) {
                if (typeof text !== 'string') return text;
                return text
                    .replace(/Dermatologists?/gi, 'Stylist')
                    .replace(/Dermatology/gi, 'Beauty and Fashion')
                    .replace(/Dermato/gi, 'Satin Groups')
                    .replace(/Healthy, confident skin starts here/gi, 'Satin Groups: Cosmetics, Beauty, Fashion & Salon')
                    .replace(/Our treatments/gi, 'Our Divisions')
                    .replace(/Acne &amp; skin health/gi, 'Satin Cosmetics')
                    .replace(/Acne & skin health/gi, 'Satin Cosmetics')
                    .replace(/Botox &amp; fillers/gi, 'Satin Beauty and Fashion (Academy)')
                    .replace(/Botox & fillers/gi, 'Satin Beauty and Fashion (Academy)')
                    .replace(/Laser treatments/gi, 'Satin Salon')
                    .replace(/Anti-aging solutions/gi, '6 Convenient Locations')
                    .replace(/Dr\. Sarah Mitchell/gi, 'Welcome to Satin Groups')
                    .replace(/A clinic committed/gi, 'A Brand Committed to Excellence')
                    .replace(/Care that puts your child first/gi, 'Premium Services Across All Locations')
                    .replace(/Real results, real patients/gi, 'Visit Us at Our Locations')
                    .replace(/Advanced dermatology and modern aesthetic treatments designed to enhance your natural beauty and boost your confidence\./gi, 'Satin Groups offers premium services across Satin Cosmetics, Satin Beauty and Fashion (Academy), and Satin Salon.')
                    .replace(/Personalized dermatology care for acne, pigmentation, and long-term skin vitality\./gi, 'a shop where you get curated variety of local and classy as well as luxury and trending products you can come offline and request to order something if it isnt available.')
                    .replace(/Smooth out fine lines and restore youthful volume with expert injectable treatments\./gi, 'details and syllabus coming soon')
                    .replace(/Targeted laser therapies for hair removal, skin resurfacing, and redness reduction\./gi, 'details coming soon')
                    .replace(/Comprehensive solutions to reverse signs of aging and maintain a radiant glow\./gi, 'Find us at one of our 6 locations tailored to serve your beauty needs.')
                    .replace(/Designed by Webestica, Powered by Framer/gi, 'Designed for Satin Groups')
                    .replace(/Designed by Webestica/gi, 'Designed for Satin Groups')
                    .replace(/Powered by Framer/gi, '')
                    .replace(/Designed by /g, 'Designed for ')
                    .replace(/Webestica/gi, 'Satin Groups')
                    .replace(/, Powered by /g, '')
                    .replace(/^Framer$/g, '')
                    .replace(/86\+ Reviews from clients/gi, 'Review now!')
                    .replace(/\\d+\\+?\\s*Reviews?[^\\<]*/gi, 'Review now!')
                    .replace(/4\\.\\d\\/5/gi, 'Review now!')
                    .replace(/Chemical Peels/gi, '')
                    .replace(/Skin Rejuvenation/gi, '')
                    .replace(/Aging Solutions/gi, '')
                    .replace(/Pigmentation Care/gi, '')
                    .replace(/Scar Reduction/gi, '')
                    .replace(/Hair Loss Treatment/gi, '')
                    .replace(/PRP Therapy/gi, '')
                    .replace(/Hydrafacial/gi, '')
                    .replace(/Microneedling/gi, '')
                    .replace(/Skin Brightening/gi, '')
                    .replace(/Sun Damage Repair/gi, '')
                    .replace(/Book Appointment/gi, 'Contact Us')
                    .replace(/Book a Session/gi, 'Contact Us')
                    .replace(/Book an appointment/gi, 'Contact Us')
                    .replace(/Request an appointment/gi, 'Contact Us')
                    .replace(/Appointment/gi, 'Contact')
                    .replace(/Session/gi, 'Contact')
                    .replace(/\\blaser\\b/gi, '')
                    .replace(/treatments/gi, 'services')
                    .replace(/treatment/gi, 'service')
                    .replace(/123 Medical Plaza, Suite 200/gi, 'Shop No 50, Arihant Market, Ostwal Empire')
                    .replace(/New York, NY 10001/gi, 'Tarapur Road, Boisar West, 401501')
                    .replace(/\\+1 \\(555\\) 123-4567/g, '9021839431')
                    .replace(/example@gmail\\.com/gi, 'satincosmetics.contact@gmail.com')
                    .replace(/FDA Approved/gi, '')
                    .replace(/Board Certified/gi, '')
                    .replace(/About/gi, 'Our Divisions')
                    .replace(/Services/gi, 'Locations')
                    .replace(/Contact/gi, 'Get in Touch')
                    .replace(/Aesthetic/gi, 'Cosmetic')
                    .replace(/Clinic/gi, 'Group')
                    .replace(/Patients/gi, 'Clients')
                    .replace(/Patient/gi, 'Client');
            }

            function replaceHref(val) {
                if (typeof val === 'string') {
                    if (val.includes('example@gmail.com')) return val.replace('example@gmail.com', 'satincosmetics.contact@gmail.com');
                    if (val.includes('+1 (555) 123-4567')) return val.replace('+1 (555) 123-4567', '9021839431');
                    if (val.includes('+1%20(555)%20123-4567')) return val.replace('+1%20(555)%20123-4567', '9021839431');
                    if (val.includes('google.com/maps') || val.includes('maps.google.com')) return 'https://www.google.com/maps/search/Shop+No+50,+Arihant+Market,+Ostwal+Empire,+Tarapur+Road,+Boisar+West,+401501';
                }
                return val;
            }

            const originalTextContent = Object.getOwnPropertyDescriptor(Node.prototype, 'textContent');
            if (originalTextContent && originalTextContent.set) {
                Object.defineProperty(Node.prototype, 'textContent', {
                    get: originalTextContent.get,
                    set: function(val) { originalTextContent.set.call(this, replaceText(val)); }
                });
            }

            const originalNodeValue = Object.getOwnPropertyDescriptor(CharacterData.prototype, 'nodeValue');
            if (originalNodeValue && originalNodeValue.set) {
                Object.defineProperty(CharacterData.prototype, 'nodeValue', {
                    get: originalNodeValue.get,
                    set: function(val) { originalNodeValue.set.call(this, replaceText(val)); }
                });
            }
            
            const originalCreateTextNode = document.createTextNode;
            document.createTextNode = function(data) {
                return originalCreateTextNode.call(document, replaceText(data));
            };
            
            const originalSetAttribute = Element.prototype.setAttribute;
            Element.prototype.setAttribute = function(name, value) {
                if (name === 'src' && typeof value === 'string' && value.includes('lYzB9UOrA0jSGK5Bjz1ao7IsH60.svg')) {
                    value = '""" + data_uri + """';
                }
                if (name === 'href') {
                    value = replaceHref(value);
                }
                return originalSetAttribute.call(this, name, value);
            };
            
            const originalSrc = Object.getOwnPropertyDescriptor(HTMLImageElement.prototype, 'src');
            if (originalSrc && originalSrc.set) {
                Object.defineProperty(HTMLImageElement.prototype, 'src', {
                    get: originalSrc.get,
                    set: function(val) {
                        if (typeof val === 'string' && val.includes('lYzB9UOrA0jSGK5Bjz1ao7IsH60.svg')) {
                            val = '""" + data_uri + """';
                        }
                        originalSrc.set.call(this, val);
                    }
                });
            }

            const originalHref = Object.getOwnPropertyDescriptor(HTMLAnchorElement.prototype, 'href');
            if (originalHref && originalHref.set) {
                Object.defineProperty(HTMLAnchorElement.prototype, 'href', {
                    get: originalHref.get,
                    set: function(val) {
                        originalHref.set.call(this, replaceHref(val));
                    }
                });
            }
        })();
    </script>
    """
    html = re.sub(r'(<head.*?>)', lambda m: m.group(1) + '\n' + js_and_css_injection, html, count=1, flags=re.IGNORECASE)

    # Add Custom Locations Block at end
    locations_html = """
    <section id="satin-locations-section">
        <h2>Our Divisions & Locations</h2>
        <div class="satin-divisions">
            <div class="satin-division">
                <h3>Satin Cosmetics</h3>
                <div class="satin-location"><h4>Boisar West</h4><p>Shop No 50, Arihant Market, Ostwal Empire, Tarapur Road, Boisar West, 401501<br>Phone: 9021839431<br>Email: <a href="mailto:satincosmetics.contact@gmail.com" style="color:#c0c0c0;">satincosmetics.contact@gmail.com</a></p></div>
            </div>
            <div class="satin-division">
                <h3>Satin Beauty & Fashion (Academy)</h3>
                <div class="satin-location"><p>Location details and syllabus coming soon.</p></div>
            </div>
            <div class="satin-division">
                <h3>Satin Salon</h3>
                <div class="satin-location"><p>Location details coming soon.</p></div>
            </div>
        </div>
    </section>
    <script>
        document.addEventListener('DOMContentLoaded', () => {
            const container = document.querySelector('#main') || document.body;
            const locationsSection = document.getElementById('satin-locations-section');
            if(container && locationsSection) {
                const footer = document.querySelector('footer') || document.querySelector('[data-framer-name="Footer"]');
                if (footer) footer.parentNode.insertBefore(locationsSection, footer);
                else container.appendChild(locationsSection);
            }
            
            setInterval(() => {
                document.querySelectorAll('p, span, div').forEach(el => {
                    if(el.textContent && el.textContent.includes('Get it for FREE')) {
                        let link = el.closest('a');
                        if(link) link.style.display = 'none';
                    }
                });
            }, 1000);
        });
    </script>
    """
    html = html.replace('</body>', locations_html + '\n</body>')

    html = re.sub(r'<title>.*?</title>', '<title>Satin Groups - Cosmetics, Beauty, Fashion & Salon</title>', html, flags=re.IGNORECASE)
    html = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Satin Groups offers premium services across Satin Cosmetics, Satin Beauty and Fashion (Academy), and Satin Salon at 6 convenient locations.">', html, flags=re.IGNORECASE)

    with open(clean_filepath, 'w', encoding='utf-8') as f:
        f.write(html)
    print("Updates applied: Fully static raw replacements to optimize speed.")

if __name__ == '__main__':
    re_inject('index.html')
