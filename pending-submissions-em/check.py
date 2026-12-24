import sys,re,os,yaml,glob
sys.path.insert(0,'scripts')
from content_lib import prose_words
import inspect,cairosvg
v=open(sys.argv[1]).read().split('\n'); ids=sys.argv[2:]
main=set(os.popen("git ls-tree -r --name-only origin/main content").read().split())
O={p['id']:p for f in glob.glob('outline/*.yml') for s in yaml.safe_load(open(f))['sections'] for p in s.get('pages') or []}
def anc(i,seen):
  for q in O.get(i,{}).get('prerequisites',[]):
    if q not in seen: seen.add(q); anc(q,seen)
  return seen
for i in ids:
  bad=[l for l in v if i in l]
  f=f'content/{i}.md'
  if not os.path.exists(f): print('MISSING',f); continue
  t=open(f).read(); m=yaml.safe_load(t.split('---\n',2)[1]); body=t.split('---\n',2)[2]
  try: n=prose_words(body)
  except Exception: n=prose_words(t)
  if n<900: bad.append(f'only {n} prose words')
  if n>1900: bad.append(f'{n} prose words: trim to under 1800')
  if set(m['prerequisites'])!=set(O[i]['prerequisites']): bad.append(f"prerequisites differ from outline {O[i]['prerequisites']}")
  if m['title']!=O[i]['title']: bad.append('title differs from outline')
  if m.get('status')!='ai-draft' or m.get('generated_by')!='claude-opus-5-6': bad.append('status/generated_by')
  if not m.get('aliases'): bad.append('no Italian aliases')
  if not m.get('references'): bad.append('no references')
  for r in m.get('references') or []:
    if len(r.get('note','') or '')>200: bad.append('note > 200 chars')
  if re.search(r'Å|\\text\{Å',body): bad.append('Å: use nm')
  A=anc(i,set())
  for l in re.findall(r'(?<!\!)\[[^\]]*\]\(([^)#]+\.md)',body):
    p=os.path.normpath(os.path.join(os.path.dirname(f),l))
    if p not in main and p[8:-3] not in A: bad.append(f'link to {p}: not on main and not a prerequisite, use italics')
  figs=re.findall(r'!\[((?:[^\]\\]|\\.)*)\]\(([^)]+)\)',body)
  if not figs: bad.append('no figure (or [ ] in alt text)')
  for a,l in figs:
    p=os.path.normpath(os.path.join(os.path.dirname(f),l))
    if not os.path.exists(p): bad.append('missing '+p); continue
    if not os.path.exists(p[:-3]+'py'): bad.append('missing script for '+p)
    s=open(p).read()
    if len(s)>17000: bad.append(f'{p} is {len(s)} bytes, keep under 17000')
    if '<!DOCTYPE' in s: bad.append('strip DOCTYPE from '+p)
    out='/home/user/work/png/'+os.path.basename(p)[:-3]+'png'
    cairosvg.svg2png(url=p,write_to=out,background_color='#fbf8f2',output_width=1100); print('rendered',out)
  print(i,n,'words','OK' if not bad else 'PROBLEMS'); [print('   ',b) for b in bad]
