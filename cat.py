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
    # Diagonal trot. Seven stance intervals of ~1 pixel each at 3x
    # match the shoreline speed (62.6 SVG units per second).
    t=i*pi/8
    lift=round(sin(t)**2)
    def leg(front,far):
        k=(i+8*(front!=far))%16
        x=25 if front else 10
        dx=[4,3,2,1,0,-1,-2,-3,-4,-4,-3,-2,0,2,4,5][k]
        up=[0,0,0,0,0,0,0,0,0,1,2,3,3,3,2,1][k]
        if far:x+=-1 if not front else 0
        # Elbows point back, hocks point forward through the swing.
        mid=x+dx*.55+(-1 if front else 1)
        foot=x+dx
        shade='d' if far else 's'
        stroke(shade,1.55,(x,15-lift),(mid,18-up*.45),(foot,22-up))
        oval(foot+1,22-up,2,1,shade)
        if not far:
            stroke('p',1.18,(x,15-lift),(mid,18-up*.45),(foot,21-up))
            oval(foot+1,21.5-up,1.7,.85,'w')
    leg(False,True)
    leg(True,True)
    # Raised curling tail, well separated from the scarf.
    ty=round(sin(t))
    tail=[(10,14-lift),(7,12+ty),(6,8+ty),(4,6+ty),(2,6+ty),(0,8+ty)]
    stroke('s',1.55,*tail)
    stroke('w',1.15,*[(x,y-.6) for x,y in tail])
    oval(17,14-lift,10,4,'s')
    leg(False,False)
    leg(True,False)
    oval(16.5,13.5-lift,9.4,3.4,'p')
    oval(12,13-lift,4.3,3.2,'w')
    oval(19,12.5-lift,6.6,2,'w')
    oval(24,12-lift,3.7,4,'w')
    # A narrow ribbon behind the jaw.
    wave=round(cos(t))
    stroke('b',1.18,(24,11-lift),(19,10-lift),(15,7+wave),(12,7+wave))
    stroke('a',.85,(22,9-lift),(16,6+wave),(12,6+wave))
    rows=[
        '  w      w   ',
        ' ww     ww   ',
        ' wxw   wxw   ',
        ' wxxwwwxxw   ',
        ' wwwwwwwwww  ',
        ' pwwwwwwwww  ',
        ' pwwwwwkwwww ',
        ' pwwwwwkwwwr ',
        ' spwwxxwwww  ',
        '  ppwwwwww   ',
        '   sssppp    ',
    ]
    for j,row in enumerate(rows):
        for x,c in enumerate(row):
            if c!=' ':dot(23+x,1+j-lift,c)
    stroke('b',1.36,(22,9-lift),(25,12-lift),(30,12-lift))
    stroke('a',.8,(22,8-lift),(26,11-lift),(30,11-lift))
    colors=dict(w='#fff9ed',p='#eee8f6',s='#c1bde2',d='#aaaacb',x='#f9aaa3',k='#1c2244',r='#ea858b',b='#1436b8',a='#2764ff',l='#88baff',o='#50628c')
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
