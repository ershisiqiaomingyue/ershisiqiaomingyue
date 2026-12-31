"""Continuous SVG poses. Each one-second step cycle advances 1082 / 17 units."""
from math import sin, cos, pi


def cat(dark):
    edge = '#677fa5' if not dark else '#8c9ebf'
    parts = [f"""
    <defs>
      <linearGradient id="fur" x2=".1" y2="1">
        <stop stop-color="#fffefa"/><stop offset=".62" stop-color="#fff"/>
        <stop offset="1" stop-color="#dae4fa"/>
      </linearGradient>
      <linearGradient id="silk" x2=".2" y2="1">
        <stop stop-color="#60caff"/><stop offset=".5" stop-color="#3578ff"/>
        <stop offset="1" stop-color="#153dac"/>
      </linearGradient>
    </defs>
    <g stroke-linecap="round" stroke-linejoin="round">
    <ellipse cy="1" rx="39" ry="3" fill="#30549b" opacity=".25"/>
    <g opacity="1"><animate attributeName="opacity" values="1;1;0;0;1;1" keyTimes="0;.944444;.966667;.977778;.999;1" dur="18s" repeatCount="indefinite"/>
    """]
    add = parts.append

    def curve(fn, style, duration=1):
        poses = [fn(i/32) for i in range(32)]
        poses.append(poses[0])
        add(f'<path {style} d="{poses[0]}"><animate attributeName="d" values="{";".join(poses)}" dur="{duration}s" repeatCount="indefinite"/></path>')

    def tail(t):
        sway = 3*sin(2*pi*t)
        return f'M-21 -23 C-44 -23 -31 {-50+sway:.2f} -48 {-50+sway:.2f} Q-56 {-50+sway:.2f} -56 {-42+sway:.2f}'

    curve(tail, f'fill="none" stroke="{edge}" stroke-width="10"', 2.25)
    curve(tail, 'fill="none" stroke="#f9fbff" stroke-width="8"', 2.25)

    def leg(front, far):
        # Feet travel backwards at the shore speed while planted. During
        # swing, a sinusoidal correction eases the paw into the next contact.
        def pose(t):
            u = (t + .5*far + .39*front) % 1
            x = (15 if front else -18) + (3 if far else 0)
            travel = 1082/17
            dx = (.25-u)*travel
            lift = 0
            if u > .5:
                f = (u-.5)*2
                dx += travel*(f-sin(2*pi*f)/(2*pi))
                lift = 8*sin(pi*f)**2
            paw = x+dx
            elbow = x+.43*dx+(-4 if front else 5)
            y = -3-lift
            return (f'M{x-6} -25 Q{elbow-5:.2f} -14 {paw-4:.2f} {y-2:.2f} '
                    f'Q{paw-5:.2f} {y+3:.2f} {paw:.2f} {y+3:.2f} '
                    f'H{paw+5:.2f} C{paw+10:.2f} {y+3:.2f} {paw+8:.2f} {y-3:.2f} {paw+4:.2f} {y-3:.2f} '
                    f'Q{elbow+5:.2f} -15 {x+6} -26 Z')
        fill = '#becde7' if far else 'url(#fur)'
        curve(pose,f'fill="{fill}" stroke="{edge}" stroke-width="1.1"')

    for far in (True,False):
        leg(False,far)
        leg(True,far)
    add(f"""
    <g><animateTransform attributeName="transform" type="translate" values="0 0;0 -.55;0 -1.1;0 -.55;0 0" dur=".5s" repeatCount="indefinite"/>
    <path d="M-28 -20 Q-28 -33 -19 -34 L9 -34 Q17 -36 20 -40 Q30 -28 22 -17 Q19 -13 8 -13 H-19 Q-28 -13 -28 -20Z" fill="url(#fur)" stroke="{edge}" stroke-width="1"/>
    """)
    curve(lambda t: f'M16 -33 C1 -33 -6 {-46+3*sin(2*pi*t):.2f} -24 {-41+3*cos(2*pi*t):.2f} L-19 {-38+3*cos(2*pi*t):.2f} L-23 {-34+3*cos(2*pi*t):.2f} C-7 {-39+3*sin(2*pi*t):.2f} 0 -24 16 -26Z',
          'fill="url(#silk)" stroke="#285bbc" stroke-width=".8"',1.5)
    add(f"""
    <g><animateTransform attributeName="transform" type="rotate" values="-2 23 -37;1 23 -37;-2 23 -37" dur="1s" repeatCount="indefinite"/>
    <path d="M9 -34 L11 -57 Q11 -62 15 -59 L22 -53 Q27 -54 32 -53 L39 -60 Q42 -62 42 -57 L43 -42 Q51 -29 36 -26 Q11 -24 9 -34Z" fill="url(#fur)" stroke="{edge}" stroke-width="1.3"/>
    <path d="M14 -49L14 -56L20 -51Z M34 -51L39 -56L39 -49Z" fill="#ffadae"/>
    <g transform="translate(32 -40)"><g>
    <animateTransform attributeName="transform" type="scale" values="1 1;1 1;1 .08;1 1;1 1" keyTimes="0;.77;.79;.81;1" dur="4.3s" repeatCount="indefinite"/>
    <g fill="#192849"><ellipse cx="-7" rx="2" ry="3"/><ellipse cx="7" rx="1.8" ry="3"/></g></g></g>
    <path fill="#ed9396" d="M30 -35Q33 -36 36 -35L33 -32Z"/>
    <path d="M9 -35Q18 -27 34 -29L32 -22Q17 -20 6 -29Z" fill="url(#silk)"/>
    </g></g></g>
    <g opacity="0">
    <animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;.944444;.966667;.977778;.999;1" dur="18s" repeatCount="indefinite"/>
    <g fill="url(#fur)" stroke="{edge}" stroke-width="1.2">
    <path d="M-14 -30 Q-23 -15 -13 -6Q-19 1 -4 0L0 -13L4 0Q19 1 13 -6Q23 -15 14 -30Z"/>
    <path d="M-18 -48L-19 -64Q-18 -69 -9 -58Q0 -61 9 -58Q18 -69 19 -64L18 -48Q25 -30 0 -30Q-25 -30 -18 -48Z"/>
    </g><path fill="url(#silk)" d="M-16 -35Q0 -27 16 -35L16 -28Q0 -20 -16 -28Z"/>
    <g fill="#23395a"><circle cx="-8" cy="-44" r="2.5"/><circle cx="8" cy="-44" r="2.5"/></g>
    <path fill="#f29a9f" d="M-3 -41h6L0 -38Z M-16 -54v-8l6 6Z M16 -54v-8l-6 6Z"/>
    </g></g>""")
    return ''.join(parts)
