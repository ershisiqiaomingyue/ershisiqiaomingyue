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
        sway = 5*sin(2*pi*t)
        return f'M-21 -24 C-45 -24 -31 {-60+sway:.2f} -50 {-54+sway:.2f} Q-55 {-52+sway:.2f} -55 {-46+sway:.2f}'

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
    <path d="M-29 -22 C-31 -40 -15 -38 0 -36 Q12 -35 19 -44 C36 -40 28 -17 14 -16 Q5 -16 -7 -15 C-21 -12 -29 -15 -29 -22Z" fill="url(#fur)" stroke="{edge}" stroke-width="1"/>
    <path d="M-27 -23Q-23 -36 -11 -30L-13 -18Q-23 -15 -27 -23" fill="#fcfdff"/>
    """)
    curve(lambda t: f'M22 -37 C4 -35 -4 {-54+3*sin(2*pi*t):.2f} -23 {-44+4*cos(2*pi*t):.2f} L-16 {-43+4*cos(2*pi*t):.2f} L-19 {-38+4*cos(2*pi*t):.2f} C-6 {-46+3*sin(2*pi*t):.2f} 6 -26 22 -31Z',
          'fill="url(#silk)" stroke="#285bbc" stroke-width=".8"',1.5)
    add(f"""
    <g><animateTransform attributeName="transform" type="rotate" values="-2 23 -37;1 23 -37;-2 23 -37" dur="1s" repeatCount="indefinite"/>
    <path d="M14 -45 Q17 -35 36 -39 Q38 -29 23 -31 Q14 -32 12 -38Z" fill="url(#silk)"/>
    <path d="M15 -55 Q13 -73 18 -69 L27 -62 Q32 -63 36 -62 Q44 -74 45 -67 L46 -54 Q54 -41 41 -38 Q27 -34 18 -41 Q10 -46 15 -55Z" fill="url(#fur)" stroke="{edge}" stroke-width="1.2"/>
    <path d="M18 -57L17 -66L24 -60Z M38 -60L43 -66L43 -57Z" fill="#f6b0b7"/>
    <ellipse cx="30" cy="-46" rx="4" ry="2" fill="#ffc8c5"/>
    <g transform="translate(36 -50)"><g>
    <animateTransform attributeName="transform" type="scale" values="1 1;1 1;1 .08;1 1;1 1" keyTimes="0;.77;.79;.81;1" dur="4.3s" repeatCount="indefinite"/>
    <ellipse rx="2.45" ry="3.45" fill="#19324f"/><circle cx=".7" cy="-1.4" r=".9" fill="white"/></g></g>
    <path fill="#c6858b" d="M45 -47q5 -2 4 1q-2 3 -4 -1"/>
    <path fill="none" stroke="#637391" stroke-width="1" d="M46 -44q-2 3 -5 1"/>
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
