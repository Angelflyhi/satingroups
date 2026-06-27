import re
import base64

def process_html(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()

    # Define replacements
    replacements = [
        (r'\bDermato\b(?!-wbs)', 'Satin Groups'),
        (r'\bdermato\b(?!-wbs)', 'satin groups'),
        (r'\bDermatologists\b', 'Stylists'),
        (r'\bdermatologists\b', 'stylists'),
        (r'\bDermatologist\b', 'Stylist'),
        (r'\bdermatologist\b', 'stylist'),
        (r'\bDermatology\b', 'Beauty & Fashion'),
        (r'\bdermatology\b', 'beauty and fashion'),
    ]

    for pattern, replacement in replacements:
        html = re.sub(pattern, replacement, html)

    # Replace Logo SVG
    svg_logo = '<svg xmlns="http://www.w3.org/2000/svg" width="136" height="25" viewBox="0 0 136 25"><text x="0" y="20" font-family="Arial, sans-serif" font-weight="bold" font-size="18" fill="#c0c0c0">Satin Groups</text></svg>'
    b64_logo = base64.b64encode(svg_logo.encode('utf-8')).decode('utf-8')
    data_uri = f"data:image/svg+xml;base64,{b64_logo}"
    
    # URL of original logo: https://framerusercontent.com/images/lYzB9UOrA0jSGK5Bjz1ao7IsH60.svg?width=136&amp;height=25
    # Let's replace the src string globally
    html = re.sub(r'https://framerusercontent\.com/images/lYzB9UOrA0jSGK5Bjz1ao7IsH60\.svg[^\'"]*', data_uri, html)

    # Replace other images that might be people with dermatological conditions with something else? 
    # The user didn't specifically ask to remove people images, but rebranding includes logos.

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(html)
    print("Rebranding texts and logo replaced.")

if __name__ == '__main__':
    process_html('index.html')