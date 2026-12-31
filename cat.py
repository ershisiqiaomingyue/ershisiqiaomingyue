"""Draw a small running cat one pixel at a time. Coordinates in sprite pixels."""
from math import sin,cos,pi,floor
from collections import defaultdict

def frame(i, dark):
    grid={}
    def dot(x,y,c):
        grid[round(x),round(y)]=c
    def oval(x,y,w,h,c):
        for u in range(floor(x-w),int(x+w)+1):
            for v in range(floor(y-h),int(y+h)+1):
                if ((u-x)/w)**2+((v-y)/h)**2<=1:dot(u,v,c)
    def stroke(c,r,*points):
        for (x,y),(u,v) in zip(points,points[1:]):
            for j in range(11):oval(x+(u-x)*j/10,y+(v-y)*j/10,r,r,c)
    t=i*pi/8
    h=13+round(1.3*sin(t))
    # Tail follows the spine with a slight delay, ending in a raised hook.
    ty=7+round(2*sin(t-.9))
    stroke('s',1.55,(13,h+1),(10,h),(8,ty+2),(6,ty),(3,ty),(1,ty+2))
    stroke('w',1.13,(12,h),(10,h-1),(8,ty+1),(6,ty-1),(3,ty-1),(1,ty+1))
    # Key poses: extended flight, landing, recoil, gathered flight, push-off.
    hind=[(6,2,2,6),(6,2,3,7),(7,3,6,8),(8,4,10,8),(11,4,14,7),(13,4,16,6),(15,3,18,5),(16,3,20,6),(16,3,19,7),(15,4,17,9),(13,5,14,9),(11,5,11,10),(9,5,8,10),(8,4,5,10),(7,3,3,9),(6,2,2,7)]
    fore=[(25,3,30,6),(25,4,29,7),(24,4,27,8),(23,4,24,8),(21,4,21,8),(20,4,18,8),(19,4,16,7),(19,3,16,6),(20,3,17,5),(21,4,19,6),(22,4,21,7),(22,5,23,7),(23,5,26,7),(24,4,28,6),(25,3,30,5),(26,3,31,5)]
    def leg(back,far):
        k=(i+(3 if far else 0))%16
        u,v,x,y=(hind if back else fore)[k]
        if far:x+=1 if back else -2
        c='d' if far else 's'
        root=12 if back else 22
        foot=min(22,h+y)
        stroke(c,1.5,(root,h),(u,h+v),(x,foot))
        oval(x+1,foot,2,1.25,c)
        if not far:
            stroke('p',1.05,(root,h-1),(u,h+v-1),(x,foot-1))
            oval(x+1,foot-1,1.7,1,'w')
    leg(True,True);leg(False,True)
    oval(17,h,8.7,3.8,'s')
    oval(12,h,4.7,4,'s')
    leg(True,False);leg(False,False)
    oval(17,h-1,8.8,3.4,'p')
    oval(13,h-1,4.8,3.2,'p')
    oval(20,h-2,6,2.4,'w')
    oval(11,h-2,2,.95,'w')
    oval(22,h-3,4.5,4.5,'w')
    # A billowing scarf with a darker underside.
    wave=round(1.3*cos(t))
    stroke('b',1.65,(24,h-3),(17,h-4),(14,h-8+wave),(12,h-8+wave))
    stroke('a',1,(22,h-4),(17,h-5),(14,h-9+wave),(12,h-9+wave))
    oval(24,h-6,3,3,'b')
    # Head, pointed ears, blush, muzzle and catchlight.
    y=h-13
    rows=[
    '  w       w   ',
    ' ww      ww   ',
    ' wxw    wxxw  ',
    ' wxxwwwwxxxw  ',
    ' wwwwwwwwwww  ',
    ' pwwwwwwwwwww ',
    ' pwwwwwwkwwww ',
    ' pwwwwwwkwwwwr',
    ' spwwwxxwwwww ',
    '  spwwwwwwww  ',
    '   sspppppp   ',
    ]
    for j,row in enumerate(rows):
        for x,c in enumerate(row):
            if c!=' ':dot(x+23,y+j,'w' if i==6 and j==6 and c=='k' else c)
    oval(24,h-5,3,3,'b')
    stroke('b',1.52,(23,h-5),(26,h-2),(31,h-2))
    stroke('a',.96,(24,h-5),(27,h-3),(31,h-3))
    dot(32,h-3,'l')
    colors=dict(w='#fff9ed',p='#eee8f6',s='#c1bde2',d='#a9a6cc',x='#f9aaa3',k='#1c2244',r='#ea858b',b='#1436b8',a='#2764ff',l='#88baff',o='#415481')
    if not dark:
        for x,y in list(grid):
            for dx,dy in ((0,1),(0,-1),(1,0),(-1,0)):
                grid.setdefault((x+dx,y+dy),'o')
    paths=defaultdict(list)
    for x,y in sorted(grid,key=lambda p:(p[1],p[0])):
        c=grid[x,y]
        if grid.get((x-1,y))==c:continue
        w=1
        while grid.get((x+w,y))==c:w+=1
        paths[c].append(f'M{x} {y}h{w}v1h-{w}Z')
    return ''.join(f'<path fill="{colors[c]}" d="{"".join(parts)}"/>' for c,parts in paths.items())

def cat(dark):
    parts=['<g transform="translate(-55 -72) scale(3)" shape-rendering="crispEdges">']
    for i in range(16):
        parts.append(f'<g visibility="hidden"><animate attributeName="visibility" calcMode="discrete" values="visible;hidden" keyTimes="0;0.0625" begin="{(i-16)*.045:.3f}s" dur=".72s" repeatCount="indefinite"/>{frame(i,dark)}</g>')
    return ''.join(parts)+'</g>'
