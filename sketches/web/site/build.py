# Wraps each src/*.html body in the house kit and the shared site CSS.
import pathlib,re
here=pathlib.Path(__file__).parent
kit=(here/'head.html').read_text()
data=(here/'data.js').read_text()
css=(here/'site.css').read_text()
for src in sorted((here/'src').glob('*.html')):
    body=src.read_text()
    title=re.search(r'<!-- title: (.*?) -->',body).group(1)
    page=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title}</title>
{kit}
<style>{css}</style><script>{data}</script></head><body>
{body}
</body></html>'''
    (here/src.name).write_text(page)
    print(src.name,len(page))
