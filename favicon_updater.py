import re

html = open('index.html', encoding='utf-8').read()

# Replace favicon links
html = re.sub(r'<link[^>]*rel="(?:icon|apple-touch-icon)"[^>]*>', '', html, flags=re.IGNORECASE)

# Insert our new favicon and title
favicon_tags = """<link rel="icon" href="./FaviconLogo.png">
<link rel="apple-touch-icon" href="./FaviconLogo.png">"""

html = re.sub(r'(<head.*?>)', lambda m: m.group(1) + '\n' + favicon_tags, html, count=1, flags=re.IGNORECASE)

# Ensure the title says Satin Groups (might already have been done, but just in case)
html = re.sub(r'<title>.*?</title>', '<title>Satin Groups</title>', html, flags=re.IGNORECASE)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
