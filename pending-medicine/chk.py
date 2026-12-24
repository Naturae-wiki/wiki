"""usage: python3 /tmp/chk.py <page-id>...   local pre-submission checks"""
import sys,os,re,glob,subprocess,yaml
os.chdir('/home/user/wiki'); sys.path.insert(0,'scripts')
from pathlib import Path
import content_lib as C
P={}
for f in glob.glob('outline/*.yml'):
    for s in yaml.safe_load(open(f))['sections']:
        for p in s['pages']: P[p['id']]=p
main=set(x[8:-3] for x in subprocess.run('git ls-tree -r --name-only origin/main content',shell=True,capture_output=True,text=True).stdout.split())
def anc(i,s):
    for x in P.get(i,{}).get('prerequisites',[]):
        if x not in s: s.add(x); anc(x,s)
    return s
bad=0
def e(i,m):
    global bad; bad+=1; print(f'{i}: {m}')
ov=subprocess.run(['python3','scripts/validate.py'],capture_output=True,text=True).stdout
for i in sys.argv[1:]:
    p=Path('content')/(i+'.md')
    if not p.exists(): e(i,'missing'); continue
    t=p.read_text(); fm,body,err=C.parse_frontmatter(t)
    if err: e(i,err); continue
    for l in ov.splitlines():
        if i+'.md' in l: e(i,'validate: '+l)
    w=C.prose_words(body); print(f'{i}: {w} words')
    if w<800: e(i,'below 800 words')
    if fm['title']!=P[i]['title']: e(i,'title differs from outline')
    if fm.get('prerequisites')!=P[i].get('prerequisites'): e(i,'prerequisites differ from outline')
    if not fm.get('aliases'): e(i,'no aliases (fine only if Italian name = title)')
    if re.search(r'\^|sqrt|\$|_\{',fm['summary']): e(i,'ASCII formula in summary')
    if fm.get('status')!='ai-draft' or not fm.get('generated_by') or fm.get('reviews')!=[]: e(i,'status/generated_by/reviews')
    if not fm.get('references'): e(i,'no references')
    for r in fm.get('references',[]):
        if len(r.get('note',''))>200: e(i,'note >200 chars: '+r['title'])
    ok=main|anc(i,set())
    for l,n in C.extract_links(body):
        if l.startswith('http') or l.startswith('#') or '/figures/' in l: continue
        q=os.path.normpath(os.path.join('content',os.path.dirname(i),l.split('#')[0]))[8:-3]
        if q not in ok: e(i,f'link to {q}: not on main nor an ancestor prerequisite, use italics')
    figs=re.findall(r'!\[(.*?)\]\(([^)]*)\)',body,re.S)
    if not figs: e(i,'no figure')
    for alt,f in figs:
        if '[' in alt or ']' in alt: e(i,'brackets in alt text')
        q=Path(os.path.normpath(os.path.join('content',os.path.dirname(i),f)))
        if not q.exists(): e(i,f'{q} missing'); continue
        if not q.with_suffix('.py').exists(): e(i,'figure script missing')
        s=q.read_text()
        if len(s)>17000: e(i,f'{q} {len(s)} bytes, keep <17000')
        if 'DOCTYPE' in s: e(i,'DOCTYPE in svg')
    if not Path('/tmp/notes/'+i.split('/')[-1]+'.txt').exists(): e(i,'no /tmp/notes file')
print('PROBLEMS' if bad else 'CLEAN',bad)
