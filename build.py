from datetime import date
from collections import Counter
from pathlib import Path
from math import sin,cos,pi
import json,re,base64,random,subprocess,html
from urllib.request import urlopen

user='ershisiqiaomingyue'
repos=['ClashLite/Clash-Lite']+[user+'/'+n for n in ('Rain-Ui','Daylight','liquid-glass-compose')]
def fetch():
    # Use only the same anonymous calendar visible to profile visitors.
    raw=urlopen('https://github.com/users/'+user+'/contributions',timeout=40).read().decode()
    cells=re.findall(r'data-date="([\d-]+)"[^>]*data-level="(\d)"[^>]*>.*?<tool-tip[^>]*>\s*(No|[\d,]+) contribution',raw,re.S)
    days=sorted((d,int(l),int(n.replace(',','')) if n!='No' else 0) for d,l,n in cells)
    assert 360<=len(days)<=372 and len(set(d for d,_,_ in days))==len(days)
    totals=Counter()
    for repo in repos:
        totals.update(json.loads(subprocess.check_output(['gh','api','repos/'+repo+'/languages'])))
    assert totals.total()>0
    return days,totals

def render(mode,days,langs):
    dark=mode=='dark'
    rng=random.Random(24)
    bg,ink,line,glow=('#071d3b','#fff6e5','#345477','#ffe5ae') if dark else ('#fffcf8','#0d2852','#b4cce6','#286ad2')
    shades=('#17345b','#25558e','#347cc5','#65b6ff','#c2e8ff') if dark else ('#e3eefb','#b9d9ff','#7bbaff','#408df7','#1257cc')
    data=base64.b64encode(Path('assets/'+mode+'.png').read_bytes()).decode()
    out=[]
    a=out.append
    a(f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1254" height="1254" viewBox="0 0 1254 1254">
    <title>朝花夕拾 · Moonlight — {days[0][0]} — {days[-1][0]}</title>
    <defs><image id="scene" width="1254" height="1254" xlink:href="data:image/png;base64,{data}"/>
    <linearGradient id="fade" x2="0" y2="1"><stop stop-color="{bg}" stop-opacity="0"/><stop offset="1" stop-color="{bg}"/></linearGradient>
    <linearGradient id="area" x2="0" y2="1"><stop stop-color="#529fff" stop-opacity=".4"/><stop offset="1" stop-color="#529fff" stop-opacity="0"/></linearGradient></defs>
    <rect width="1254" height="1254" fill="{bg}"/>
    <svg width="1254" height="515" viewBox="0 0 1254 515" overflow="hidden"><use xlink:href="#scene"/></svg>
    <rect y="460" width="1254" height="56" fill="url(#fade)"/>''')
    def txt(x,y,s,size=23,anchor='start',weight=500,color=ink):
        a(f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{anchor}" font-family="Segoe UI,Arial,sans-serif" font-weight="{weight}" font-size="{size}">{html.escape(s)}</text>')
    def rect(x,y,w,h,c,r=0):
        a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')
    def move(kind,values,dur,begin=0):
        a(f'<animateTransform attributeName="transform" type="{kind}" values="{values}" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>')
    # Foreground willow shoots pivot independently around their stems.
    for x,h in [(12,155),(44,118),(85,82),(177,36),(277,39),(402,74),(438,108),(470,57)]:
        a(f'<g transform="translate({x} 0)"><g fill="{("#49708c" if dark else "#668fac")}" opacity=".85">')
        move('rotate','-4;5;2;-4',5+x%4,-x%5-5)
        a(f'<path d="M0 0 Q -8 {h//2} 4 {h}" fill="none" stroke="currentColor" stroke-width="1"/>')
        for j in range(0,h,12):
            a(f'<path transform="translate({-3+int(7*(j/h)**2)} {j}) scale({1 if j%24 else -1} 1)" d="M0 0 Q15 8 9 27 Q8 14 0 0"/>')
        a('</g></g>')
    for i in range(18):
        x=rng.randrange(10,1150); y=rng.randrange(40,315)
        a(f'<g opacity=".85"><animateMotion path="M{x} {y} q-46 50 16 104 t30 102" dur="{6+i%6}s" begin="-{i}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;.9;.7;0" dur="{6+i%6}s" begin="-{i}s" repeatCount="indefinite"/><g>')
        move('rotate','0;360',3+i%5)
        a('<path fill="#ffcbc5" d="M-5 0Q-1 -6 6 -2Q3 5 -5 0"/></g></g>')
    for i in range(26):
        x=rng.randint(540,1225);y=rng.randint(374,486)
        a(f'<ellipse cx="{x}" cy="{y}" rx="1" ry="2" fill="none" stroke="{glow}" opacity="0"><animate attributeName="rx" values="1;35" dur="4s" begin="-{i*.37:.2f}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;.68;0;0" dur="4s" begin="-{i*.37:.2f}s" repeatCount="indefinite"/></ellipse>')
    for y in (516,620,811):rect(44,y,1166,1,line)
    pct=lambda n:f'{100*langs[n]/langs.total():.1f}%'
    colors=['#ff865e','#ae8aff','#409bff','#63c45b','#36bf93','#fa634c']
    for i,(name,sym) in enumerate(zip(['Rust','Kotlin','TypeScript','Android','Vue','Git'],['R','K','TS','','V',''])):
        x=48+199*i;c=colors[i]
        a(f'<g transform="translate({x} 566)" fill="{c}">')
        if i==0:
            for k in range(16):a(f'<path transform="rotate({k*22.5})" d="M0 -23l5 8h-10Z"/>')
            a(f'<circle r="16" fill="{bg}" stroke="{c}" stroke-width="4"/>')
        if i==1:a('<path d="M-18 -18H18L0 0L18 18H-18Z"/><path fill="#fa797e" d="M-18 -18H18L-18 12Z"/>')
        if i==2:rect(-19,-19,38,38,'#247de1',4)
        if i==3:a(f'<path d="M-22 10a22 22 0 0 1 44 0Z"/><path stroke="{c}" stroke-width="2" d="M-11 -7l-6 -11M11 -7l6 -11"/><circle cx="-10" r="2" fill="{bg}"/><circle cx="10" r="2" fill="{bg}"/>')
        if i==4:a('<path d="M-23 -17H-6L0 -7L6 -17H23L0 21Z"/><path fill="#345371" d="M-14 -17H-6L0 -7L6 -17H14L0 7Z"/>')
        if i==5:a('<path d="M0 -22L22 0L0 22L-22 0Z"/><path stroke="white" stroke-width="3" fill="none" d="M-9 -13L9 5M-2 -6V10"/><g fill="white"><circle cx="-2" cy="-6" r="3"/><circle cx="-2" cy="10" r="3"/><circle cx="9" cy="5" r="3"/></g>')
        if i in (0,2):txt(0,8,sym,21,'middle',800,c if not i else 'white')
        txt(33,0 if name in langs else 8,name,23,'start',600)
        if name in langs:txt(33,26,pct(name),19,'start',500,shades[3])
        a('</g>')
    total=sum(n for _,_,n in days)
    txt(44,675,f'{total:,}',44,weight=700);txt(190,674,'contributions',26)
    rect(641,642,1,145,line)
    txt(685,673,'Languages',29,weight=600)
    vals=[langs[k] for k in ('Rust','Kotlin','TypeScript')]
    vals.append(langs.total()-sum(vals))
    x=685
    for i,(n,k,c) in enumerate(zip(vals,['Rust','Kotlin','TS','Other'],colors[:3]+['#8599b8'])):
        w=round(524*n/langs.total(),2)
        rect(x,704,w,18,c,3);x+=w
        rect(685+i*135,748,10,10,c,5)
        txt(702+i*135,760,k,18)
        txt(702+i*135,784,f'{100*n/langs.total():.1f}%',18)
    start=date.fromisoformat(days[0][0]);offset=(start.weekday()+1)%7
    weeks=(len(days)+offset+6)//7
    sums=[0]*weeks
    for i,(_,_,n) in enumerate(days):sums[(i+offset)//7]+=n
    for j in range(3):
        ridge=" ".join(f"{x},{int(747+j*18+16*sin(x/73+j)+5*sin(x/22)+rng.randrange(6))}" for x in range(45,611,5))
        a(f'<polygon points="45,793 {ridge} 610,793" fill="#669adc" opacity=".12"/>')
    pts=[(45+565*i/(weeks-1),786-88*n/max(1,max(sums))) for i,n in enumerate(sums)]
    p='M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)
    a(f'<path d="{p} V791 H45Z" fill="url(#area)"/><path d="{p}" stroke="{glow}" stroke-width="2.5" fill="none" pathLength="1" stroke-dasharray="1"><animate attributeName="stroke-dashoffset" from="1" to="0" dur="2s"/></path>')
    step=1172/weeks
    def pos(x,y):return 42+x*step+step/2,884+y*23
    last=-4
    for i,(d,l,n) in enumerate(days):
        col,row=divmod(i+offset,7);x,y=pos(col,row)
        if d.endswith('-01') and col-last>=3 and col<weeks-1:
            txt(int(x)-8,850,date.fromisoformat(d).strftime('%b'),20)
            last=col
        rect(round(x-9,2),y-9,18,18,shades[l],3)
    # A closed serpentine path reserves the first column for the return.
    route=[(0,0)]+[(x,y) for y in range(5) for x in (range(1,weeks) if y%2==0 else range(weeks-1,0,-1))]
    for x in range(weeks-1,0,-1):
        route.extend([(x,y) for y in ((5,6) if (weeks-1-x)%2==0 else (6,5))])
    if route[-1][1]==6:route.append((0,6))
    route+=[(0,y) for y in range(5,0,-1)]
    assert all(abs(x-u)+abs(y-v)==1 for (x,y),(u,v) in zip(route,route[1:]+route[:1]))
    length=sum(step if x!=u else 23 for (x,y),(u,v) in zip(route,route[1:]+route[:1]))
    elapsed=0
    for (x,y),(u,v) in zip(route,route[1:]+route[:1]):
        i=x*7+y-offset
        if 0<=i<len(days) and days[i][2]:
            cx,cy=pos(x,y)
            delay=elapsed/length*len(route)*.14-1.4
            a(f'<rect x="{cx-9:.2f}" y="{cy-9}" width="18" height="18" rx="3" fill="{shades[0]}" opacity="0"><animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.002;.055;.085;1" dur="{len(route)*.14:.2f}s" begin="{delay:.2f}s" repeatCount="indefinite"/></rect>')
        elapsed+=step if x!=u else 23
    path='M'+' L'.join('%.2f %.2f'%pos(*pt) for pt in route)+' Z'
    a(f'<defs><path id="track" d="{path}"/></defs>')
    for k in range(9,-1,-1):
        size=19-k
        a(f'<g><animateMotion dur="{len(route)*.14:.2f}s" begin="-{(10-k)*.14:.2f}s" rotate="auto" repeatCount="indefinite"><mpath xlink:href="#track"/></animateMotion>')
        rect(-size/2,-size/2,size,size,('#ffe398' if dark else '#fc723c') if k==0 else ('#63eddf' if dark else '#047a86'),4)
        if not k:a('<path d="M4 -6v4M4 2v4" stroke="#12284a" stroke-width="3"/>')
        a('</g>')
    for i in range(8):
        a(f'<path d="M0 0l1 4 4 1-4 1-1 4-1-4-4-1 4-1Z" transform="translate({450+48*i} {1090+int(12*sin(i))})" fill="{glow}"><animate attributeName="opacity" values="0;1;0" dur="3s" begin="-{i*.6}s" repeatCount="indefinite"/></path>')
    top=1032 if dark else 1050
    a(f'<svg y="1038" width="1254" height="216" viewBox="0 {top} 1254 {1254-top}" preserveAspectRatio="none" overflow="hidden"><use xlink:href="#scene"/><svg width="355" height="{1254-top}" y="{top}" viewBox="0 {top} 355 {1254-top}" overflow="hidden"><use xlink:href="#scene" transform="translate(710 0) scale(-1 1)"/></svg></svg>')
    a(f'<g fill="{ink}" opacity=".84">')
    move("translate","520 1183;690 1183;520 1183",58)
    a('<path d="M-32 -5Q0 0 32 -5L24 1H-24ZM-16 -16Q0 -25 16 -16ZM-12 -16h2v13h-2ZM10 -16h2v13h-2Z"/><circle cy="-9" r="3" fill="#ffbd57"/><path d="M-34 5H34M-21 8H18" stroke="#91bcdf"/></g>')
    a('<rect y="-1110" transform="scale(1 -1)" width="1254" height="73" fill="url(#fade)"/>')
    rect(32,1218,1190,1,line)
    # Feet stay on the shore. Mirror at the two stationary turnaround points.
    a('<g id="walk"><animateTransform attributeName="transform" type="translate" values="86 1216;1168 1216;1168 1216;86 1216;86 1216" keyTimes="0;.48;.5;.98;1" dur="36s" repeatCount="indefinite"/><g id="face"><animateTransform attributeName="transform" type="scale" values="1 1;-1 1;1 1;1 1" keyTimes="0;.49;.99;1" calcMode="discrete" dur="36s" repeatCount="indefinite"/>')
    for i in range(3):
        a(f'<path fill="{glow}" transform="translate({-60-10*i} {-10-9*i})" d="M0 -6L2 -1L6 0L1 2L0 6L-1 1L-6 0L-1 -1Z"><animate attributeName="opacity" values="0;1;0" dur="1.2s" begin="-{i*.4}s" repeatCount="indefinite"/></path>')
    a('<g stroke="#142858" stroke-width="2" stroke-linejoin="round" fill="#fffaf1">')
    for i,(x,phase) in enumerate([(-20,1),(15,-1),(-18,-1),(18,1)]):
        a(f'<g transform="translate({x} -15)"><g>')
        move('translate',f'{-6*phase} 0;0 {-5 if phase==1 else 0};{6*phase} 0;0 {-5 if phase==-1 else 0};{-6*phase} 0',.64)
        a(f'<path fill="{("#bacbe2" if i<2 else "#fffaf1")}" d="M-5 -6H5V8H9V15H-5Z"/></g></g>')
    a('<g>');move('translate','0 0;0 -2;0 0',.32)
    a('<g transform="translate(-23 -24)"><g>');move('rotate','-15;9;-15',1.6)
    a('<path d="M0 6H-11V0H-17V-15H-22V-20H-29V-14H-36V-24H-31V-29H-18V-25H-10V-7H0Z"/></g></g>')
    a('<path d="M-27 -12V-27H-21V-32H20V-11H-14V-8H-27Z"/><path d="M10 -31V-57H16V-52H21V-48H32V-53H37V-58H41V-40H46V-29H40V-25H16V-29Z"/>')
    a('<path stroke="none" fill="#fba5aa" d="M13 -52v8h6ZM38 -52v8h-5Z"/><path fill="#122347" stroke="none" d="M23 -41h4v6h-4zm14 0h4v6h-4z"/><path stroke="#f39698" d="M31 -34h4"/>')
    a('<path fill="#2965fb" d="M8 -34L32 -27L29 -20L5 -27Z"/><g transform="translate(9 -29)"><g>')
    move('rotate','-6;8;-6',.85)
    a('<path fill="#407cff" d="M0 0L-14 -2L-25 -8L-34 -6L-30 -14L-18 -14L-10 -9H0Z"/></g></g></g></g></g></g></svg>')
    Path(mode+'.svg').write_text('\n'.join(out),encoding='utf8')

if __name__=='__main__':
    days,langs=fetch()
    print(len(days),sum(n for d,l,n in days),langs)
    for mode in ['light','dark']:render(mode,days,langs)
