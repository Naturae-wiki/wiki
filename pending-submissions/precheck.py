"""usage: python3 precheck.py page-id ...  (run from /home/user/wiki)"""
import sys,re,os,subprocess,yaml
sys.path.insert(0,'scripts')
import content_lib as L
main=set(subprocess.check_output(['git','ls-tree','-r','--name-only','origin/main'],text=True).splitlines())
out={}
for f in os.listdir('outline'):
    if f.endswith('.yml'):
        for s in yaml.safe_load(open('outline/'+f)).get('sections',[]):
            for p in s['pages']: out[p['id']]=p
def closure(i,seen):
    for q in out.get(i,{}).get('prerequisites',[]):
        if q not in seen: seen.add(q); closure(q,seen)
    return seen
bad=0
for i in sys.argv[1:]:
    e=[]; f=f'content/{i}.md'
    if not os.path.exists(f): print(i,'MISSING'); bad+=1; continue
    t=open(f).read(); _,fm,body=t.split('---\n',2); m=yaml.safe_load(fm); o=out[i]
    for k in('title','summary','prerequisites'):
        if m.get(k)!=o.get(k): e.append(f'{k} differs from outline: {o.get(k)!r}')
    if m.get('status')!='ai-draft' or m.get('generated_by')!='claude-opus-5-6' or m.get('reviews')!=[]: e.append('status/generated_by/reviews')
    if not m.get('aliases'): e.append('note: no Italian alias (ok only if same as title)')
    if not m.get('references'): e.append('no references')
    ok=closure(i,set())
    for l in re.findall(r'\]\(([^)\s]+?\.md)(?:#[^)]*)?\)',body):
        if l.startswith('http'): continue
        r=os.path.normpath(os.path.join(os.path.dirname(f),l))
        if r not in main and r[8:-3] not in ok: e.append(f'link to unmerged non-prerequisite {r}: use italics')
    figs=re.findall(r'\]\(([^)\s]+?\.svg)\)',body)
    if not figs: e.append('no figure')
    for a in re.findall(r'!\[(.*?)\]\([^)]*svg\)',body):
        if '[' in a or ']' in a: e.append('brackets in alt text')
    for g in figs:
        r=os.path.normpath(os.path.join(os.path.dirname(f),g))
        if not os.path.exists(r): e.append('missing '+r); continue
        s=open(r).read()
        if len(s)>17000: e.append(f'{r} {len(s)} bytes > 17000')
        if '<!DOCTYPE' in s: e.append('DOCTYPE in svg')
        if not os.path.exists(r[:-4]+'.py'): e.append('no script for '+r)
        if r in main: e.append('note: reuses a figure already on main')
    if 'Å' in body: e.append('angstrom sign: use nm')
    w=L.prose_words(t) if 'prose_words' in dir(L) else -1
    w2=L.prose_words(body)
    if min(w,w2)<850: e.append(f'only {min(w,w2)} words')
    print(i,w2,'words','OK' if not e else ''); [print('   -',x) for x in e]; bad+=bool([x for x in e if not x.startswith('note')])
print('problems in',bad,'pages')
