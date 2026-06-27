import re
html = open('index.html', encoding='utf-8').read()
idx = html.find('data-framer-name="Footer"')
end = html.find('</section>', idx)
if idx > -1 and end > -1:
    footer_html = html[idx:end]
    text = re.sub(r'<[^>]+>', '\n', footer_html)
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    with open('footer_text.txt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
