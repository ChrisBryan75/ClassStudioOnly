import re, base64, hashlib, sys
sys.path.insert(0, 'tools/winter')
import art

SRC = '/home/user/classstudioonly/index.html'
OUT = sys.argv[1] if len(sys.argv) > 1 else 'winter/index.html'
html = open(SRC, encoding='utf-8').read()

# ---------- 1. winter CSS: Christmas's layout (same board), renamed, then re-coloured
a = html.index(':root[data-theme=christmas]{--font-display')
b = html.index(':root[data-theme=christmas]{--noel-elf-body')
base = html[a:b].replace('data-theme=christmas', 'data-theme=winter')
# drop every custom property that carries Christmas artwork (data URIs): winter paints its own
def _strip(m):
    return ''
base = re.sub(r'--[a-z-]+: url\((?:[^()]|\([^()]*\))*\);?', '', base)
print('base size', len(base))
# the "sun behind the current period" rules (Chris's addition) come after the noel block
c = html.index('@property --noel-rays')
d = html.index('</style>', c)
tail = html[c:d]
sun = tail[tail.index(':root[data-theme=christmas] .forest .schedule__list{overflow:visible}'):]
sun = sun.replace('data-theme=christmas', 'data-theme=winter')
prop = '@property --noel-rays{syntax: "<angle>"; inherits: false; initial-value: 0deg;}\n'
sun_keyframes = re.search(r'@keyframes noel-sun\{to\{[^}]*\}\}', tail).group(0)

def font_face(w):
    data = base64.b64encode(open(f'tools/winter/andika-{w}.woff2', 'rb').read()).decode()
    return f'@font-face{{font-family:Andika;src:url(data:font/woff2;base64,{data}) format("woff2");font-weight:{w};font-style:normal;font-display:block}}\n'

T = ':root[data-theme=winter]'
F = T + ' .forest'
u = art.uri
vars_ = f'''{T}{{
--font-display:"Andika","Century Gothic","Segoe UI",system-ui,sans-serif;--font-body:"Andika","Century Gothic","Segoe UI",system-ui,sans-serif;
--bg:#cfe5f5;--board-light:#e6f3fc;--fg:#16395c;--ink:#16395c;--paper:#eef6fc;--panel-bg:rgba(255,255,255,.82);--card-bg:rgba(255,255,255,.86);
--accent:#2f86c6;--accent-fg:#fff;--accent-strong:#1f6fae;--gold:#2f86c6;--leaf:#5aa9dc;--glow:#9fd0ee;--glow-soft:rgba(120,180,225,.35);--ice:#5aa9dc;--edge:#7fb4d8;
--wood-base:rgba(255,255,255,.84);--wood-edge:#9cc9e6;--wood-ink:#16395c;--wood-dark:linear-gradient(180deg,rgba(255,255,255,.7),rgba(214,234,248,.35));
--meter-bg:#eaf4fb;--meter-edge:#9cc9e6;
--btn-top:#ffffff;--btn-bottom:#d3e7f6;--btn-edge:#86b9dd;
--go-top:#55b8ec;--go-bottom:#2480c4;--go-edge:#cdeafb;
--warn:#e0553d;--warn-bright:#d6401f;--coin-ink:#4a2c00;--coin-edge:#b9861f;
--cat-morning:#fff0b8;--cat-morning-edge:#e3b93c;--cat-literacy:#cfe6fb;--cat-literacy-edge:#5b9bd0;--cat-phonics:#e3dcfb;--cat-phonics-edge:#8b7fe0;
--cat-math:#c7efe6;--cat-math-edge:#3fae98;--cat-break:#dff1fb;--cat-break-edge:#7fb4d8;--cat-prep:#e1e7f5;--cat-prep-edge:#8a98c8;
--cat-inquiry:#d2f0dc;--cat-inquiry-edge:#52b87a;--cat-library:#fde4c4;--cat-library-edge:#e0a252;--cat-specialist:#f1ddf7;--cat-specialist-edge:#b27fcc;--cat-music:#fbdbe5;--cat-music-edge:#d9698b;
--now-bg:#ffffff;--now-edge:#2f86c6;--now-ring:#8cc6ee;--now-glow:rgba(120,190,235,.6);
--frame-message:{u(art.frame_message())};--scene-standby:{u(art.scene())};--decor:{u(art.decor())};--timer-art:{u(art.timer_art())};--snow:{u(art.snow_tile())};
--mascot-loup:{u(art.MASCOTS['loup'])};--mascot-renard:{u(art.MASCOTS['renard'])};--mascot-ours:{u(art.MASCOTS['ours'])};--mascot-orignal:{u(art.MASCOTS['orignal'])};--mascot-cougar:{u(art.MASCOTS['cougar'])};--mascot-aigle:{u(art.MASCOTS['aigle'])};
--brand-flake:{u(art.brand_flake())};
}}
'''

LIGHT = f'''
{T}{{font-family:var(--font-body)}}
{T} body,{T} .forest,{T} button,{T} input,{T} select,{T} textarea{{font-family:var(--font-body)}}
{F}{{filter:none}}
{F}:before{{background:var(--decor) center / 100% 100% no-repeat}}
{F} .fireflies{{display:none}}
{F}:after{{content:"";position:absolute;left:0;right:0;top:-720px;height:calc(100% + 720px);background:var(--snow) 0 0 / 720px 720px repeat;pointer-events:none;z-index:5;opacity:.85;animation:winter-snow 38s linear infinite}}
@keyframes winter-snow{{to{{transform:translateY(720px)}}}}
{F}[data-quiet=true]:after{{animation:none}}
@media(prefers-reduced-motion:reduce){{{F}:after{{animation:none}}}}
{F} .wood,{F} .card--class,{F} .stage{{background:linear-gradient(180deg,rgba(255,255,255,.9),rgba(226,240,251,.88));border:1.5px solid #9cc9e6;box-shadow:inset 0 1px 2px #fff,0 .3em 1em rgba(56,120,170,.25);-webkit-backdrop-filter:none;backdrop-filter:none}}
{F} .stage{{background:var(--frame-message) center / cover no-repeat,#eaf4fb}}
{F} .topbar{{border-bottom:1px solid #9cc9e6}}
{F} .brand{{color:#16466f;text-shadow:0 1px 0 #fff}}
{F} .brand>span{{color:transparent;text-shadow:none;display:inline-block;width:1.05em;height:1.05em;vertical-align:-.12em;background:var(--brand-flake) center / contain no-repeat;font-size:1.15em;margin-right:.18em}}
{F} .studio__title{{color:#2d6a9c;border-left-color:#9cc9e6}}
{F} .datePlate{{color:#16395c;text-shadow:0 1px 0 #fff}}
{F} .btn,{F} .iconBtn,{F} .chip{{color:var(--fg);border:1.3px solid var(--btn-edge);background-image:linear-gradient(180deg,var(--btn-top),var(--btn-bottom));box-shadow:inset 0 1px 1px #fff,0 .14em .3em rgba(50,110,160,.28)}}
{F} .btn:hover:not(:disabled),{F} .iconBtn:hover:not(:disabled){{filter:brightness(1.04)}}
{F} .btn[aria-pressed=true]{{border-color:#2f86c6;box-shadow:0 0 0 .13em #2f86c6,0 0 .8em #7fc0ea}}
{F} .btn--go,{F} .iconBtn--go{{color:#fff;text-shadow:0 1px 1px rgba(10,60,110,.45);background-image:linear-gradient(180deg,#68c6f2,#2480c4);border-color:#bfe3f8}}
{F} .btn--shush{{color:#fff;text-shadow:0 1px 1px rgba(110,40,10,.5);background-image:linear-gradient(#f6a26f,#d9602e);border-color:#ffd9bf}}
{F} .presets .btn{{color:#fff;text-shadow:0 1px 1px rgba(10,70,90,.5);background-image:linear-gradient(#63cbdd,#2a98b4);border-color:#c4f0f7}}
{F} .presets .btn[aria-pressed=true]{{box-shadow:0 0 0 .14em #16395c,0 0 .8em #8fdcea}}
{F} .meter{{background:linear-gradient(#f7fbff,#dcecf8);border:1.5px solid #9cc9e6;box-shadow:inset 0 .1em .5em rgba(60,120,170,.3)}}
{F} .meter__bar{{opacity:.55}}{F} .meter__bar.is-lit{{opacity:1}}
{F} .timer--board{{background:var(--timer-art) center / cover no-repeat,#e6f2fb}}
{F} .timer__eyebrow{{color:#1d5a8c}}
{F} .timer--board .timer__time{{color:#17466f;text-shadow:0 .04em 0 #fff,0 0 .35em #fff,0 .07em .16em rgba(60,120,170,.45)}}
{F} .timer--board .timer__time[data-phase=done]{{color:#d6401f}}
{F} .timer__bar{{background:#ffffffb0;border:1px solid #bcd9ee}}
{F} .timer__bar span{{background:linear-gradient(90deg,#8fd0f2,#2f86c6)}}
{F} .timer__row{{background:linear-gradient(#ffffffe0,#e2eff9e6);border:1px solid #9cc9e6}}
{F} .stepper,{F} .timer__big{{background:linear-gradient(#ffffff,#e0eef9);border:1px solid #9cc9e6;box-shadow:inset 0 1px 1px #fff;color:var(--fg)}}
{F} .stepper b{{color:#16395c}}
{F} .stepper button:hover{{background:#2f86c622}}
{F} .card--class .card__name{{color:#16395c}}
{F} .card--class .card__name:before{{color:#2f86c6;text-shadow:none}}
{F} .card--class .cardScore{{color:#1d6fae;text-shadow:0 .04em 0 #fff,0 0 .3em #fff}}
{F} .card--class .card__half--minus span{{background:linear-gradient(#b8cbdc,#8ea6bb);border-color:#fff;box-shadow:inset 0 1px 3px #fff,0 .15em .35em rgba(50,100,150,.35)}}
{F} .card__half--plus span{{background:linear-gradient(#68c6f2,#2480c4);border-color:#d7effc;box-shadow:inset 0 1px 3px #d7effc,0 .15em .35em rgba(30,100,160,.4)}}
{F} .pip{{background:#ffffffd0;border:1px solid #7fb4d8;box-shadow:inset 0 0 .3em rgba(60,120,170,.35)}}
{F} .pip--on{{background:radial-gradient(circle at 30% 22%,#fff,#bfe3f8 45%,#4f9fd4);box-shadow:0 0 .45em #8fd0f2;border-color:#2f86c6}}
{F} .card__prize{{color:#fff;text-shadow:0 1px 1px rgba(10,60,110,.5);background:linear-gradient(#68c6f2,#2480c4);border-color:#cdeafb;box-shadow:inset 0 1px 2px #d7effc}}
{F} .stage__plank{{background:linear-gradient(180deg,#ffffffec,#dcecf8ec);border:1px solid #9cc9e6;box-shadow:inset 0 1px 2px #fff,0 .15em .5em rgba(56,120,170,.2)}}
{F} .stage__plank h2,{F} .stage__plank h2 span{{color:#16395c}}
{F} .plankBtn{{background:linear-gradient(#ffffff,#d3e7f6);border-color:#86b9dd;box-shadow:inset 0 1px 2px #fff}}
{F} .stageArrow{{background:linear-gradient(#ffffff,#d3e7f6);border-color:#86b9dd;color:#16395c;box-shadow:inset 0 1px 2px #fff,0 .1em .3em rgba(50,110,160,.3)}}
{F} .stage__paper--message{{background:#ffffff66}}
{F} .standby__welcome .standby__eyebrow{{color:#2d6a9c}}
{F} .standby__welcome .standby__eyebrow:before{{content:"";width:1.3em;height:1.3em;margin:0 auto .15em;background:var(--brand-flake) center / contain no-repeat;font-size:2em;text-shadow:none}}
{F} .standby__welcome .standby__text{{color:#17466f;text-shadow:0 .035em 0 #fff,0 0 .3em #ffffffd0,0 .07em .16em rgba(60,120,170,.4)}}
{F} .standby__welcome .standby__text:after{{border-top-color:#7fb4d8}}
{F} .standby__welcome .standby__lead{{color:#2a5d8a;text-shadow:0 .03em 0 #fff,0 0 .25em #ffffffd0}}
{F} .standby__text,{F} .standby__title,{F} .standby__phrase,{F} .message__title,{F} .message__items,{F} .standby__lead{{color:var(--fg);text-shadow:0 .04em 0 #fff}}
{F} .message__items li.is-active{{background:#2f86c61f}}
{F} .standby__scene{{height:46%;-webkit-mask-image:linear-gradient(transparent,#000 10%);mask-image:linear-gradient(transparent,#000 10%)}}
{F} .mascot.standby__mascot{{border-color:#9cc9e6}}
{F} .schedule h2 span{{color:#2f86c6}}
{F} .schedule__date{{color:#2d6a9c}}
{F} .slot{{background:linear-gradient(180deg,#ffffff88,transparent 70%),var(--cat,#dff1fb);border:1.5px solid color-mix(in srgb,var(--cat-edge,#7fb4d8) 75%,#fff);color:#16395c;box-shadow:inset 0 1px 1px #fff,0 .1em .25em rgba(50,110,160,.22)}}
{F} .slot--empty{{background:linear-gradient(#ffffffa8,#e6f1fa99);border:1px dashed #9cc9e6;color:#4a7599;box-shadow:none;opacity:1}}
{F} .tablesPanel{{background:linear-gradient(180deg,rgba(255,255,255,.9),rgba(226,240,251,.88))}}
{F} .tablesPanel__head h2{{color:#16395c}}
{F} .tablesPanel__head h2:before{{content:"";display:block;width:1.2em;height:1.2em;margin:0 auto .1em;background:var(--brand-flake) center / contain no-repeat;text-shadow:none}}
{F} .segmented{{background:#ffffffb8;border-color:#9cc9e6}}
{F} .card--table{{color:#16395c;border:2px solid color-mix(in srgb,var(--card-colour) 70%,#fff);background:linear-gradient(180deg,#fff,color-mix(in srgb,var(--card-colour) 22%,#fff));box-shadow:inset 0 1px 2px #fff,0 .25em .7em rgba(50,110,160,.28)}}
{F} .card--table .card__name{{color:#fff;text-shadow:0 1px 2px rgba(20,60,100,.55)}}
{F} .card--table .cardScore{{background:linear-gradient(#ffffff,#e3effa);color:#16395c;border:1px solid #bcd9ee;box-shadow:inset 0 1px 3px #fff,0 1px 1px rgba(50,110,160,.3)}}
{F} .card--table .card__half span{{border:1.5px solid #fff}}
{F} .card--table .card__half--minus span{{background:linear-gradient(#b8cbdc,#8ea6bb);border-color:#fff}}
{F} .card--table .card__half--plus span{{background:linear-gradient(#68c6f2,#2480c4)}}
{F} .reminders,{F} .quietBonus{{border-left-color:#9cc9e6}}
{T} .themesShade{{background:rgba(28,70,110,.45)}}
{T} .themes{{background:#f2f8fd;border-color:#86b9dd;color:#16395c}}
{T} .themeTile{{background:#fff;border-color:#bcd9ee;color:#16395c}}
{F} .slot.is-now{{color:#16395c;text-shadow:none;background:transparent}}
{F} .slot.is-now:after{{background:#fff;border:.22em solid #2f86c6;box-shadow:0 0 0 .1em #fff,0 0 1em .3em #8cc6eef2}}
{F} .slot.is-now:before{{background:radial-gradient(closest-side,#ffffff,#d7ecfaa8 40%,#bfe0f500 75%),repeating-conic-gradient(from var(--noel-rays),rgba(255,236,160,.95) 0deg 8deg,rgba(255,236,160,0) 8deg 18deg)}}
'''

winter = vars_ + font_face(400) + font_face(700) + base + prop + sun_keyframes + sun + LIGHT
# vars_ must come AFTER base (base redefines the dark palette), so put it last for equal specificity
winter = font_face(400) + font_face(700) + base + prop + sun_keyframes + sun + vars_ + LIGHT

# ---------- 2. patch the page
style_open = html.index('<style>')
style_close = html.index('</style>')
old_style = html[style_open + 7:style_close]
new_style = old_style + '\n' + winter
html = html[:style_open + 7] + new_style + html[style_close:]

# theme list + names + descriptions
def rep(s, old, new):
    assert s.count(old) == 1, (old, s.count(old))
    return s.replace(old, new)
html = rep(html, '{id:"christmas",emoji:"🎄",section:"Fêtes et saisons"},', '{id:"christmas",emoji:"🎄",section:"Fêtes et saisons"},{id:"winter",emoji:"❄️",section:"Fêtes et saisons"},')
html = rep(html, 'christmas:"Noël",carnaval:', 'christmas:"Noël",winter:"L’hiver",carnaval:')
html = rep(html, 'christmas:"Aurores boréales et village de Noël sous la neige",carnaval:', 'christmas:"Aurores boréales et village de Noël sous la neige",winter:"Flocons, mitaines et manchots sur la neige",carnaval:')

# ---------- 3. CSP hashes
def h(txt):
    return base64.b64encode(hashlib.sha256(txt.encode('utf-8')).digest()).decode()
sc = re.search(r'<script>(.*?)</script>', html, re.S)
new_script_hash = h(sc.group(1))
meta = re.search(r"style-src 'sha256-([^']+)'", html)
html = html.replace(meta.group(1), h(new_style))
msc = re.search(r"script-src 'sha256-([^']+)'", html)
html = html.replace(msc.group(1), new_script_hash)
open(OUT, 'w', encoding='utf-8').write(html)
print('wrote', OUT, len(html))
