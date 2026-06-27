import re
html = open('index.html', encoding='utf-8').read()
matches = set(re.findall(r'data-framer-name="([^"]+)"', html))
for m in sorted(matches):
    print(m)
