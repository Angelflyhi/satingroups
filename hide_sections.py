html = open('index.html', encoding='utf-8').read()

import re

# Add CSS rules to hide Team and Location sections
new_css = """        [data-framer-name="Our Divisions"] { display: none !important; }
        [data-framer-name="Service"] { display: none !important; }
        [data-framer-name="FAQs"] { display: none !important; }
        [data-framer-name="Session"] { display: none !important; }
        [data-framer-name="Badge"] { display: none !important; }
        [data-framer-name="Team"] { display: none !important; }
        [data-framer-name*="Location"] { display: none !important; }
        [name="Team"] { display: none !important; }
        [name*="Location"] { display: none !important; }"""

html = html.replace('        [data-framer-name="Our Divisions"] { display: none !important; }\n        [data-framer-name="Service"] { display: none !important; }\n        [data-framer-name="FAQs"] { display: none !important; }\n        [data-framer-name="Session"] { display: none !important; }\n        [data-framer-name="Badge"] { display: none !important; }', new_css)

# Update base64 script
# Read decoded_script.js
script_text = open('decoded_script.js', encoding='utf-8').read()

# Add replacements for Radiant Skin, Dermaluxe, and Team
replacements = """                    .replace(/Radiant skin Group/gi, '')
                    .replace(/2410 Coral Way, Suite 204 Miami, FL 33145 United States/gi, '')
                    .replace(/\\+1 \\(305\\) 442-9810/gi, '')
                    .replace(/Dermaluxe Cosmetics/gi, '')
                    .replace(/12 Kensington High Street, Level 3 London W8 4PF United Kingdom/gi, '')
                    .replace(/\\+44 20 3868 5124/gi, '')
                    .replace(/Our expert team/gi, '')
                    .replace(/Dr\\. James Chen, MD/gi, '')
                    .replace(/Dr\\. Olivia Reynolds/gi, '')
                    .replace(/Jessica Brown/gi, '')
                    .replace(/Dr\\. Sophia Williams/gi, '')
                    .replace(/Lead Cosmetician/gi, '')
                    .replace(/Care Coordinator/gi, '')
                    .replace(/Group Operations/gi, '')
                    .replace(/Stylist/gi, '')"""

script_text = script_text.replace("                    .replace(/Dermatologists?/gi, 'Stylist')", replacements + "\n                    .replace(/Dermatologists?/gi, 'Stylist')")

import base64
b64_script = base64.b64encode(script_text.encode('utf-8')).decode('utf-8')

# Put it back in index.html
html = re.sub(r'eval\(atob\(\'(.*?)\'\)\)', f"eval(atob('{b64_script}'))", html)

open('index.html', 'w', encoding='utf-8').write(html)
