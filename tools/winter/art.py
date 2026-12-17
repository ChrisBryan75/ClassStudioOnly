"""Winter (L'hiver) artwork: snowflakes, mittens, penguins. Returns SVG strings."""
import math, random, urllib.parse

NAVY = '#1b3f66'

def uri(svg):
    # compact data URI usable inside url('...')
    s = urllib.parse.quote(svg, safe="/:=;,-_.!~*()@ '\"")
    s = s.replace("'", "%27").replace('"', "'")
    return "url(\"data:image/svg+xml," + s + "\")"

def flake_def(fid='f', stroke='#fff', sw=1.6):
    arm = ('<path d="M0 0V-10M0-6.5l-3-3M0-6.5l3-3M0-3.4l-2-2M0-3.4l2-2"/>')
    g = ''.join(f'<g transform="rotate({k*60})">{arm}</g>' for k in range(6))
    return f'<g id="{fid}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round">{g}</g>'

def scatter(n, w, h, seed, sizes=(.5, 1.6), ops=(.35, .9), edge='#fff', margin=0):
    r = random.Random(seed); out = []
    for _ in range(n):
        x = r.uniform(margin, w - margin); y = r.uniform(0, h)
        s = r.uniform(*sizes); rot = r.uniform(0, 60); o = r.uniform(*ops)
        out.append(f'<use href="#f" transform="translate({x:.0f} {y:.0f}) rotate({rot:.0f}) scale({s:.2f})" opacity="{o:.2f}"/>')
    return ''.join(out)

def dots(n, w, h, seed, rr=(1.5, 4), fill='#fff', ops=(.4, .9)):
    r = random.Random(seed)
    return ''.join(f'<circle cx="{r.uniform(0,w):.0f}" cy="{r.uniform(0,h):.0f}" r="{r.uniform(*rr):.1f}" fill="{fill}" opacity="{r.uniform(*ops):.2f}"/>' for _ in range(n))

def mitten(x, y, s, col, trim, rot=0, flip=False):
    """A knitted mitten, about 60 wide x 84 tall before scale."""
    fl = ' translate(50 0) scale(-1 1)' if flip else ''
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s}){fl}">'
            f'<path d="M10 34Q10 6 30 6Q50 6 50 34V66H10Z" fill="{col}" stroke="{NAVY}" stroke-width="2.6" stroke-linejoin="round"/>'
            f'<path d="M10 40Q-6 38 -3 24Q0 16 10 26Z" fill="{col}" stroke="{NAVY}" stroke-width="2.6" stroke-linejoin="round"/>'
            f'<rect x="7" y="64" width="46" height="16" rx="5" fill="{trim}" stroke="{NAVY}" stroke-width="2.6"/>'
            f'<path d="M13 70h34M13 75h34" stroke="#fff" stroke-width="1.6" opacity=".7" stroke-dasharray="3 3"/>'
            f'<g transform="translate(30 38)" stroke="#fff" stroke-width="2.2" fill="none" stroke-linecap="round" opacity=".95">'
            f'<path d="M0-11V11M-9.5-5.5 9.5 5.5M-9.5 5.5 9.5-5.5"/></g></g>')

def penguin(x, y, s, hat, scarf, flip=False, rot=0, wave=False):
    """Round penguin about 100 wide x 130 tall before scale, wearing a beanie and scarf."""
    fl = ' translate(100 0) scale(-1 1)' if flip else ''
    wing_r = ('<path d="M80 62Q104 48 98 28Q88 40 76 52Z" fill="#2b4f7c" stroke="%s" stroke-width="2.4" stroke-linejoin="round"/>' % NAVY) if wave else \
             ('<path d="M80 64Q98 80 92 98Q82 84 76 76Z" fill="#2b4f7c" stroke="%s" stroke-width="2.4" stroke-linejoin="round"/>' % NAVY)
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s}){fl}">'
            f'<ellipse cx="50" cy="124" rx="30" ry="5" fill="#8fb7d6" opacity=".45"/>'
            f'<path d="M34 116l-6 8h22l-2-8zM66 116l6 8H50l2-8z" fill="#f59a3b" stroke="{NAVY}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<path d="M50 20C26 20 14 44 14 74C14 100 28 118 50 118C72 118 86 100 86 74C86 44 74 20 50 20Z" fill="#2b4f7c" stroke="{NAVY}" stroke-width="2.8"/>'
            f'<path d="M50 44C36 44 26 62 28 82C30 102 38 114 50 114C62 114 70 102 72 82C74 62 64 44 50 44Z" fill="#fbfeff"/>'
            f'<path d="M20 64Q2 80 8 98Q18 84 24 76Z" fill="#2b4f7c" stroke="{NAVY}" stroke-width="2.4" stroke-linejoin="round"/>'
            + wing_r +
            f'<circle cx="38" cy="46" r="7" fill="#fff" stroke="{NAVY}" stroke-width="1.6"/><circle cx="62" cy="46" r="7" fill="#fff" stroke="{NAVY}" stroke-width="1.6"/>'
            f'<circle cx="39.5" cy="47" r="3.4" fill="{NAVY}"/><circle cx="60.5" cy="47" r="3.4" fill="{NAVY}"/>'
            f'<circle cx="40.6" cy="45.6" r="1.2" fill="#fff"/><circle cx="61.6" cy="45.6" r="1.2" fill="#fff"/>'
            f'<path d="M43 54Q50 49 57 54Q50 64 43 54Z" fill="#f59a3b" stroke="{NAVY}" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<circle cx="31" cy="56" r="4.5" fill="#ff9fb0" opacity=".5"/><circle cx="69" cy="56" r="4.5" fill="#ff9fb0" opacity=".5"/>'
            # beanie
            f'<path d="M20 34Q22 4 50 4Q78 4 80 34Q50 26 20 34Z" fill="{hat}" stroke="{NAVY}" stroke-width="2.8" stroke-linejoin="round"/>'
            f'<rect x="17" y="29" width="66" height="10" rx="5" fill="#fff" stroke="{NAVY}" stroke-width="2.4"/>'
            f'<path d="M26 31v6M36 31v6M46 31v6M56 31v6M66 31v6M74 31v6" stroke="{hat}" stroke-width="2" opacity=".55"/>'
            f'<circle cx="50" cy="3" r="7.5" fill="#fff" stroke="{NAVY}" stroke-width="2.4"/>'
            # scarf
            f'<path d="M22 68Q50 82 78 68L80 80Q50 94 20 80Z" fill="{scarf}" stroke="{NAVY}" stroke-width="2.6" stroke-linejoin="round"/>'
            f'<path d="M62 80l8 26 12-4-6-24Z" fill="{scarf}" stroke="{NAVY}" stroke-width="2.6" stroke-linejoin="round"/>'
            f'<path d="M30 74Q50 84 70 74M66 92l8 3" stroke="#fff" stroke-width="2" fill="none" opacity=".7"/>'
            f'</g>')

def pine(x, y, s):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<rect x="-5" y="0" width="10" height="16" fill="#7a5c48"/>'
            f'<path d="M0-74 28-22H-28Z M0-52 36 4H-36Z" fill="#5f8f9c" stroke="{NAVY}" stroke-width="2.4" stroke-linejoin="round"/>'
            f'<path d="M-24-24Q-12-14 0-24T24-24L28-22H-28ZM-31-2Q-16 8 0-2T31-2L36 4H-36Z" fill="#fff"/>'
            f'</g>')

# ---------------------------------------------------------------- board background
def decor():
    W, H = 1600, 1000
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">'
           f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6f3fc"/><stop offset=".55" stop-color="#c5e1f4"/><stop offset="1" stop-color="#a9d0ec"/></linearGradient>'
           f'<radialGradient id="glow" cx=".5" cy="0" r=".8"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
           + flake_def('f', '#fff', 1.5) +
           f'</defs><rect width="{W}" height="{H}" fill="url(#sky)"/><rect width="{W}" height="{H}" fill="url(#glow)"/>'
           + dots(40, W, H, 3, (2, 7), '#fff', (.25, .6))
           + scatter(34, W, H, 11, (1.2, 3.2), (.35, .8))
           # big pale drifts along the bottom
           + f'<path d="M0 900Q200 840 420 880T820 872T1220 884T1600 850V1000H0Z" fill="#f4faff" opacity=".9"/>'
           f'<path d="M0 945Q260 905 560 936T1120 930T1600 925V1000H0Z" fill="#fff"/>'
           + '</svg>')
    return svg

def snow_tile():
    W = H = 720
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>' + flake_def('f', '#8fbfe0', 1.7) + '</defs>'
           + ''.join(
               f'<g transform="translate({x:.0f} {y:.0f}) rotate({r:.0f}) scale({s:.2f})" opacity="{o:.2f}"><use href="#f"/></g>'
               for x, y, r, s, o in _rand_flakes(14))
           + _round_flakes(16)
           + '</svg>')
    return svg

def _rand_flakes(n):
    r = random.Random(7)
    return [(r.uniform(10, 710), r.uniform(10, 710), r.uniform(0, 60), r.uniform(.55, 1.25), r.uniform(.5, .85)) for _ in range(n)]

def _round_flakes(n):
    r = random.Random(9)
    return ''.join(f'<circle cx="{r.uniform(0,720):.0f}" cy="{r.uniform(0,720):.0f}" r="{r.uniform(1.6,3.6):.1f}" fill="#fff" stroke="#9cc7e6" stroke-width="1" opacity="{r.uniform(.5,.85):.2f}"/>' for _ in range(n))

# ---------------------------------------------------------------- stage frame
def frame_message():
    W, H = 1000, 700
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice"><defs>'
           '<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4faff"/><stop offset="1" stop-color="#d6eaf8"/></linearGradient>'
           + flake_def('f', '#a9cfe8', 1.4) + '</defs>'
           f'<rect width="{W}" height="{H}" fill="url(#g)"/>'
           + scatter(26, W, H, 21, (.9, 2.4), (.35, .75)) + '</svg>')
    return svg

# ---------------------------------------------------------------- standby scene: snowy hills, penguins, mittens
def scene():
    W, H = 1200, 520
    parts = []
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice"><defs>'
                 '<linearGradient id="m" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bcd9ee"/><stop offset="1" stop-color="#e3f1fb"/></linearGradient>'
                 + flake_def('f', '#fff', 1.6) + '</defs>')
    # far icy mountains
    parts.append('<path d="M0 330 130 190 230 280 340 150 470 300 560 230 700 330 820 200 940 300 1060 190 1200 320V520H0Z" fill="url(#m)"/>')
    parts.append('<path d="M130 190 100 232 130 222 160 240Zm210-40-40 56 40-12 36 20ZM820 200l-34 48 34-10 32 18ZM1060 190l-30 44 30-8 30 16Z" fill="#fff" opacity=".9"/>')
    # mid hills
    parts.append('<path d="M0 372Q220 318 440 362T860 352T1200 350V520H0Z" fill="#f1f8fd"/>')
    parts.append(pine(20, 360, .9) + pine(1168, 356, 1.0))
    # foreground snow
    parts.append('<path d="M0 420Q250 372 520 414T1020 404T1200 400V520H0Z" fill="#ffffff"/>')
    parts.append('<path d="M0 470Q300 436 600 466T1200 450V520H0Z" fill="#e8f3fb"/>')
    # clothesline of mittens, left
    parts.append(f'<path d="M40 292Q170 346 300 292" fill="none" stroke="{NAVY}" stroke-width="3"/><rect x="34" y="276" width="9" height="150" rx="3" fill="#7a5c48"/><rect x="296" y="276" width="9" height="150" rx="3" fill="#7a5c48"/>')
    parts.append(mitten(66, 306, .62, '#e8556d', '#fff', rot=-4) + mitten(122, 322, .62, '#3b8fd1', '#fff', rot=2, flip=True) + mitten(176, 326, .62, '#f5b83d', '#fff', rot=-2) + mitten(232, 316, .62, '#58b98a', '#fff', rot=4, flip=True))
    # penguins
    parts.append(penguin(380, 262, 1.55, '#e8556d', '#f5b83d', wave=True))
    parts.append(penguin(548, 300, 1.25, '#3b8fd1', '#e8556d', flip=True))
    parts.append(penguin(676, 270, 1.45, '#58b98a', '#fff'))
    parts.append(penguin(836, 318, 1.0, '#f5b83d', '#3b8fd1', flip=True))
    # a big pair of mittens resting in the snow, right
    parts.append(mitten(960, 330, 1.25, '#3b8fd1', '#fff', rot=-12))
    parts.append(mitten(1050, 348, 1.25, '#e8556d', '#fff', rot=10, flip=True))
    parts.append(scatter(22, W, 330, 31, (.8, 1.8), (.5, .95)) + dots(20, W, 330, 5, (1.5, 3.5), '#fff', (.5, .9)))
    parts.append('</svg>')
    return ''.join(parts)

# ---------------------------------------------------------------- timer art: gentle icy backdrop
def timer_art():
    W, H = 400, 360
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice"><defs>'
           '<linearGradient id="t" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbfdff"/><stop offset=".6" stop-color="#d9ecf9"/><stop offset="1" stop-color="#bddcf1"/></linearGradient>'
           + flake_def('f', '#ffffff', 1.8) + '</defs>'
           f'<rect width="{W}" height="{H}" fill="url(#t)"/>'
           '<path d="M0 250 70 170 120 220 190 140 260 230 320 180 400 250V360H0Z" fill="#cfe4f4"/>'
           '<path d="M70 170 52 196 70 190 88 200ZM190 140 170 170 190 162 210 174Z" fill="#fff"/>'
           '<path d="M0 290Q100 262 200 288T400 276V360H0Z" fill="#fff"/>'
           + scatter(14, W, 260, 41, (.9, 2.1), (.6, 1)) +
           '</svg>')
    return svg

# ---------------------------------------------------------------- table mascots: six penguins
def mascot(hat, scarf, bg1, bg2, seed, wave=False):
    W, H = 320, 135
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice"><defs>'
           f'<linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{bg1}"/><stop offset="1" stop-color="{bg2}"/></linearGradient>'
           + flake_def('f', '#fff', 2) + '</defs>'
           f'<rect width="{W}" height="{H}" fill="url(#b)"/>'
           + scatter(9, W, 110, seed, (.8, 1.7), (.6, 1)) +
           '<path d="M0 122Q80 108 160 120T320 114V135H0Z" fill="#fff"/>'
           + penguin(100, 3, 1.05, hat, scarf, wave=wave) +
           '</svg>')
    return svg

MASCOTS = {
    'loup':    mascot('#3b8fd1', '#e8f4ff', '#bfe0f7', '#e1f1fb', 1),            # Bleu
    'renard':  mascot('#f08a3c', '#fff1d6', '#ffe6c8', '#fff4e6', 2, True),        # Orange
    'ours':    mascot('#e8556d', '#fff', '#fbcfd7', '#fdeaee', 3),                 # Rouge
    'orignal': mascot('#8a6fd8', '#f5b83d', '#dcd2f7', '#efeafb', 4, True),        # Violet
    'cougar':  mascot('#f5b83d', '#e8556d', '#fde9b0', '#fff6dc', 5),              # Jaune
    'aigle':   mascot('#3fae7c', '#fff', '#c5ebd8', '#e4f6ee', 6, True),           # Vert
}

def brand_flake():
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-12 -12 24 24"><g fill="none" stroke="#2f86c6" stroke-width="2.2" stroke-linecap="round">'
            + ''.join(f'<g transform="rotate({k*60})"><path d="M0 0V-10M0-6.5l-3-3M0-6.5l3-3"/></g>' for k in range(6)) + '</g></svg>')
