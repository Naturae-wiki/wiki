import yaml,sys
for a in sys.argv[1:]:
  for s in yaml.safe_load(open(f'/home/user/wiki/outline/{a}.yml'))['sections']:
    for p in s['pages']: print(p['id'],'<-',[q.split('/')[-1] for q in p['prerequisites']])
