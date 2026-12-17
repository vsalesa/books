import sys,json,re,posixpath as p,subprocess,csv,urllib.parse as u
from pathlib import Path
src,tree=Path('refs').read_text().split()
all={x['path']:x for x in json.load(open('tree'))['tree'] if x['type']=='blob'}
scope=lambda s: s.startswith('escuela-agentes/dibujo/') and '/ejemplos/cuenco/pruebas/' in s
old=set(Path('before').read_text().splitlines())
changed=set(Path('changed').read_text().splitlines())
pool={s for s in all if scope(s) and s in old}
# Keep files touched by recent trials and the named live, cross-trial controls.
reserved={s:'mixed/current record' for s in pool&changed}
for s in pool:
 if p.basename(s).startswith(('REVISION_ACTUAL.','ULTIMA_VERSION.','CONTROL_CORREAS.','PLAN_CURVATURA.')):
  reserved[s]='living workflow or control'
 if re.search(r'(?:^|[_-])(?:MASTER|MÁSTER|MAESTR[OA])(?:[_\-.]|$)',p.basename(s),re.I):
  reserved[s]='master'
shared_bundle={s for s in all if '/correas/c/perfil-y-anchura/' in s and scope(s)}
pool|=shared_bundle
for s in shared_bundle:reserved[s]='shared 907–911 bundle'
binext=re.compile(r'\.(?:png|jpe?g|gif|webp|ora|kra|xcf|pdf|zip|gz|mp[34]|wav|woff2?|ttf|webm|mov|ico|sqlite|db|blend|7z|odt|docx|pptx|xlsx|pyc|mobi|epub|bin)$',re.I)
cmd=subprocess.Popen(['git','-C','repo','cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
def read(s):
 cmd.stdin.write((all[s]['sha']+'\n').encode());cmd.stdin.flush()
 hdr=cmd.stdout.readline().split(); assert len(hdr)==3,(s,hdr)
 n=int(hdr[2]); data=cmd.stdout.read(n);cmd.stdout.read(1);return data
texts={}
for s,x in all.items():
 if binext.search(s) or x['size']>7_000_000: continue
 v=read(s)
 if b'\x00' not in v:
  try:texts[s]=v.decode()
  except UnicodeError:pass
cmd.stdin.close();cmd.wait()
targets={p.basename(s):[] for s in pool}
for s in pool:targets[p.basename(s)].append(s)
name_re=re.compile(r'(?<![\w.-])(?:'+('|'.join(re.escape(x) for x in sorted(targets,key=len,reverse=True)))+r')(?![\w.-])')
# Machine consumers outside the historical material create live dependencies.
links=[]
remote=re.compile(r'^https?://(?:github\.com/vsalesa/books/(?:blob|raw)/|raw\.githubusercontent\.com/vsalesa/books/)([^/]+)/(.+)$',re.I)
def resolve(s,t):
 t=t.strip('<>')
 t=u.unquote(t.split('#',1)[0].split('?',1)[0])
 m=remote.match(t)
 if m:
  k=m[2]; return k,'main' if m[1]=='main' else ('policy' if m[1]=='HEAD' else 'pinned')
 if ':' in t or not t:return None,'external'
 if t.startswith('/'):
  return t.lstrip('/'),'local'
 k=p.normpath(p.join(p.dirname(s),t))
 return (k if k in all or k in all_dirs else t),'local'
mdlink=re.compile(r'(?P<pre>!?\[[^\]\n]*(?:\]\([^\n)]*\)\])?\]\(|!?\[[^\]\n]*\]\()(?P<target><[^>\n]+>|[^\s)]+)(?P<post>(?:\s+"[^"\n]*")?\))')
# Explicitly recognize linked embeds and reference definitions; keep the outer label.
token=r'(?:<[^>\n]+>|[^\s)]+)'
imglink=re.compile(r'\[!\[(?P<label>[^\]\n]*)\]\((?P<img>'+token+r')(?:\s+"[^"\n]*")?\)\]\((?P<link>'+token+r')(?:\s+"[^"\n]*")?\)')
inline=re.compile(r'(?P<img>!?)\[(?P<label>[^\]\n]*)\]\((?P<t>'+token+r')(?:\s+"[^"\n]*")?\)')
refdef=re.compile(r'^([ \t]{0,3}\[[^\]\n]+\]:[ \t]*)(<[^>]+>|\S+)(.*)$',re.M)
html=re.compile(r'<(?:img|a|source|object|video)\b[^>]*?\b(?P<attr>src|href|data)=[\x27"](?P<t>[^\x27"]+)[\x27"][^>]*>',re.I)
bare=re.compile(r'https?://(?:github\.com/vsalesa/books/(?:blob|raw)/|raw\.githubusercontent\.com/vsalesa/books/)(?:main|HEAD)/[^\s)>\]"\x27]+',re.I)
human=lambda s: s.lower().endswith(('.md','.markdown','.rst','.adoc'))
for s,v in texts.items():
 for m in name_re.finditer(v):
  matches=targets[m[0]]
  for k in matches: links.append((s,k,'mention',v.count('\n',0,m.start())+1))
 # Hard dependencies in retained sources, not in historic metadata.
# One transitive pass until all live references are resolved.
def deps(s,v):
 if human(s):return set()
 out=set()
 for m in name_re.finditer(v):
  names=targets[m[0]]
  nearby=p.normpath(p.join(p.dirname(s),m[0]))
  if nearby in names:out.add(nearby)
  elif len(names)==1:out.add(names[0])
  else:out.update(names)
 return out
edges={s:deps(s,v) for s,v in texts.items() if not human(s) and not s.endswith('/herramientas/RUTAS_PRUEBAS.json')}
for s,ks in edges.items():
 if s not in pool:
  for k in ks:reserved.setdefault(k,'live dependency: '+s)
while True:
 n=len(reserved)
 for s in list(reserved):
  for k in edges.get(s,()):reserved.setdefault(k,'live dependency: '+s)
 if n==len(reserved):break
# Files reused as inputs stay live, but historical bytes still enter archive unless a living mixed note.
pack=sorted(s for s in pool if (s not in changed or s in shared_bundle) and reserved.get(s)!='master')
remove=set(pack)-reserved.keys()
all_dirs={s.rsplit('/',i)[0] for s in all if scope(s) for i in range(1,len(s.split('/'))-6)}
zip_dirs={d for d in all_dirs if any(s.startswith(d+'/') for s in pack) and not any(s.startswith(d+'/') for s in all.keys()-remove)}
archive=sys.argv[1] if len(sys.argv)>1 else 'ARCHIVE_URL'
exact=set()
def reference(s,t):
 k,how=resolve(s,t)
 if k not in remove and k not in zip_dirs or how=='pinned':return None
 exact.add((s,k,t,how))
 return k,t.partition('#')[2]
def link(s,name,target):
 k,frag=target
 lang='en' if '/en/' in s else 'es'
 title=(name or p.basename(k)).replace(']','\\]')
 txt='ZIP' if title=='ZIP' else title+' · ZIP'
 return f'[{txt}]({archive}) (`{k}'+(f'#{frag}' if frag else '')+'`)'
def rewrite(s,v):
 def pair(m):
  a,b=(reference(s,m[x]) for x in ('img','link'))
  if a or b:
   x=link(s,m['label'],a or b)
   if a and b and a[0]!=b[0]:x+=' · '+link(s,p.basename(b[0]),b)
   return x
  return m[0]
 def simple(m):
  a=reference(s,m['t']);return link(s,m['label'],a) if a else m[0]
 def ref(m):
  a=reference(s,m[2])
  # Convert usages (including embeds) first, leaving no inert image in docs.
  if a:
   key=m[1].strip().split(']:')[0][1:].casefold(); defs[key]=a
   return ''
  return m[0]
 defs={}
 v=refdef.sub(ref,v)
 if defs:
  v=re.sub(r'!?\[([^\]\n]+)\](?:\[([^\]\n]*)\])?(?![(:])',lambda m:link(s,m[1],defs[(m[2] or m[1]).casefold()]) if (m[2] or m[1]).casefold() in defs else m[0],v)
 v=imglink.sub(pair,v);v=inline.sub(simple,v)
 def html_ref(label,a):
  from html import escape
  k,frag=a
  path=k+('#'+frag if frag else '')
  return f'<a href="{escape(archive,quote=True)}">{escape(label or p.basename(k))} · ZIP</a> <code>{escape(path)}</code>'
 v=re.sub(r'<a\b[^>]*?\bhref=["\x27]([^"\x27]+)["\x27][^>]*>(.*?)</a>',lambda m:html_ref(m[2],a) if (a:=reference(s,m[1])) else m[0],v,flags=re.I|re.S)
 v=html.sub(lambda m:html_ref(p.basename(a[0]),a) if m['attr'].lower()!='href' and (a:=reference(s,m['t'])) else m[0],v)
 # Replace plain GitHub links, but not links just replaced (they point at archive).
 v=bare.sub(lambda m:link(s,p.basename(a[0]),a) if (a:=reference(s,m[0])) else m[0],v)
 return v
stage=Path('stage');stage.mkdir(exist_ok=True)
mods=[]
for s,v in texts.items():
 if s in remove or not human(s):continue
 z=rewrite(s,v)
 if z!=v:
  f=stage/s;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(z.encode());mods.append(s)
def csvfile(name,header,rows):
 with open(name,'w',newline='') as f:
  w=csv.writer(f);w.writerow(header);w.writerows(rows)
csvfile('inventory.csv',('path','source_blob','bytes','disposition'),((s,all[s]['sha'],all[s]['size'],reserved.get(s,'archive only') if s in pack else 'live: '+reserved.get(s,'changed since cutoff')) for s in sorted(pool)))
csvfile('references.csv',('source','target','kind','line','source_status','target_status'),((s,k,t,n,'archive' if s in remove else 'main','archive' if k in remove else 'main') for s,k,t,n in links))
csvfile('exact.csv',('source','target','original','kind'),sorted(exact))
Path('pack.json').write_text(json.dumps([{k:all[s][k] for k in ('path','sha','type','mode')} for s in pack]))
Path('remove.json').write_text(json.dumps([{**{k:all[s][k] for k in ('path','type','mode')},'sha':None} for s in sorted(remove)]))
Path('modified').write_text(''.join(s+'\n' for s in mods))
print('scanned',len(texts),'inventory',len(pool),'zip',len(pack),'zip bytes',sum(all[s]['size'] for s in pack),'remove',len(remove),'references',len(links),'rewrite',len(mods))
print('retained archives',len(set(pack)&reserved.keys()))
print('removed md',sum(human(s) for s in remove))
print('potential remaining direct links:')
for s,v in texts.items():
 if s in remove or not human(s):continue
 q=(stage/s).read_text() if s in mods else v
 for m in list(inline.finditer(q))+list(html.finditer(q)):
  try:t=m['t']
  except IndexError:continue
  if reference(s,t):print(s,t)
