import html, math

W, H = 1080, 1920
VOZ = 49.87
DUR = round(VOZ + 0.6, 2)
OUT = "/home/claude/short/index.html"

segs = [
    (0.02, 2.00, "Peleó en la Segunda Guerra Mundial…"),
    (2.41, 3.29, "con una espada."),
    (3.70, 5.98, "Y entraba a la batalla tocando la gaita."),
    (6.39, 7.82, "Se llamaba Jack Churchill,"),
    (8.10, 9.91, "oficial del ejército británico."),
    (10.35, 11.84, "Le decían Jack el Loco."),
    (12.33, 14.80, "En 1941, en Noruega,"),
    (15.08, 16.86, "bajó del bote tocando la gaita…"),
    (17.26, 17.90, "y atacó."),
    (18.37, 20.12, "Dos años después, en Italia,"),
    (20.37, 22.30, "entró a un pueblo con un solo cabo."),
    (22.69, 25.21, "Volvió con 42 prisioneros alemanes."),
    (25.61, 26.44, "Con su espada."),
    (26.89, 27.98, "Pero había un problema."),
    (28.35, 29.79, "En una isla del Adriático,"),
    (30.04, 32.08, "unas granadas lo dejaron inconsciente."),
    (32.45, 33.32, "Lo capturaron."),
    (33.71, 35.64, "Escapó de un campo nazi por un túnel."),
    (36.05, 36.86, "Lo atraparon."),
    (37.23, 38.23, "Escapó otra vez…"),
    (38.63, 39.25, "y lo logró."),
    (39.73, 41.50, "Cuando la guerra terminó, se quejó:"),
    (41.89, 45.02, "sin los malditos yanquis, habría durado 10 años más."),
    (45.50, 46.01, "Su lema:"),
    (46.45, 48.76, "un oficial sin espada está mal vestido."),
    (49.13, 49.60, "Por eso…"),
]
KEY = {"espada.", "espada", "gaita.", "gaita…", "Churchill,", "Loco.", "1941,", "Noruega,", "atacó.", "Italia,", "cabo.", "42",
       "problema.", "inconsciente.", "capturaron.", "túnel.", "atraparon.", "logró.", "yanquis,", "10", "vestido.", "eso…", "Mundial…"}
SPOKEN = {"1941,": 30, "42": 16, "10": 5}

groups = []
for s, e, text in segs:
    words = text.split()
    lens = [SPOKEN.get(w, len(w) + 1) for w in words]
    tot = sum(lens)
    t = s
    timed = []
    for w, l in zip(words, lens):
        d = (e - s) * l / tot
        timed.append((w, t, t + d))
        t += d
    for i in range(0, len(timed), 3):
        chunk = timed[i:i + 3]
        groups.append((chunk[0][1], chunk[-1][2], chunk))

# (archivo, inicio, duración, zoom de, zoom a)
clips = [
    ("v1.mp4", 3.55, 2.80, 1.18, 1.02),
    ("v2.mp4", 6.35, 5.95, 1.0, 1.12),
    ("v3.mp4", 12.30, 6.05, 1.12, 1.0),
    ("v4.mp4", 18.35, 4.30, 1.0, 1.14),
    ("v5.mp4", 22.65, 5.70, 1.15, 1.0),
    ("v6.mp4", 28.35, 5.35, 1.0, 1.15),
    ("v7.mp4", 33.70, 3.50, 1.12, 1.0),
    ("v8.mp4", 37.20, 2.50, 1.0, 1.1),
    ("v9.mp4", 39.70, 5.80, 1.1, 1.0),
    ("v10.mp4", 45.50, 3.60, 1.0, 1.1),
]
flash_times = [3.55, 6.35, 12.30, 17.30, 18.35, 22.65, 26.85, 28.35, 30.30, 33.70, 37.20, 39.70, 45.50, 49.10]

# tarjetas (id, inicio, dur, html)
cards = [
    ("nom", 6.40, 3.50, '<div class="name"><small>SE LLAMABA</small><b>JACK</b><b class="y">CHURCHILL</b><i id="pillbr" class="pill">OFICIAL BRITÁNICO</i></div>'),
    ("loco", 9.95, 2.30, '<div class="stamp">“JACK<br>EL LOCO”</div>'),
    ("nor", 12.35, 2.65, '<div class="place"><b>NORUEGA</b><div class="yr"><span id="yr1">1900</span></div></div>'),
    ("ita", 18.40, 2.00, '<div class="place"><b>ITALIA</b><div class="yr"><span id="yr2">1941</span></div></div>'),
    ("dos", 20.45, 2.15, '<div class="duo"><b>1 OFICIAL</b><em>+</em><b>1 CABO</b></div>'),
    ("p42", 22.70, 2.90, '<div class="big"><b id="cnt42">0</b><small>PRISIONEROS ALEMANES</small></div>'),
    ("esp", 25.62, 1.20, '<div class="shout">¡CON SU ESPADA!</div>'),
    ("adr", 28.40, 1.65, '<div class="place"><b class="sm">UNA ISLA DEL</b><b>ADRIÁTICO</b><div class="yr"><span>1944</span></div></div>'),
    ("inc", 30.10, 2.30, '<div class="shout red">INCONSCIENTE</div>'),
    ("cap", 32.45, 1.22, '<div class="stamp red">CAPTURADO</div>'),
    ("tun", 33.75, 2.25, '<div class="shout sm2">ESCAPÓ POR UN TÚNEL</div>'),
    ("atr", 36.02, 1.15, '<div class="shout red">LO ATRAPARON</div>'),
    ("otra", 37.25, 1.35, '<div class="shout">ESCAPÓ OTRA VEZ…</div>'),
    ("log", 38.62, 1.05, '<div class="shout green">¡LO LOGRÓ!</div>'),
    ("fin", 39.75, 1.75, '<div class="place"><b class="sm">FIN DE LA GUERRA</b><b>1945</b></div>'),
    ("quote", 41.55, 3.90, '<div class="bubble"><p>“SI NO FUERA POR ESOS MALDITOS YANQUIS, HABRÍAMOS SEGUIDO LA GUERRA <span>10 AÑOS MÁS</span>”</p><small>— JACK CHURCHILL (TRADUCIDO)</small></div>'),
    ("lema", 45.55, 3.50, '<div class="lema"><small>SU LEMA:</small><p>“UN OFICIAL SIN ESPADA ESTÁ <span>MAL VESTIDO</span>”</p></div>'),
]

SOLDIER = '''<svg viewBox="0 0 400 520" overflow="visible">
<defs><linearGradient id="bladeG{s}" x1="0" x2="1"><stop offset="0" stop-color="#9aa7ad"/><stop offset=".5" stop-color="#ffffff"/><stop offset="1" stop-color="#8a969c"/></linearGradient>
<linearGradient id="glint{s}" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<pattern id="tart{s}" width="28" height="28" patternUnits="userSpaceOnUse"><rect width="28" height="28" fill="#1f4d2e"/><rect y="10" width="28" height="8" fill="#16324f" opacity=".9"/><rect x="10" width="8" height="28" fill="#16324f" opacity=".7"/><rect y="13" width="28" height="2" fill="#d93a2b"/><rect x="13" width="2" height="28" fill="#d93a2b" opacity=".8"/></pattern></defs>
<ellipse cx="200" cy="505" rx="150" ry="14" fill="#000" opacity=".45"/>
<g id="pipes{s}">
 <path d="M112 210 Q70 200 66 250 Q64 300 118 300 Q150 298 150 260 Z" fill="url(#tart{s})" stroke="#0b0f12" stroke-width="5"/>
 <rect x="70" y="95" width="10" height="130" rx="4" fill="#2a1a10" transform="rotate(-18 75 225)"/>
 <rect x="92" y="80" width="10" height="145" rx="4" fill="#2a1a10" transform="rotate(-10 97 225)"/>
 <rect x="114" y="110" width="9" height="115" rx="4" fill="#2a1a10" transform="rotate(-2 118 225)"/>
 <circle cx="42" cy="102" r="9" fill="#e9dfc7"/><circle cx="76" cy="86" r="9" fill="#e9dfc7"/><circle cx="114" cy="112" r="8" fill="#e9dfc7"/>
</g>
<g fill="#0b0f12">
 <path d="M150 230 L250 230 L262 340 L140 340 Z"/>
 <path d="M140 330 L262 330 L278 410 L124 410 Z" fill="url(#tart{s})" stroke="#0b0f12" stroke-width="6"/>
 <rect x="150" y="408" width="30" height="86" rx="8"/><rect x="222" y="408" width="30" height="86" rx="8"/>
 <rect x="140" y="486" width="48" height="16" rx="6"/><rect x="214" y="486" width="48" height="16" rx="6"/>
 <rect x="150" y="440" width="30" height="14" fill="#e9dfc7"/><rect x="222" y="440" width="30" height="14" fill="#e9dfc7"/>
 <circle cx="200" cy="196" r="34"/>
 <path d="M160 180 Q166 146 206 148 Q246 150 244 178 Q222 170 200 172 Q178 172 160 180 Z" fill="#1e3d27"/>
 <circle cx="236" cy="160" r="7" fill="#d93a2b"/>
 <path d="M150 240 Q120 250 112 272 L128 284 Q146 262 162 258 Z"/>
</g>
<g id="arm{s}">
 <path d="M246 236 Q290 210 300 150 L282 146 Q270 196 236 218 Z" fill="#0b0f12"/>
 <g id="sword{s}">
  <rect x="284" y="-60" width="18" height="190" rx="3" fill="url(#bladeG{s})" stroke="#0b0f12" stroke-width="3"/>
  <path d="M284 -60 L293 -84 L302 -60 Z" fill="#dfe5e8" stroke="#0b0f12" stroke-width="3"/>
  <rect id="glintbar{s}" x="284" y="-60" width="18" height="40" fill="url(#glint{s})"/>
  <path d="M266 128 Q293 100 320 128 Q326 152 293 160 Q260 152 266 128 Z" fill="#d7a521" stroke="#0b0f12" stroke-width="4"/>
  <path d="M276 134 L310 134 M280 144 L306 144" stroke="#7a5a10" stroke-width="3"/>
  <rect x="287" y="158" width="12" height="26" rx="3" fill="#3a2414"/>
 </g>
</g>
</svg>'''

P = []
P.append(f'''<!doctype html>
<html lang="es">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={W}, height={H}" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face {{ font-family:"Ant"; src:url(assets/anton.woff2); }}
@font-face {{ font-family:"Osw"; src:url(assets/oswald.woff2); font-weight:700; }}
:root {{ --ground:#0a1410; --ink:#ffffff; --aji:#ffc629; --rojo:#d93a2b; --verde:#38c172; --papel:#efe6cf; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:var(--ground); }}
#root {{ position:relative; width:{W}px; height:{H}px; font-family:"Osw", sans-serif; }}
#cam {{ position:absolute; inset:-40px; z-index:1; }}
.bg {{ position:absolute; inset:40px; width:{W}px; height:{H}px; object-fit:cover; z-index:1; }}
.tartan {{ position:absolute; inset:0; z-index:1;
  background:
   repeating-linear-gradient(90deg, rgba(217,58,43,.55) 0 6px, transparent 6px 120px),
   repeating-linear-gradient(0deg, rgba(217,58,43,.55) 0 6px, transparent 6px 120px),
   repeating-linear-gradient(90deg, rgba(14,34,58,.75) 0 44px, transparent 44px 120px),
   repeating-linear-gradient(0deg, rgba(14,34,58,.75) 0 44px, transparent 44px 120px),
   #18402a; }}
.vign {{ position:absolute; inset:0; z-index:2; background:radial-gradient(ellipse at 50% 45%, rgba(0,0,0,.15) 0%, rgba(0,0,0,.78) 75%); }}
.shade {{ position:absolute; inset:0; z-index:2; background:linear-gradient(180deg, rgba(6,12,10,.7) 0%, rgba(6,12,10,.3) 30%, rgba(6,12,10,.1) 50%, rgba(6,12,10,.7) 72%, rgba(6,12,10,.9) 100%); }}
.rays {{ position:absolute; left:-460px; top:-160px; width:2000px; height:2000px; z-index:2; border-radius:50%;
  background:repeating-conic-gradient(rgba(255,198,41,.16) 0 7deg, transparent 7deg 18deg); }}
.hookt {{ position:absolute; left:0; right:0; top:150px; z-index:6; text-align:center; }}
.hookt .l1 {{ display:block; font-family:"Ant"; font-size:96px; line-height:1.02; color:#fff; text-transform:uppercase; -webkit-text-stroke:4px #0b0f12; paint-order:stroke fill; text-shadow:0 8px 26px rgba(0,0,0,.7); }}
.hookt .l2 {{ display:inline-block; margin-top:14px; padding:6px 34px 14px; font-family:"Ant"; font-size:150px; line-height:1; color:#0b0f12; background:var(--aji); transform:rotate(-3deg); box-shadow:0 14px 40px rgba(0,0,0,.6); }}
.soldier {{ position:absolute; left:250px; top:650px; width:580px; height:754px; z-index:5; }}
.card {{ position:absolute; left:0; right:0; top:250px; z-index:6; text-align:center; }}
.name small, .place .sm, .lema small {{ display:block; font-weight:700; font-size:54px; letter-spacing:.12em; color:#fff; text-shadow:0 4px 18px rgba(0,0,0,.8); }}
.name b {{ display:block; font-family:"Ant"; font-weight:400; font-size:200px; line-height:.95; color:#fff; text-shadow:0 8px 30px rgba(0,0,0,.7); }}
.name b.y {{ color:var(--aji); font-size:170px; }}
.pill {{ display:inline-block; margin-top:26px; padding:14px 44px; border-radius:999px; background:var(--rojo); color:#fff; font-style:normal; font-weight:700; font-size:56px; letter-spacing:.06em; opacity:0; }}
.stamp {{ display:inline-block; margin-top:120px; padding:20px 50px; border:14px solid var(--aji); border-radius:24px; color:var(--aji); font-family:"Ant"; font-size:170px; line-height:1; transform:rotate(-8deg); background:rgba(11,15,18,.55); }}
.stamp.red {{ border-color:var(--rojo); color:#fff; background:rgba(217,58,43,.85); }}
.place b {{ display:block; font-family:"Ant"; font-weight:400; font-size:210px; line-height:.95; color:#fff; text-shadow:0 8px 30px rgba(0,0,0,.75); }}
.place .sm {{ font-family:"Osw"; font-size:64px; line-height:1.25; margin-bottom:14px; color:var(--aji); }}
.yr {{ display:inline-block; margin-top:20px; padding:10px 40px; background:var(--aji); color:#0b0f12; font-family:"Ant"; font-size:120px; line-height:1; border-radius:16px; font-variant-numeric:tabular-nums; }}
.duo {{ margin-top:60px; }}
.duo b {{ display:block; font-family:"Ant"; font-weight:400; font-size:160px; line-height:1; color:#fff; text-shadow:0 8px 30px rgba(0,0,0,.8); }}
.duo em {{ display:block; font-style:normal; font-family:"Ant"; font-size:120px; color:var(--aji); line-height:1; }}
.big b {{ display:block; font-family:"Ant"; font-weight:400; font-size:340px; line-height:.9; color:var(--aji); text-shadow:0 10px 40px rgba(0,0,0,.75); font-variant-numeric:tabular-nums; }}
.big small {{ display:block; margin-top:6px; font-weight:700; font-size:60px; letter-spacing:.05em; color:#fff; text-shadow:0 4px 18px rgba(0,0,0,.8); }}
.shout {{ display:inline-block; margin-top:120px; padding:14px 46px 22px; font-family:"Ant"; font-size:150px; line-height:1; color:#0b0f12; background:var(--aji); transform:rotate(-2deg); box-shadow:0 14px 40px rgba(0,0,0,.6); }}
.shout.sm2 {{ font-size:118px; }}
.shout.red {{ background:var(--rojo); color:#fff; }}
.shout.green {{ background:var(--verde); color:#fff; }}
.bubble {{ margin:80px 70px 0; padding:50px 50px 40px; background:var(--papel); border-radius:40px; position:relative; box-shadow:0 20px 60px rgba(0,0,0,.6); }}
.bubble:after {{ content:""; position:absolute; left:140px; bottom:-60px; border:34px solid transparent; border-top:44px solid var(--papel); border-left:10px solid transparent; }}
.bubble p {{ font-family:"Ant"; font-size:92px; line-height:1.05; color:#0b0f12; }}
.bubble p span {{ color:var(--rojo); }}
.bubble small {{ display:block; margin-top:22px; font-weight:700; font-size:38px; color:#444; letter-spacing:.06em; }}
.lema p {{ margin:20px 60px 0; font-family:"Ant"; font-size:118px; line-height:1.02; color:#fff; text-shadow:0 8px 30px rgba(0,0,0,.8); }}
.lema p span {{ color:var(--aji); }}
.redfull {{ position:absolute; inset:0; z-index:5; background:var(--rojo); }}
.redfull div {{ position:absolute; left:0; right:0; top:560px; text-align:center; font-family:"Ant"; font-size:190px; line-height:.95; color:#fff; text-shadow:0 10px 30px rgba(0,0,0,.4); }}
.cap {{ position:absolute; left:40px; right:40px; top:1380px; z-index:7; display:flex; flex-wrap:wrap; justify-content:center; gap:6px 0; overflow:visible; }}
.cap span {{ display:inline-block; padding:0 14px; font-weight:700; font-size:inherit; line-height:1.1; color:var(--ink); text-transform:uppercase; -webkit-text-stroke:4px #0b0f12; paint-order:stroke fill; text-shadow:0 6px 22px rgba(0,0,0,.85); }}
.cap span.k {{ color:var(--aji); }}
.flash {{ position:absolute; inset:0; z-index:9; background:#fff; opacity:0; }}
.fx {{ position:absolute; z-index:5; }}
.note {{ position:absolute; z-index:5; font-size:110px; color:var(--aji); text-shadow:0 6px 20px rgba(0,0,0,.7); left:480px; top:900px; font-family:serif; }}
#boat {{ left:90px; top:720px; width:900px; height:560px; }}
#helmets {{ left:120px; top:820px; width:840px; height:480px; }}
#boom {{ left:90px; top:640px; width:900px; height:760px; z-index:5; }}
#tunnel {{ left:60px; top:720px; width:960px; height:620px; }}
#hanger {{ left:240px; top:820px; width:600px; height:520px; }}
#slash {{ left:60px; top:520px; width:960px; height:500px; z-index:7; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}">
<audio id="voz" class="clip" src="assets/voz.mp3" data-start="0" data-duration="{VOZ}" data-volume="1"></audio>
<audio id="sfx" class="clip" src="assets/sfx.wav" data-start="0" data-duration="{DUR}" data-volume="0.45"></audio>
<div id="cam">
<div id="tar0" class="clip tartan" data-start="0" data-duration="3.6"></div>
<div id="tar1" class="clip tartan" data-start="49.08" data-duration="{DUR-49.08:.2f}"></div>
''')
for i, (f, s, d, z0, z1) in enumerate(clips):
    P.append(f'<video id="bg{i}" class="clip bg" src="assets/{f}" data-start="{s}" data-duration="{d}" data-media-start="0" muted playsinline></video>\n')
P.append('</div>\n')
P.append(f'<div id="shade" class="clip shade" data-start="3.55" data-duration="45.55"></div>\n')
P.append('<div id="vg0" class="clip vign" data-start="0" data-duration="3.6"></div>\n')
P.append(f'<div id="vg1" class="clip vign" data-start="49.08" data-duration="{DUR-49.08:.2f}"></div>\n')
P.append('<div id="ry0" class="clip rays" data-start="0" data-duration="3.6"></div>\n')
P.append(f'<div id="ry1" class="clip rays" data-start="49.08" data-duration="{DUR-49.08:.2f}"></div>\n')

# gancho (inicio) y cierre en bucle (mismo diseño)
HOOK = '<div class="hookt"><span class="l1">PELEÓ EN LA</span><span class="l1">2ª GUERRA MUNDIAL…</span><span class="l2">CON UNA ESPADA</span></div>'
P.append(f'<div id="hk0" class="clip" data-start="0" data-duration="3.6" style="position:absolute;inset:0;z-index:6">{HOOK}</div>\n')
P.append(f'<div id="hk1" class="clip" data-start="49.08" data-duration="{DUR-49.08:.2f}" style="position:absolute;inset:0;z-index:6">{HOOK}</div>\n')
P.append(f'<div id="so0" class="clip soldier" data-start="0" data-duration="3.6">{SOLDIER.format(s="a")}</div>\n')
P.append(f'<div id="so1" class="clip soldier" data-start="49.08" data-duration="{DUR-49.08:.2f}">{SOLDIER.format(s="b")}</div>\n')

# notas musicales (gaita)
for k in range(6):
    P.append(f'<div id="nt{k}" class="clip note" data-start="3.6" data-duration="2.75">{"♪♫"[k%2]}</div>\n')

# barcaza de desembarco (Noruega)
P.append('''<svg id="boat" class="clip fx" data-start="15.0" data-duration="3.35" viewBox="0 0 300 190" overflow="visible">
<g id="waves"><path d="M-40 150 Q-20 140 0 150 T40 150 T80 150 T120 150 T160 150 T200 150 T240 150 T280 150 T320 150 T360 150 L360 200 L-40 200 Z" fill="#1d4f6e" opacity=".9"/></g>
<g id="craft"><path d="M40 90 L230 90 L220 150 L54 150 Z" fill="#56645a" stroke="#0b0f12" stroke-width="4"/>
<rect x="60" y="96" width="150" height="10" fill="#3d4940"/>
<g id="ramp"><rect x="226" y="62" width="14" height="90" fill="#6f7d72" stroke="#0b0f12" stroke-width="4"/></g>
<g fill="#0b0f12"><circle cx="90" cy="78" r="9"/><rect x="82" y="84" width="16" height="12"/><circle cx="120" cy="80" r="9"/><rect x="112" y="86" width="16" height="10"/><circle cx="150" cy="78" r="9"/><rect x="142" y="84" width="16" height="12"/></g>
<g id="piper" fill="#0b0f12"><circle cx="196" cy="70" r="10"/><rect x="186" y="78" width="20" height="18"/><rect x="176" y="50" width="3" height="28" transform="rotate(-20 178 78)"/><rect x="184" y="48" width="3" height="30" transform="rotate(-10 186 78)"/></g></g>
</svg>\n''')
P.append('''<svg id="slash" class="clip fx" data-start="17.25" data-duration="0.9" viewBox="0 0 300 150" overflow="visible"><path id="slp" d="M10 140 Q150 60 290 10" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" stroke-dasharray="340" stroke-dashoffset="340"/></svg>\n''')

# 42 cascos
hel = []
for k in range(42):
    cx = 30 + (k % 7) * 40; cy = 20 + (k // 7) * 30
    hel.append(f'<g id="hm{k}"><path d="M{cx-14} {cy+8} Q{cx-14} {cy-12} {cx} {cy-12} Q{cx+14} {cy-12} {cx+14} {cy+8} L{cx+18} {cy+10} L{cx-18} {cy+10} Z" fill="#4d5a52" stroke="#0b0f12" stroke-width="2.5"/></g>')
P.append('<svg id="helmets" class="clip fx" data-start="22.9" data-duration="2.7" viewBox="0 0 300 190" overflow="visible">' + "".join(hel) + '</svg>\n')
P.append('''<svg id="slash2" class="clip fx" data-start="25.6" data-duration="0.9" viewBox="0 0 300 150" overflow="visible" style="left:60px;top:860px;width:960px;height:480px;z-index:7"><path id="slp2" d="M10 10 Q150 80 290 140" stroke="#ffc629" stroke-width="10" fill="none" stroke-linecap="round" stroke-dasharray="340" stroke-dashoffset="340"/></svg>\n''')

# pantalla roja
P.append('<div id="red" class="clip redfull" data-start="26.85" data-duration="1.5"><div id="redt">PERO HABÍA<br>UN PROBLEMA</div></div>\n')

# granadas y explosión
P.append('''<svg id="boom" class="clip fx" data-start="29.6" data-duration="2.8" viewBox="0 0 300 250" overflow="visible">
<g id="gr1"><ellipse cx="110" cy="0" rx="14" ry="18" fill="#3e4a33" stroke="#0b0f12" stroke-width="3"/><rect x="104" y="-24" width="12" height="8" fill="#222"/><path d="M116 -20 Q128 -26 126 -10" stroke="#888" stroke-width="3" fill="none"/></g>
<g id="gr2"><ellipse cx="190" cy="0" rx="14" ry="18" fill="#3e4a33" stroke="#0b0f12" stroke-width="3"/><rect x="184" y="-24" width="12" height="8" fill="#222"/></g>
<g id="blast" opacity="0"><path d="M150 40 L168 95 L222 70 L190 118 L250 140 L188 152 L212 210 L160 170 L140 225 L128 168 L70 200 L102 148 L45 128 L106 112 L80 60 L130 94 Z" fill="#ffc629" stroke="#ff5a1f" stroke-width="6"/><circle cx="150" cy="135" r="36" fill="#fff6c2"/></g>
<g id="smk">''' + "".join(f'<circle id="sk{k}" cx="150" cy="135" r="22" fill="#3a3a3a" opacity="0"/>' for k in range(8)) + '''</g>
</svg>\n''')

# túnel (corte)
P.append('''<svg id="tunnel" class="clip fx" data-start="33.7" data-duration="2.35" viewBox="0 0 320 210" overflow="visible">
<rect x="0" y="60" width="320" height="150" fill="#4a3322" stroke="#0b0f12" stroke-width="4"/>
<g fill="#6b4a30">''' + "".join(f'<circle cx="{(k*37)%310+6}" cy="{80+(k*23)%120}" r="{3+k%4}"/>' for k in range(22)) + '''</g>
<g stroke="#c9ced1" stroke-width="3"><line x1="150" y1="0" x2="150" y2="60"/><line x1="200" y1="0" x2="200" y2="60"/><path d="M150 12 L200 12 M150 30 L200 30 M150 48 L200 48" stroke-dasharray="4 4"/></g>
<path id="tpath" d="M40 60 L40 150 L270 150 L270 60" stroke="#120c07" stroke-width="26" fill="none" stroke-linejoin="round" stroke-dasharray="560" stroke-dashoffset="560"/>
<g id="digger"><circle cx="0" cy="-8" r="7" fill="#efe6cf"/><rect x="-7" y="-2" width="14" height="14" rx="3" fill="#efe6cf"/></g>
</svg>\n''')
P.append('''<svg id="xmark" class="clip fx" data-start="36.05" data-duration="1.1" viewBox="0 0 100 100" style="left:340px;top:860px;width:400px;height:400px;z-index:6"><path id="x1" d="M15 15 L85 85" stroke="#d93a2b" stroke-width="16" stroke-linecap="round" stroke-dasharray="100" stroke-dashoffset="100"/><path id="x2" d="M85 15 L15 85" stroke="#d93a2b" stroke-width="16" stroke-linecap="round" stroke-dasharray="100" stroke-dashoffset="100"/></svg>\n''')

# percha con uniforme y espada (lema)
P.append('''<svg id="hanger" class="clip fx" data-start="45.6" data-duration="3.45" viewBox="0 0 240 210" overflow="visible">
<path d="M120 10 Q132 10 132 22 Q132 30 120 34" stroke="#c9ced1" stroke-width="4" fill="none"/>
<path d="M120 34 L30 70 L210 70 Z" fill="none" stroke="#c9ced1" stroke-width="5" stroke-linejoin="round"/>
<path d="M40 68 L200 68 L190 200 L50 200 Z" fill="#4b5a3c" stroke="#0b0f12" stroke-width="4"/>
<path d="M120 68 L100 110 L120 200 L140 110 Z" fill="#3d4a31"/>
<g fill="#d7a521"><circle cx="120" cy="120" r="4"/><circle cx="120" cy="145" r="4"/><circle cx="120" cy="170" r="4"/></g>
<rect x="62" y="88" width="30" height="8" fill="#d93a2b"/>
<g id="hsword"><rect x="196" y="40" width="10" height="150" rx="2" fill="#dfe5e8" stroke="#0b0f12" stroke-width="2.5"/><path d="M186 190 Q201 176 216 190 Q218 204 201 208 Q184 204 186 190 Z" fill="#d7a521" stroke="#0b0f12" stroke-width="3"/></g>
<g id="hcheck" opacity="0"><circle cx="40" cy="40" r="26" fill="#38c172"/><path d="M28 40 L37 50 L54 30" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/></g>
</svg>\n''')

for cid, s, d, inner in cards:
    P.append(f'<div id="c_{cid}" class="clip card" data-start="{s}" data-duration="{d}"><div id="ci_{cid}">{inner}</div></div>\n')
for gi, (gs, ge, chunk) in enumerate(groups):
    nxt = groups[gi+1][0] if gi+1 < len(groups) else DUR
    gdur = min(ge + 0.15, nxt) - gs
    ws = "".join(f'<span id="g{gi}w{j}" class="{"k" if w in KEY else ""}">{html.escape(w)}</span>' for j, (w, a, b) in enumerate(chunk))
    nch = sum(len(w) for w, _, _ in chunk)
    fs = 92 if nch <= 13 else (80 if nch <= 18 else 68)
    P.append(f'<div id="g{gi}" style="font-size:{fs}px" class="clip cap" data-start="{gs:.2f}" data-duration="{gdur:.2f}">{ws}</div>\n')
for k, t in enumerate(flash_times):
    P.append(f'<div id="fl{k}" class="clip flash" data-start="{max(t-0.05,0):.2f}" data-duration="0.5"></div>\n')

J = ["const tl = gsap.timeline({ paused: true });"]
for i, (f, s, d, z0, z1) in enumerate(clips):
    J.append(f'tl.fromTo("#bg{i}", {{scale:{z0}}}, {{scale:{z1}, duration:{d}, ease:"none"}}, {s});')
for cid, s, d, inner in cards:
    J.append(f'tl.fromTo("#ci_{cid}", {{opacity:0, scale:.8, y:40}}, {{opacity:1, scale:1, y:0, duration:.3, ease:"back.out(1.8)"}}, {s});')
    J.append(f'tl.to("#ci_{cid}", {{opacity:0, duration:.18, ease:"power2.in"}}, {s + d - 0.2:.2f});')
for gi, (gs, ge, chunk) in enumerate(groups):
    for j, (w, a, b) in enumerate(chunk):
        J.append(f'tl.fromTo("#g{gi}w{j}", {{opacity:0, y:36, scale:.6}}, {{opacity:1, y:0, scale:1, duration:.2, ease:"back.out(2.5)"}}, {a:.2f});')
for k, t in enumerate(flash_times):
    peak = .85 if t in (17.30, 26.85, 30.30) else .45
    J.append(f'tl.fromTo("#fl{k}", {{opacity:0}}, {{opacity:{peak}, duration:.05}}, {max(t-0.04,0):.2f});')
    J.append(f'tl.to("#fl{k}", {{opacity:0, duration:.28, ease:"power2.out"}}, {t+0.03:.2f});')

# gancho: rayos giran, soldado con espada que brilla (igual al inicio y al final)
for r, (s, d) in enumerate([(0, 3.6), (49.08, DUR-49.08)]):
    J.append(f'tl.fromTo("#ry{r}", {{rotation:0}}, {{rotation:40, duration:{d:.2f}, ease:"none"}}, {s});')
for suf, s in (("a", 0.0), ("b", 49.08)):
    J.append(f'tl.fromTo("#glintbar{suf}", {{y:0}}, {{y:180, duration:.6, ease:"power1.inOut", repeat:2, repeatDelay:.35}}, {s+0.1:.2f});')
    J.append(f'tl.fromTo("#arm{suf}", {{rotation:-4, svgOrigin:"246 236"}}, {{rotation:4, svgOrigin:"246 236", duration:.6, ease:"sine.inOut", yoyo:true, repeat:5}}, {s:.2f});')
    J.append(f'tl.fromTo("#pipes{suf}", {{scale:1, svgOrigin:"110 250"}}, {{scale:1.05, svgOrigin:"110 250", duration:.3, ease:"sine.inOut", yoyo:true, repeat:11}}, {s:.2f});')
J.append('tl.fromTo("#hk0 .l2", {scale:1}, {scale:1.06, duration:.18, yoyo:true, repeat:1, ease:"power2.out"}, 2.42);')
J.append('tl.to("#hk0", {opacity:0, duration:.15}, 3.45); tl.to("#so0", {opacity:0, duration:.15}, 3.45);')
J.append('tl.fromTo("#hk1", {opacity:0}, {opacity:1, duration:.2}, 49.08); tl.fromTo("#so1", {opacity:0, scale:.9}, {opacity:1, scale:1, duration:.3}, 49.08);')

# notas
for k in range(6):
    t0 = 3.65 + k*0.38
    J.append(f'tl.fromTo("#nt{k}", {{x:{(k%3-1)*160}, y:0, opacity:0, rotation:-15}}, {{x:{(k%3-1)*260 + (60 if k%2 else -60)}, y:-520, opacity:1, rotation:15, duration:1.6, ease:"power1.out"}}, {t0:.2f});')
    J.append(f'tl.to("#nt{k}", {{opacity:0, duration:.3}}, {t0+1.3:.2f});')
# nombre: píldora
J.append('tl.fromTo("#pillbr", {opacity:0, scale:.5}, {opacity:1, scale:1, duration:.25, ease:"back.out(2)"}, 8.1);')
J.append('tl.fromTo("#ci_loco .stamp", {scale:3, rotation:-30}, {scale:1, rotation:-8, duration:.18, ease:"power4.in"}, 9.98);')
# contadores de año
J.append('const y1={v:1900}; tl.to(y1, {v:1941, duration:1.2, ease:"power2.out", onUpdate:()=>{document.getElementById("yr1").textContent=Math.round(y1.v)}}, 12.5);')
J.append('const y2={v:1941}; tl.to(y2, {v:1943, duration:.7, ease:"power1.out", onUpdate:()=>{document.getElementById("yr2").textContent=Math.round(y2.v)}}, 18.6);')
# barcaza
J.append('tl.fromTo("#boat", {x:-700, opacity:1}, {x:0, duration:.7, ease:"power2.out"}, 15.02);')
J.append('tl.fromTo("#waves", {x:0}, {x:-80, duration:3.3, ease:"none"}, 15.0);')
J.append('tl.to("#craft", {y:-6, rotation:1.5, svgOrigin:"135 120", duration:.4, yoyo:true, repeat:7, ease:"sine.inOut"}, 15.0);')
J.append('tl.to("#ramp", {rotation:80, svgOrigin:"233 150", duration:.45, ease:"bounce.out"}, 15.7);')
J.append('tl.to("#piper", {x:70, y:60, duration:.9, ease:"power1.inOut"}, 16.2);')
J.append('tl.to("#slp", {attr:{"stroke-dashoffset":0}, duration:.2, ease:"power3.out"}, 17.28);')
J.append('tl.to("#slash", {opacity:0, duration:.3}, 17.75);')
# 42 cascos + contador
for k in range(42):
    J.append(f'tl.fromTo("#hm{k}", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:.15, ease:"back.out(3)"}}, {22.95 + k*0.05:.2f});')
J.append('const c42={v:0}; tl.to(c42, {v:42, duration:2.1, ease:"power1.out", onUpdate:()=>{document.getElementById("cnt42").textContent=Math.round(c42.v)}}, 22.95);')
J.append('tl.to("#slp2", {attr:{"stroke-dashoffset":0}, duration:.2, ease:"power3.out"}, 25.65);')
J.append('tl.to("#slash2", {opacity:0, duration:.3}, 26.2);')
# pantalla roja
J.append('tl.fromTo("#red", {opacity:0}, {opacity:1, duration:.08}, 26.85);')
J.append('tl.fromTo("#redt", {scale:1.6}, {scale:1, duration:.25, ease:"power3.out"}, 26.86);')
# granadas y sacudida máxima
J.append('tl.fromTo("#gr1", {y:-500, rotation:0}, {y:130, rotation:540, svgOrigin:"110 0", duration:.6, ease:"power2.in"}, 29.65);')
J.append('tl.fromTo("#gr2", {y:-620, rotation:0}, {y:130, rotation:-500, svgOrigin:"190 0", duration:.62, ease:"power2.in"}, 29.7);')
J.append('tl.to(["#gr1","#gr2"], {opacity:0, duration:.05}, 30.3);')
J.append('tl.fromTo("#blast", {opacity:1, scale:.2, svgOrigin:"150 135"}, {opacity:1, scale:1.3, svgOrigin:"150 135", duration:.35, ease:"power4.out"}, 30.3);')
J.append('tl.to("#blast", {opacity:0, duration:.5}, 30.75);')
for k in range(8):
    ang = k*45*math.pi/180
    J.append(f'tl.fromTo("#sk{k}", {{opacity:.55, x:0, y:0, scale:1, svgOrigin:"150 135"}}, {{opacity:0, x:{110*math.cos(ang):.0f}, y:{90*math.sin(ang)-30:.0f}, scale:3.2, svgOrigin:"150 135", duration:1.6, ease:"power2.out"}}, 30.6);')
for k in range(12):
    a = 34 if k < 6 else 14
    J.append(f'tl.to("#cam", {{x:{a*math.sin(k*2.3):.1f}, y:{a*math.cos(k*1.7):.1f}, duration:.06}}, {30.3+k*0.06:.2f});')
J.append('tl.to("#cam", {x:0, y:0, duration:.15}, 31.05);')
for k in range(5):
    J.append(f'tl.to("#cam", {{x:{16*math.sin(k*2.1):.1f}, y:{16*math.cos(k*1.3):.1f}, duration:.06}}, {17.3+k*0.06:.2f});')
J.append('tl.to("#cam", {x:0, y:0, duration:.12}, 17.62);')
J.append('tl.fromTo("#ci_cap .stamp", {scale:3, rotation:-30}, {scale:1, rotation:-8, duration:.16, ease:"power4.in"}, 32.47);')
# túnel
J.append('tl.to("#tpath", {attr:{"stroke-dashoffset":0}, duration:1.9, ease:"none"}, 33.8);')
J.append('tl.fromTo("#digger", {x:40, y:60}, {keyframes:[{x:40, y:150, duration:.35}, {x:270, y:150, duration:1.2}, {x:270, y:55, duration:.35}], ease:"none"}, 33.8);')
J.append('tl.to("#x1", {attr:{"stroke-dashoffset":0}, duration:.15}, 36.08); tl.to("#x2", {attr:{"stroke-dashoffset":0}, duration:.15}, 36.2);')
# percha
J.append('tl.fromTo("#hanger", {y:-300, rotation:-8}, {y:0, rotation:0, duration:.6, ease:"bounce.out"}, 45.62);')
J.append('tl.fromTo("#hsword", {y:-260, opacity:0}, {y:0, opacity:1, duration:.35, ease:"power3.in"}, 47.7);')
J.append('tl.to("#hcheck", {opacity:1, duration:.2}, 48.1);')
J.append('window.__timelines = window.__timelines || {}; window.__timelines["main"] = tl;')
P.append("</div>\n<script>\n" + "\n".join(J) + "\n</script>\n</body>\n</html>\n")
open(OUT, "w").write("".join(P))
print(len(groups), "grupos", DUR)
