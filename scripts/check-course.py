from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import re, collections
root=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self):super().__init__();self.ids=set();self.links=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.add(a['id'])
        if tag=='a' and 'href' in a:self.links.append(a['href'])
pages={}
for p in (root/'docs').glob('*.html'):
    obj=Page();obj.feed(p.read_text());pages[p.name]=obj
assert pages, 'Build HTML first'
errors=[]
for name,page in pages.items():
    for link in page.links:
        u=urlsplit(link)
        if u.scheme or u.netloc:continue
        target=unquote(u.path) or name
        if target.endswith('.html'):
            if target not in pages:errors.append(f'{name}: missing {target}')
            elif u.fragment and unquote(u.fragment) not in pages[target].ids:
                errors.append(f'{name}: missing {target}#{u.fragment}')
    text=(root/'docs'/name).read_text()
    if re.search(r'## (Hint|Solution)|<strong>(Hint|Solution)</strong>',text):errors.append(f'{name}: private answer marker')
ids=[]
for p in (root/'exercises').rglob('*.md'):
    text=p.read_text();ids+=re.findall(r'^id: "([^"]+)"',text,re.M)
    assert 'source_exam:' in text and 'related:' in text,p
    assert not re.search(r'^## (Hint|Solution)',text,re.M),p
assert len(ids)==15 and len(set(ids))==15
for e in errors:print(e)
assert not errors, f'{len(errors)} consistency errors'
print(f'PASS: {len(pages)} HTML pages, internal anchors, 15 exercise IDs and public/private separation')

# Exclude merged intermediates; inspect only the maintained chapter sources.
source_files=[root/'index.Rmd']+sorted(root.glob('[0-9][0-9]-*.Rmd'))
source='\n'.join(p.read_text() for p in source_files)
chunk_ids=re.findall(r'```\{r ([\w:.-]+)',source)
assert len(chunk_ids)==len(set(chunk_ids)), 'Duplicate chunk IDs'
labels=[a or b for a,b in re.findall(r'\{#([^ }]+)|\(\\#([^ )]+)\)',source)]
assert len(labels)==len(set(labels)), 'Duplicate source labels'
print('PASS: unique source labels and chunk names')
