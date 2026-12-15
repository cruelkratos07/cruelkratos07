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

import math, random
from xml.etree import ElementTree

# 52 full seven-day intervals, ending with the latest day on the public calendar.
weeks = [sum(counts[i:i+7]) for i in range(1,365,7)]
assert sum(weeks) == sum(counts[1:])
cyan, pink, white, gray = '#59f4ff', '#ff81de', '#faf6ff', '#cdcdee'

def text(x,y,label,size,color=white,align='start',weight=400):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{align}">{html.escape(str(label))}</text>'

def rect(x,y,w,h,color,attrs=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}" {attrs}/>'

def city():
    rng = random.Random(77)
    s = [rect(0,0,1012,240,'url(#night)')]
    for i in range(88):
        x,y = rng.randrange(1012),rng.randrange(140)
        s.append(f'<circle cx="{x}" cy="{y}" r="{rng.choice([.7,1,1.5])}" fill="#d6d4ff" class="twinkle" style="animation-delay:-{i%7}s"/>')
    s.append('<circle cx="183" cy="111" r="102" fill="url(#glow)"/><circle cx="183" cy="111" r="61" fill="url(#sun)"/>')
    for j in range(8):
        s.append(rect(119,104+8*j,128,1+j*.47,'#48276c'))
    # Decorative city behind the data, in muted violet.
    for layer,col in enumerate(['#492f79','#292053','#151336']):
        x=0
        while x<1012:
            w=rng.randint(14,43)
            y=rng.randint(85+layer*26,156+layer*15)
            s.append(rect(x,y,w,224-y,col))
            if rng.random()<.5:
                s.append(rect(x+4,y-7,w-9,8,col))
                s.append(rect(x+9,y-22,1,22,col))
                s.append(rect(x+8,y-23,3,3,'#ff92e6','class="twinkle"'))
            for j in range(4,w-3,7):
                for k in range(y+6,205,10):
                    if rng.random()<.29:
                        s.append(rect(x+j,k,3,4,rng.choice(['#c785fe','#897cff','#619aed']),'opacity=".55"'))
            x+=w+rng.randint(1,4)
    # Each active week gets one foreground tower. Dates increase left to right.
    for i,c in enumerate(weeks):
        x=12+19*i
        if not c:
            s.append(rect(x,191,14,4,'#696395'))
            continue
        h=round(36+118*math.log1p(c)/math.log1p(max(weeks)))
        y=195-h
        col=cyan if c<max(weeks) else pink
        s.append(f'<g><title>Week ending {end-timedelta(days=(51-i)*7)}: {c} contributions</title>')
        s.append(rect(x,y,15,h,'#162549',f'stroke="{col}"'))
        s.append(rect(x-1,y-3,17,4,col))
        s.append(rect(x+7,y-15,1,13,col))
        s.append(f'<circle cx="{x+7.5}" cy="{y-15}" r="3" class="twinkle" fill="{col}"/>')
        for k in range(y+6,190,8):
            s.append(rect(x+3,k,9,4,col))
        s.append('</g>')
    # The train runs under the data. A stationary version is visible with reduced motion.
    s.extend([rect(0,197,1012,43,'#0b0a22'),rect(0,224,1012,2,cyan),rect(0,229,1012,1,'#7e58c5')])
    for j in range(0,1012,55):
        s.append(rect(j,230,8,10,'#61418d'))
    s.append('<g class="train" transform="translate(335 0)"><path fill="#c4beff" d="M0 221l19-18h272q18 0 37 18Z"/><path fill="#302956" d="M6 216l14-10h275l18 10Z"/>')
    for x in range(23,295,12):
        s.append(rect(x,207,8,7,cyan if x%60!=23 else '#615194'))
    s.append(rect(1,220,328,2,pink)+'<path d="M315 215h9l19 6h-20Z" fill="#e8ffff"/></g>')
    return ''.join(s)

def render(mobile):
    width=600 if mobile else 1012
    height=444 if mobile else 422
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" font-family="Consolas,Menlo,monospace">',"""
    <defs>
    <linearGradient id="night" x2="0" y2="1"><stop stop-color="#10112c"/><stop offset=".38" stop-color="#42266b"/><stop offset=".69" stop-color="#a54799"/><stop offset="1" stop-color="#171037"/></linearGradient>
    <linearGradient id="sun" x2="0" y2="1"><stop stop-color="#ffcf92"/><stop offset=".53" stop-color="#ff76ba"/><stop offset="1" stop-color="#dc52f3"/></linearGradient>
    <radialGradient id="glow"><stop stop-color="#ff5da0" stop-opacity=".95"/><stop offset="1" stop-color="#ff75c8" stop-opacity="0"/></radialGradient>
    <clipPath id="city"><rect width="1012" height="240"/></clipPath>
    </defs>
    <style>
    @keyframes ride{from{transform:translateX(-350px)}to{transform:translateX(1020px)}}
    @keyframes twinkle{0%,100%{opacity:.34}50%{opacity:1}}
    .train{animation:ride 12s linear -5s infinite}
    .twinkle{animation:twinkle 4.3s ease-in-out infinite}
    @media(prefers-reduced-motion:reduce){*{animation:none!important}}
    </style>""",rect(0,0,width,height,'#10112c','rx="16"')]
    s.append(text(24,36,'LAST 365 DAYS',18,cyan))
    s.append(text(width-24,36,'through '+str(end),18,gray,'end'))
    stats=[(sum(counts),'contributions'),(sum(c>0 for c in counts),'active days'),(best,'best streak (days)')]
    for i,(value,label) in enumerate(stats):
        x=(102+i*193 if mobile else 137+i*229)
        s.append(text(x,89,value,39,[white,cyan,pink][i],'middle',700))
        s.append(text(x,117,label,16 if mobile else 18,gray,'middle'))
    ly=169 if mobile else 82
    lx=24 if mobile else 720
    s.append(text(lx,ly-21,'Primary languages by repo',18,gray))
    for i,(lang,n) in enumerate(langs.most_common(2)):
        s.append(text(lx,ly+5+24*i,f'{lang[:14]}  {n/len(repos):.0%}',18,[cyan,pink][i]))
    if mobile:
        s.append(text(578,173,'52 weeks',20,pink,'end'))
        s.append(text(578,199,'oldest to newest',18,gray,'end'))
    scale=width/1012
    y=225 if mobile else 132
    s.append(f'<g transform="translate(0 {y}) scale({scale})"><g clip-path="url(#city)">{city()}</g></g>')
    if mobile:
        s.append(text(300,400,'Each lit tower marks an active week.',21,cyan,'middle'))
        s.append(text(300,428,'Taller towers mean more contributions.',20,white,'middle'))
    else:
        s.append(text(24,405,'52 weeks   /   Each lit tower marks an active week.',18,cyan))
        s.append(text(986,405,'Taller = more contributions',18,white,'end'))
    result=''.join(s)+'</svg>'
    ElementTree.fromstring(result)
    Path('assets/'+('activity-sm' if mobile else 'activity')+'.svg').write_text(result,encoding='utf8')

render(False)
render(True)
