from pathlib import Path
from datetime import date,timedelta
import re,json,urllib.request,html,collections
user='cruelkratos07'
def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent":"cruelkratos07-profile"})
    with urllib.request.urlopen(request,timeout=30) as response:
        return response.read().decode()
def api(path):
    return json.loads(fetch('https://api.github.com/'+path))
repos=[]
for page in range(1,101):
    batch=api(f'users/{user}/repos?per_page=100&page={page}')
    repos.extend(r for r in batch if not r['fork'] and r['name']!=user and not r['private'])
    if len(batch)<100: break
langs=collections.Counter(r['language'] or 'Other' for r in repos)
cal=fetch(f'https://github.com/users/{user}/contributions')
days=dict(re.findall(r'data-date="([\d-]+)"[^>]*?id="([^"]+)"',cal))
tips=dict(re.findall(r'<tool-tip [^>]*?for="([^"]+)"[^>]*>\s*(No|[\d,]+) contributions? on',cal))
end=date.fromisoformat(max(days))
counts=[int(tips[days[str(end-timedelta(days=i))]].replace('No','0').replace(',','')) for i in reversed(range(365))]
best=n=0
for c in counts:
    n=n+1 if c else 0
    best=max(n,best)
print(sum(counts),best,end,langs)
cream='#f1effb'; teal='#52e7ff'; red='#ff87da'; gray='#c6bfea'
def begin(w,h):
    global s
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Consolas, Menlo, monospace"><rect width="100%" height="100%" fill="#101022" rx="12"/>']
def txt(x,y,v,size=18,color=cream,bold=400):
    s.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{bold}">{html.escape(str(v))}</text>')
def rect(x,y,w,h,col):
    s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{col}"/>')
def save(name):
    Path('assets/'+name+'.svg').write_text('\n'.join(s+['</svg>']),encoding='utf8')
begin(980,285)
txt(30,41,'$ activity --year',21,teal,700)
txt(620,40,'365 days through '+str(end),17,gray)
for i,(num,label) in enumerate([(sum(counts),'contributions'),(sum(c>0 for c in counts),'active days'),(str(best)+' days','best streak')]):
    x=30+i*207
    txt(x,101,num,34,cream,700);txt(x,130,label,16,gray)
for i in range(52):
    val=sum(counts[1+i*7:8+i*7])
    h=round(val/max(1,max(sum(counts[1+j*7:8+j*7]) for j in range(52)))*78)
    rect(30+11*i,229-h,8,h+3,red if val else '#504669')
txt(30,260,'Weekly contributions  /  last 52 weeks',15,gray)
rect(626,70,1,186,'#353354')
txt(657,94,'Primary languages',20,cream,700)
txt(657,121,f'{len(repos)} public source repos',16,gray)
for i,(lang,num) in enumerate(langs.most_common(3)):
    y=157+i*44
    txt(657,y,lang[:19],17,cream)
    txt(890,y,f'{num/len(repos):.0%}',17,teal)
    rect(657,y+10,284,6,'#353354');rect(657,y+10,284*num/len(repos),6,teal)
s.insert(1,"""<style>@keyframes grow{from{transform:scaleY(0)}to{transform:scaleY(1)}}rect[y][width="8"]{transform-origin:0 232px;animation:grow 1.5s ease-out}@media(prefers-reduced-motion:reduce){*{animation:none!important}}</style>""")
save('activity')
