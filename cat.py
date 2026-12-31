"""Hand-drawn shoreline sprites, at three SVG units per pixel."""
from collections import defaultdict

COLORS = dict(w='#fffaf0', p='#ece8fc', s='#c5c4eb', d='#999ecb',
              x='#ffacb7', k='#182346', r='#e27786', b='#153aaf',
              a='#2764ff', l='#73bcff', o='#4e6087')

HEAD = (
    'ww        ww',
    'wxw      wxw',
    'wxxwwwwwwxxw',
    'wpwwwwwwwwww',
    'pwwwwwwwwwwww',
    'pwwwwkwwwwwkw',
    'pwwwwkwwwwwkw',
    'ppwxxwwwrwwww',
    ' pwwwwwwwwww',
    '  ppwwwwwww',
)
BODY = (
    '   wwwwwwwwwwwwwww',
    '  wwwwwwwwwwwwwwwww',
    ' wwwwwwwwwwwwwwwwwww',
    ' wwwwwwwwwwwwwwwwwwp',
    ' wwwwwwwwwwwwwwwwwwp',
    ' pwwwwppppppppwwwwp',
    '  ppppsssssssspppp',
)
TAIL = ('  wwww',' wwwwpw','wws  pww','ps    pw','      pww','       pw','       ppw','        ppw')
BIB = ('laa',' alaaa',' baalllaaaa','  bbaaaaaaaa','    bbbbbbb')


def frame(i, dark, seated=False):
    grid = {}

    def stamp(x, y, rows):
        for v, row in enumerate(rows):
            for u, c in enumerate(row):
                if c != ' ':
                    grid[x+u, y+v] = c

    if seated:
        stamp(10, 10, ('   wwwwwwwwww','  wwwwwwwwwwww',' wwwwwwwwwwwwwp',
              ' wwwwwwwwwwwwwp','pwwwpwwwwwwpwwwp','pwwwpwwwwwwpwwwp',
              'pwwppwwwwwwppwwp','pwwppwwpwwwppwwp','pppppwwpwwwppppp',
              ' spppwwpwwwppps','   pwwwspwwwp','   wwww wwww','   pppp pppp'))
        stamp(7, 18, ('  wwwww',' wwwwwwww','pwwwwwwwwww',' pppppppppp','  sssssss'))
        stamp(12, 8, ('aaaaaaaaaaaa','baalllllllab',' bbaaaaaabb','   bbbbbb'))
        stamp(12, 0, [row[:5]+row[6:] for row in HEAD[:5]] +
              ['pwwkwwwwkwww','pwwkwwwwkwww','pwxxwrwwxxww',' pwwwwwwwww','  pppwwwww'])
    else:
        lift = int(i%8 in (0,1,7))
        def leg(front, far):
            # Planted paws travel back by about 8 pixels per half stride.
            k = (i+8*far+7*front)%16
            dx = (4,3,2,1,0,-1,-2,-3,-4,-4,-3,-2,0,2,3,4)[k]
            up = (0,0,0,0,0,0,0,0,0,1,2,3,3,3,2,1)[k]
            root = 25 if front else 11
            for j in range(7-up):
                u = j/(6-up)
                bend = (-1 if front else 1)*4*u*(1-u)
                stamp(root+round(dx*u+bend)-1, 16+j, ['ddd' if far else 'pww'])
            stamp(root+dx-1,21-up,['dddd','dddd'] if far else ['pwww','pppp'])
        leg(False,True)
        leg(True,True)
        stamp(0,6+int(i in range(5,12)),TAIL)
        stamp(8,11-lift,BODY)
        leg(False,False)
        leg(True,False)
        y=1-lift
        stamp(22,y,HEAD)
        stamp(20,y+7,["aaa","aaa","baa"])
        stamp(21,y+7,BIB)
        for x in range(11):
            dy = (0,0,0,1,1,2,2,3,3,3,4)[x]
            wave = int((i-x//2)%16<7 and x<7)
            stamp(11+x,y+5+dy-wave,['l','a','b'])
    if not dark:
        for x,y in list(grid):
            for dx,dy in ((0,1),(0,-1),(1,0),(-1,0)):
                grid.setdefault((x+dx,y+dy),'o')
    paths=defaultdict(list)
    for x,y in sorted(grid,key=lambda p:(p[1],p[0])):
        c=grid[x,y]
        if grid.get((x-1,y))==c:
            continue
        w=1
        while grid.get((x+w,y))==c:
            w+=1
        paths[c].append(f'M{x} {y}h{w}v1h-{w}Z')
    return ''.join(f'<path fill="{COLORS[c]}" d="{"".join(parts)}"/>' for c,parts in paths.items())


def cat(dark):
    # 17 seconds on the move, one second seated at each end.
    parts=['<g transform="translate(-52 -69) scale(3)" shape-rendering="crispEdges">',
           '<g><animate attributeName="display" values="inline;none" keyTimes="0;0.944444444" calcMode="discrete" dur="18s" repeatCount="indefinite"/>']
    for i in range(16):
        parts.append(f'<g visibility="hidden"><animate attributeName="visibility" calcMode="discrete" values="visible;hidden" keyTimes="0;0.0625" begin="{(i-16)*.046875}s" dur=".75s" repeatCount="indefinite"/>{frame(i,dark)}</g>')
    parts.append(f'</g><g display="none"><animate attributeName="display" values="none;inline" keyTimes="0;0.944444444" calcMode="discrete" dur="18s" repeatCount="indefinite"/>{frame(0,dark,True)}</g></g>')
    return ''.join(parts)
