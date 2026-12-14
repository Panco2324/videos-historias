import html, math

W, H = 1080, 1920
VOZ = 54.52
DUR = round(VOZ + 0.6, 2)
OUT = "/home/claude/short/index.html"

segs = [
    (0.02, 2.87, "El Muro de Berlín cayó por un papel mal leído."),
    (3.39, 4.69, "Y por una sola palabra:"),
    (5.13, 6.22, "inmediatamente."),
    (6.89, 10.81, "9 de noviembre de 1989, Berlín Oriental."),
    (11.33, 13.64, "Günter Schabowski, vocero del gobierno,"),
    (13.89, 16.39, "da una rueda de prensa en vivo por televisión."),
    (16.87, 20.83, "Al pasar, le entregan una nota con nuevas reglas para viajar al oeste."),
    (21.26, 22.52, "Un periodista pregunta:"),
    (22.90, 23.62, "¿desde cuándo?"),
    (24.16, 25.70, "Schabowski revisa el papel,"),
    (26.12, 26.57, "duda…"),
    (27.08, 27.78, "y responde:"),
    (28.17, 29.09, "inmediatamente,"),
    (29.37, 30.03, "sin demora."),
    (30.63, 31.76, "Pero había un problema."),
    (32.22, 34.54, "La regla empezaba recién al día siguiente."),
    (34.94, 36.88, "Y a los guardias nadie les avisó."),
    (37.41, 38.02, "Esa noche,"),
    (38.26, 41.99, "miles de berlineses llegan al paso de Bornholmer Straße gritando:"),
    (42.34, 43.37, "¡abran la puerta!"),
    (43.89, 47.97, "A las 11:30, el oficial a cargo abre la barrera sin ninguna orden."),
    (48.38, 49.35, "Miles cruzan."),
    (49.84, 51.30, "28 años de muro,"),
    (51.54, 52.90, "derribados en una noche."),
    (53.34, 54.52, "Y todo porque…"),
]
KEY = {"Muro", "Berlín", "cayó", "papel", "leído.", "palabra:", "inmediatamente.", "inmediatamente,", "9", "noviembre", "1989,",
       "Oriental.", "Schabowski,", "Schabowski", "vivo", "televisión.", "nota", "oeste.", "¿desde", "cuándo?", "duda…",
       "demora.", "problema.", "siguiente.", "nadie", "avisó.", "noche,", "miles", "Bornholmer", "Straße", "¡abran", "puerta!",
       "11:30,", "barrera", "ninguna", "orden.", "Miles", "cruzan.", "28", "años", "derribados", "noche.", "porque…"}

groups = []
for s, e, text in segs:
    words = text.split()
    lens = [len(w) + 1 for w in words]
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

# (archivo, inicio, duración, offset, zoom de, zoom a, filtro, object-position)
clips = [
    ("c_maquina.mp4", 3.30, 3.55, 2.0, 1.2, 1.05, "saturate(.5) sepia(.35) brightness(.55)", "50% 50%"),
    ("c_torre.mp4", 6.85, 4.45, 1.0, 1.05, 1.18, "saturate(.6) brightness(.6)", "50% 50%"),
    ("c_teles.mp4", 11.30, 5.55, 0.5, 1.15, 1.0, "saturate(.7) brightness(.55)", "50% 50%"),
    ("c_carta.mp4", 16.85, 4.40, 2.0, 1.3, 1.15, "blur(6px) sepia(.5) brightness(.45)", "50% 50%"),
    ("c_teles2.mp4", 21.25, 2.85, 1.0, 1.0, 1.15, "saturate(.6) brightness(.5)", "50% 50%"),
    ("c_alambre.mp4", 34.90, 2.50, 4.0, 1.2, 1.05, "saturate(.4) brightness(.55)", "50% 50%"),
    ("c_multitud.mp4", 37.40, 6.45, 3.0, 1.25, 1.05, "blur(2px) saturate(.35) sepia(.45) brightness(.5)", "50% 60%"),
    ("c_brandeburgo.mp4", 48.35, 2.6, 3.5, 1.0, 1.12, "saturate(.6) brightness(.55)", "50% 50%"),
]
flash_times = [3.35, 6.85, 11.3, 13.85, 16.85, 21.25, 24.1, 28.12, 30.6, 32.2, 34.9, 37.4, 42.3, 43.85, 46.7, 48.35, 49.8, 51.5, 53.3]
BIG_FLASH = {28.12, 42.3, 46.7}

cards = [
    ("hook", 0.0, 3.2, '<div class="hook"><span>EL MURO CAYÓ</span><span class="y">POR UN PAPEL</span></div>', 170),
    ("word", 3.35, 3.4, '<div class="strip"><small>UNA SOLA PALABRA</small><b id="typew"></b></div>', 330),
    ("cal", 6.85, 2.15, '<div class="cal"><div class="ct">NOVIEMBRE</div><b id="calday">7</b><div class="cy">1989</div></div>', 280),
    ("tag", 11.3, 2.5, '<div class="tag"><small>VOCERO DEL GOBIERNO · RDA</small><b>GÜNTER</b><b>SCHABOWSKI</b></div>', 360),
    ("ask", 21.25, 2.8, '<div class="hook" data-layout-allow-overlap><span>¿DESDE</span><span class="y">CUÁNDO?</span></div>', 300),
    ("boom", 28.12, 2.3, '<div class="blast"><span>¡INMEDIATAMENTE!</span><em>SIN DEMORA</em></div>', 560),
    ("prob", 30.6, 1.55, '<div class="alarm"><span>PERO HABÍA</span><span class="y">UN PROBLEMA</span></div>', 560),
    ("night", 37.4, 0.85, '<div class="place"><b>ESA NOCHE</b></div>', 420),
    ("miles", 38.25, 1.8, '<div class="big"><b>MILES</b><small>DE BERLINESES</small></div>', 330),
    ("open", 42.3, 1.55, '<div class="hook"><span>¡ABRAN</span><span class="y">LA PUERTA!</span></div>', 330),
    ("cross", 48.35, 1.45, '<div class="place"><b>MILES</b><em>CRUZAN</em></div>', 260),
    ("years", 49.8, 1.7, '<div class="big"><b id="yrs">0</b><small>AÑOS DE MURO</small><em id="yrr">1961 → 1989</em></div>', 260),
    ("end", 53.3, DUR - 53.3, '<div class="hook"><span>Y TODO</span><span class="y">PORQUE…</span></div>', 170),
]
labels = [
    ("l_map", 9.0, 2.2, 230, '<small>ALEMANIA DIVIDIDA</small><span class="y">BERLÍN</span> ORIENTAL'),
    ("l_tv", 13.85, 2.95, 260, 'RUEDA DE PRENSA<br><span class="y">EN VIVO</span>'),
    ("l_note", 16.85, 4.35, 240, 'UNA NOTA CON<br><span class="y">NUEVAS REGLAS</span>'),
    ("l_read", 24.1, 3.95, 240, 'REVISA EL PAPEL…<br><span class="y" id="duda">DUDA</span>'),
    ("l_cal2", 32.2, 2.65, 230, 'LA REGLA EMPEZABA<br><span class="y">AL DÍA SIGUIENTE</span>'),
    ("l_guard", 34.9, 2.45, 240, 'A LOS GUARDIAS<br><span class="y">NADIE LES AVISÓ</span>'),
    ("l_sign", 40.05, 2.2, 250, '<small>PASO FRONTERIZO</small>'),
    ("l_clock", 43.85, 1.85, 240, '<small>ESA NOCHE · BERLÍN</small><span class="y">23:30</span>'),
    ("l_bar", 45.7, 2.6, 1440, 'EL OFICIAL A CARGO<br><span class="y">ABRE LA BARRERA</span>'),
    ("l_fall", 51.5, 1.8, 240, 'DERRIBADOS<br><span class="y">EN UNA NOCHE</span>'),
]

CSS = f'''
:root {{ --noche:#0c0f14; --noche2:#1b2230; --conc:#9a9a94; --conc2:#c9c7bd; --papel:#efe6d0; --amar:#ffc629; --rojo:#d7263d; --tinta:#16181c; --cel:#7fb4ff; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:var(--noche); }}
#root {{ position:relative; width:{W}px; height:{H}px; font-family:"Montserrat", sans-serif; background:var(--noche); }}
#cam {{ position:absolute; inset:-40px; z-index:1; }}
.bg {{ position:absolute; inset:40px; width:{W}px; height:{H}px; object-fit:cover; z-index:2; }}
.gbg {{ position:absolute; inset:0; z-index:1; background:radial-gradient(circle at 50% 30%, #2a3346 0%, #141a25 55%, #07090d 100%); }}
.beam {{ position:absolute; z-index:1; width:220px; height:2300px; top:-200px; background:linear-gradient(180deg, rgba(255,240,190,.0) 0%, rgba(255,240,190,.20) 70%, rgba(255,240,190,.38) 100%); filter:blur(6px); transform-origin:50% 100%; }}
.redbg {{ position:absolute; inset:0; z-index:3; background:radial-gradient(circle at 50% 45%, #ff3b4f 0%, #a4111f 55%, #3d050b 100%); opacity:0; }}
.rays {{ position:absolute; left:-460px; top:-300px; width:2000px; height:2000px; z-index:3; background:repeating-conic-gradient(from 0deg, rgba(255,198,41,.16) 0deg 8deg, rgba(255,198,41,0) 8deg 16deg); border-radius:50%; opacity:0; }}
.shade {{ position:absolute; inset:0; z-index:4; background:linear-gradient(180deg, rgba(7,9,13,.72) 0%, rgba(7,9,13,.25) 30%, rgba(7,9,13,.10) 50%, rgba(7,9,13,.70) 68%, rgba(7,9,13,.93) 100%); }}
#fx {{ position:absolute; inset:0; z-index:5; }}
.fx {{ position:absolute; z-index:5; overflow:visible; }}
.card {{ position:absolute; left:0; right:0; z-index:7; text-align:center; }}
.hook span {{ display:block; font-family:"Oswald", sans-serif; font-weight:700; font-size:150px; line-height:1.0; color:#fff; text-transform:uppercase; -webkit-text-stroke:4px #07090d; paint-order:stroke fill; text-shadow:0 8px 34px rgba(0,0,0,.85); }}
.hook .y {{ color:var(--amar); font-size:160px; }}
.strip {{ display:inline-block; padding:34px 50px 30px; background:var(--papel); border-radius:8px; box-shadow:0 26px 60px rgba(0,0,0,.6); transform:rotate(-2deg); min-width:900px; }}
.strip small {{ display:block; font-family:"Space Mono", monospace; font-weight:700; font-size:40px; letter-spacing:.18em; color:#6a5a3a; }}
.strip b {{ display:block; height:150px; font-family:"Space Mono", monospace; font-weight:700; font-size:92px; line-height:150px; color:var(--rojo); letter-spacing:-.02em; }}
.cal {{ display:inline-block; width:560px; background:#fff; border-radius:24px; overflow:hidden; box-shadow:0 30px 70px rgba(0,0,0,.6); }}
.cal .ct {{ background:var(--rojo); color:#fff; font-family:"Oswald", sans-serif; font-weight:700; font-size:78px; padding:14px 0; letter-spacing:.06em; }}
.cal b {{ display:block; font-family:"Oswald", sans-serif; font-weight:700; font-size:330px; line-height:1.0; color:var(--tinta); }}
.cal .cy {{ font-family:"Space Mono", monospace; font-weight:700; font-size:70px; color:#555; padding-bottom:22px; }}
.tag {{ display:inline-block; padding:40px 70px 40px; background:var(--papel); border:6px solid var(--tinta); border-radius:16px; box-shadow:0 26px 60px rgba(0,0,0,.6); transform:rotate(-2deg); }}
.tag small {{ display:block; font-family:"Space Mono", monospace; font-weight:700; font-size:36px; letter-spacing:.12em; color:var(--rojo); margin-bottom:10px; }}
.tag b {{ display:block; font-family:"Oswald", sans-serif; font-weight:700; font-size:140px; line-height:1.05; color:var(--tinta); }}
.blast span {{ display:block; font-family:"Oswald", sans-serif; font-weight:700; font-size:128px; line-height:1.0; color:#fff; -webkit-text-stroke:5px #3d050b; paint-order:stroke fill; text-shadow:0 10px 40px rgba(0,0,0,.7); }}
.blast em {{ display:inline-block; margin-top:30px; font-style:normal; font-family:"Oswald", sans-serif; font-weight:700; font-size:100px; color:var(--tinta); background:var(--amar); padding:8px 46px; border-radius:14px; transform:rotate(-3deg); }}
.alarm {{ background:var(--rojo); padding:50px 0; box-shadow:0 30px 70px rgba(0,0,0,.6); transform:rotate(-3deg) scale(1.08); }}
.alarm span {{ display:block; font-family:"Oswald", sans-serif; font-weight:700; font-size:140px; line-height:1.05; color:#fff; }}
.alarm .y {{ color:var(--amar); }}
.place b {{ display:block; font-family:"Oswald", sans-serif; font-weight:700; font-size:180px; line-height:1.02; color:#fff; -webkit-text-stroke:4px #07090d; paint-order:stroke fill; text-shadow:0 8px 40px rgba(0,0,0,.9); }}
.place em {{ display:block; font-style:normal; font-family:"Oswald", sans-serif; font-weight:700; font-size:150px; color:var(--amar); -webkit-text-stroke:4px #07090d; paint-order:stroke fill; text-shadow:0 8px 40px rgba(0,0,0,.9); }}
.big b {{ display:block; font-family:"Oswald", sans-serif; font-weight:700; font-size:300px; line-height:.95; color:var(--amar); -webkit-text-stroke:5px #07090d; paint-order:stroke fill; text-shadow:0 8px 40px rgba(0,0,0,.8); font-variant-numeric:tabular-nums; }}
.big small {{ display:block; font-family:"Oswald", sans-serif; font-weight:700; font-size:90px; color:#fff; -webkit-text-stroke:3px #07090d; paint-order:stroke fill; text-shadow:0 6px 24px rgba(0,0,0,.9); }}
.big em {{ display:block; margin-top:10px; font-style:normal; font-family:"Space Mono", monospace; font-weight:700; font-size:54px; color:var(--conc2); text-shadow:0 4px 18px rgba(0,0,0,.9); }}
.lbl {{ position:absolute; left:0; right:0; z-index:7; text-align:center; font-family:"Oswald", sans-serif; font-weight:700; font-size:84px; line-height:1.05; color:#fff; text-transform:uppercase; -webkit-text-stroke:3px #07090d; paint-order:stroke fill; text-shadow:0 6px 26px rgba(0,0,0,.9); }}
.lbl .y {{ color:var(--amar); }}
.lbl small {{ display:block; font-family:"Space Mono", monospace; font-size:40px; letter-spacing:.14em; color:var(--conc2); -webkit-text-stroke:0; }}
#l_clock .y {{ font-size:190px; font-family:"Space Mono", monospace; }}
.cap {{ position:absolute; left:40px; right:40px; top:1250px; z-index:9; display:flex; flex-wrap:wrap; justify-content:center; gap:6px 0; overflow:visible; }}
.cap span {{ display:inline-block; padding:0 14px; font-weight:900; line-height:1.1; color:#fff; text-transform:uppercase; -webkit-text-stroke:3px #07090d; paint-order:stroke fill; text-shadow:0 6px 22px rgba(0,0,0,.85); }}
.cap span.k {{ color:var(--amar); }}
.flash {{ position:absolute; inset:0; z-index:10; background:#fff; opacity:0; }}
.dust {{ position:absolute; z-index:6; width:260px; height:260px; border-radius:50%; background:radial-gradient(closest-side, rgba(190,185,170,.85), rgba(190,185,170,0)); opacity:0; }}
'''

# ---------- SVGs nuevos: Muro de Berlín ----------
def wall(idp, crack=True):
    # 6 losas del muro (perfil en L con tubo redondo arriba) + nota de papel delante
    slabs = []
    for k in range(6):
        x = 10 + k * 87
        g = (f'<g id="{idp}s{k}"><rect x="{x}" y="70" width="84" height="200" fill="#bdbab0" stroke="#5c5a54" stroke-width="3"/>'
             f'<rect x="{x}" y="70" width="84" height="200" fill="url(#{idp}grad)"/>'
             f'<rect x="{x-2}" y="52" width="88" height="22" rx="11" fill="#d6d3c8" stroke="#5c5a54" stroke-width="3"/>'
             f'<path d="M{x+8} 120 l20 10 M{x+50} 200 l14 -8 M{x+20} 240 l30 4" stroke="#8d8a80" stroke-width="2" fill="none"/></g>')
        slabs.append(g)
    cracks = ''
    if crack:
        cracks = (f'<path id="{idp}cr" d="M270 52 L262 98 L280 130 L258 176 L276 214 L264 270" stroke="#1b1b1b" stroke-width="6" fill="none" stroke-dasharray="260" stroke-dashoffset="260"/>'
                  f'<path id="{idp}cr2" d="M262 98 L236 112 M280 130 L306 140 M258 176 L232 196" stroke="#1b1b1b" stroke-width="4" fill="none" stroke-dasharray="120" stroke-dashoffset="120"/>')
    note = (f'<g id="{idp}note"><g transform="translate(200,110) rotate(-8)"><rect x="0" y="0" width="150" height="190" fill="#f4ecd8" stroke="#3a3326" stroke-width="3"/>'
            f'<path d="M120 0 L150 30 L120 30 Z" fill="#d9cfb6" stroke="#3a3326" stroke-width="2"/>'
            + ''.join(f'<rect x="16" y="{40+i*22}" width="{118 if i%3 else 90}" height="7" fill="#8b8270"/>' for i in range(6))
            + f'<rect x="12" y="104" width="126" height="16" fill="#ffc629" opacity=".75"/></g></g>')
    return (f'<defs><linearGradient id="{idp}grad" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></linearGradient></defs>'
            f'<rect x="0" y="268" width="540" height="14" fill="#2b2f36"/>' + ''.join(slabs) + cracks + note)

SVG_WALL_HOOK = f'<svg id="wallA" class="clip fx" style="left:0; top:590px; width:1080px; height:600px;" data-start="0" data-duration="3.3" viewBox="0 0 540 300">{wall("a")}</svg>\n'
SVG_WALL_FALL = f'<svg id="wallB" class="clip fx" style="left:0; top:590px; width:1080px; height:600px;" data-start="51.45" data-duration="1.9" viewBox="0 0 540 300">{wall("b", False)}</svg>\n'
SVG_WALL_END = f'<svg id="wallC" class="clip fx" style="left:0; top:590px; width:1080px; height:600px;" data-start="53.3" data-duration="{DUR-53.3:.2f}" viewBox="0 0 540 300">{wall("c")}</svg>\n'

# mapa esquemático de Berlín dividido
SVG_MAP = '''<svg id="bmap" class="clip fx" style="left:90px; top:420px; width:900px; height:780px;" data-start="8.95" data-duration="1.95" viewBox="0 0 450 390">
<rect x="10" y="10" width="430" height="370" rx="26" fill="#1b2230" stroke="#3a4558" stroke-width="3"/>
<path d="M40 60 Q120 40 200 70 Q240 140 220 210 Q230 300 160 340 Q80 350 50 290 Q30 180 40 60 Z" fill="#2c3648"/>
<path d="M200 70 Q300 40 410 80 Q430 200 400 330 Q300 360 160 340 Q230 300 220 210 Q240 140 200 70 Z" fill="#3a2a2e"/>
<path id="wline" d="M200 70 Q240 140 220 210 Q230 300 160 340" stroke="#d7263d" stroke-width="9" fill="none" stroke-dasharray="320" stroke-dashoffset="320"/>
<text x="120" y="200" font-family="Oswald" font-weight="700" font-size="30" fill="#9fb0c8" text-anchor="middle">OESTE</text>
<g id="mpin"><path d="M320 150 q0 -38 32 -38 q32 0 32 38 q0 26 -32 62 q-32 -36 -32 -62 Z" fill="#ffc629" stroke="#07090d" stroke-width="4"/><circle cx="352" cy="150" r="12" fill="#07090d"/></g>
<text x="320" y="262" font-family="Oswald" font-weight="700" font-size="34" fill="#ffc629" text-anchor="middle">ESTE</text>
<text x="225" y="378" font-family="Space Mono" font-weight="700" font-size="20" fill="#d7263d" text-anchor="middle">— EL MURO —</text>
</svg>
'''

# televisor antiguo con silueta en mesa de prensa y micrófonos
SVG_TV = '''<svg id="tv" class="clip fx" style="left:140px; top:520px; width:800px; height:700px;" data-start="13.85" data-duration="2.95" viewBox="0 0 400 350">
<rect x="10" y="20" width="380" height="290" rx="34" fill="#4a3a2a" stroke="#1a130c" stroke-width="6"/>
<rect x="36" y="44" width="270" height="230" rx="30" fill="#0c1016"/>
<g id="tvpic"><rect x="36" y="44" width="270" height="230" rx="30" fill="#25344a"/>
<circle cx="171" cy="140" r="30" fill="#0c1016"/><path d="M111 240 Q116 180 171 176 Q226 180 231 240 Z" fill="#0c1016"/>
<rect x="56" y="228" width="230" height="40" fill="#3b2d22"/>
<g fill="#111"><rect x="120" y="196" width="8" height="34"/><rect x="160" y="190" width="8" height="40"/><rect x="200" y="196" width="8" height="34"/></g>
<g fill="#888"><ellipse cx="124" cy="194" rx="9" ry="12"/><ellipse cx="164" cy="188" rx="9" ry="12"/><ellipse cx="204" cy="194" rx="9" ry="12"/></g></g>
<g opacity=".25">''' + ''.join(f'<rect x="36" y="{46+i*8}" width="270" height="3" fill="#000"/>' for i in range(28)) + '''</g>
<g id="live"><rect x="190" y="56" width="104" height="30" rx="6" fill="#d7263d"/><circle cx="206" cy="71" r="7" fill="#fff"/><text x="256" y="80" font-family="Oswald" font-weight="700" font-size="22" fill="#fff" text-anchor="middle">EN VIVO</text></g>
<circle cx="348" cy="90" r="18" fill="#b8a07a" stroke="#1a130c" stroke-width="4"/><circle cx="348" cy="150" r="18" fill="#b8a07a" stroke="#1a130c" stroke-width="4"/>
<g fill="#1a130c">''' + ''.join(f'<rect x="330" y="{196+i*12}" width="36" height="5"/>' for i in range(6)) + '''</g>
<path d="M90 310 L70 345 M310 310 L330 345" stroke="#1a130c" stroke-width="10" stroke-linecap="round"/>
<path d="M150 20 L110 -30 M250 20 L290 -30" stroke="#888" stroke-width="5"/>
</svg>
'''

# mano que entrega una nota con reglas
SVG_NOTE = '''<svg id="handnote" class="clip fx" style="left:120px; top:470px; width:860px; height:760px;" data-start="16.9" data-duration="4.0" viewBox="0 0 430 380">
<g id="nsheet"><rect x="60" y="20" width="270" height="340" fill="#f4ecd8" stroke="#3a3326" stroke-width="4"/>
<text x="195" y="64" font-family="Space Mono" font-weight="700" font-size="17" fill="#3a3326" text-anchor="middle">NUEVAS REGLAS</text>
<text x="195" y="88" font-family="Space Mono" font-weight="700" font-size="17" fill="#3a3326" text-anchor="middle">PARA VIAJAR</text>
<rect x="84" y="100" width="222" height="3" fill="#3a3326"/>''' + ''.join(f'<rect x="84" y="{122+i*24}" width="{222 if i%4 else 170}" height="8" fill="#9a907c"/>' for i in range(8)) + '''
<g id="westarr"><rect x="96" y="312" width="200" height="34" rx="6" fill="#ffc629"/><text x="196" y="337" font-family="Oswald" font-weight="700" font-size="24" fill="#16181c" text-anchor="middle">→ AL OESTE</text></g></g>
<g id="nhand"><path d="M330 250 Q360 236 430 240 L430 300 Q380 304 344 296 Q312 292 300 276 Q296 262 330 250 Z" fill="#d8b08a" stroke="#5a3d26" stroke-width="4"/>
<path d="M300 276 Q286 268 296 256 Q306 250 330 256" fill="#d8b08a" stroke="#5a3d26" stroke-width="4"/>
<rect x="420" y="232" width="40" height="76" fill="#2b2f36"/></g>
</svg>
'''

# micrófono de periodista
SVG_MIC = '''<svg id="mic" class="clip fx" style="left:-40px; top:700px; width:760px; height:520px;" data-start="21.3" data-duration="2.75" viewBox="0 0 380 260">
<g id="micg"><rect x="0" y="150" width="230" height="30" rx="12" fill="#2b2f36" transform="rotate(-18 230 165)"/>
<g transform="rotate(-18 230 165)"><rect x="200" y="140" width="40" height="50" rx="6" fill="#d7263d"/><text x="220" y="171" font-family="Oswald" font-weight="700" font-size="16" fill="#fff" text-anchor="middle">TV</text>
<ellipse cx="275" cy="165" rx="42" ry="46" fill="#3c4048"/>''' + ''.join(f'<path d="M{245+i*12} 125 L{245+i*12} 205" stroke="#22252b" stroke-width="3"/>' for i in range(6)) + '''</g></g>
<g id="waves" fill="none" stroke="#ffc629" stroke-width="6" stroke-linecap="round"><path d="M330 90 Q350 110 340 136"/><path d="M350 70 Q382 108 362 150"/></g>
</svg>
'''

# papel con lupa que lo recorre (duda)
SVG_READ = '''<svg id="readp" class="clip fx" style="left:160px; top:480px; width:760px; height:760px;" data-start="24.12" data-duration="3.9" viewBox="0 0 380 380">
<rect x="50" y="20" width="280" height="340" fill="#f4ecd8" stroke="#3a3326" stroke-width="4" transform="rotate(3 190 190)"/>
<g transform="rotate(3 190 190)">''' + ''.join(f'<rect x="76" y="{60+i*26}" width="{228 if i%3 else 180}" height="9" fill="#9a907c"/>' for i in range(11)) + '''</g>
<g id="loupe"><circle cx="0" cy="0" r="58" fill="rgba(255,255,255,.18)" stroke="#d9b45a" stroke-width="12"/><rect x="38" y="38" width="22" height="90" rx="10" fill="#4a3a2a" transform="rotate(-45 49 49)"/></g>
<g id="dots" fill="#d7263d"><circle cx="150" cy="380" r="12"/><circle cx="190" cy="380" r="12"/><circle cx="230" cy="380" r="12"/></g>
</svg>
'''

# dos hojas de calendario: 9 tachado / 10 marcado
SVG_CAL2 = '''<svg id="cal2" class="clip fx" style="left:90px; top:540px; width:900px; height:620px;" data-start="32.2" data-duration="2.65" viewBox="0 0 450 310">
<g id="p9"><rect x="20" y="30" width="190" height="230" rx="16" fill="#fff"/><rect x="20" y="30" width="190" height="50" rx="16" fill="#d7263d"/><rect x="20" y="62" width="190" height="18" fill="#d7263d"/>
<text x="115" y="66" font-family="Oswald" font-weight="700" font-size="30" fill="#fff" text-anchor="middle">NOV 1989</text>
<text x="115" y="210" font-family="Oswald" font-weight="700" font-size="130" fill="#16181c" text-anchor="middle">9</text>
<path id="x9" d="M50 110 L180 240 M180 110 L50 240" stroke="#d7263d" stroke-width="12" stroke-linecap="round" stroke-dasharray="190" stroke-dashoffset="190"/></g>
<g id="p10"><rect x="240" y="30" width="190" height="230" rx="16" fill="#fff"/><rect x="240" y="30" width="190" height="50" rx="16" fill="#d7263d"/><rect x="240" y="62" width="190" height="18" fill="#d7263d"/>
<text x="335" y="66" font-family="Oswald" font-weight="700" font-size="30" fill="#fff" text-anchor="middle">NOV 1989</text>
<text x="335" y="210" font-family="Oswald" font-weight="700" font-size="130" fill="#16181c" text-anchor="middle">10</text>
<ellipse id="o10" cx="335" cy="168" rx="80" ry="72" stroke="#2f9e44" stroke-width="10" fill="none" stroke-dasharray="480" stroke-dashoffset="480"/></g>
</svg>
'''

# caseta de guardia con teléfono mudo
SVG_GUARD = '''<svg id="guard" class="clip fx" style="left:190px; top:560px; width:700px; height:660px;" data-start="34.95" data-duration="2.4" viewBox="0 0 350 330">
<rect x="40" y="70" width="230" height="240" fill="#6c7366" stroke="#1d201b" stroke-width="5"/>
<path d="M24 76 L155 20 L286 76 Z" fill="#3c4238" stroke="#1d201b" stroke-width="5"/>
<rect x="70" y="110" width="170" height="90" fill="#9ec3d8" stroke="#1d201b" stroke-width="5"/>
<circle cx="155" cy="160" r="22" fill="#1d201b"/><path d="M125 200 Q130 176 155 176 Q180 176 185 200 Z" fill="#1d201b"/><rect x="134" y="134" width="42" height="10" fill="#2f3a2a"/>
<g id="phone"><rect x="200" y="240" width="110" height="60" rx="12" fill="#1d201b"/><path d="M196 236 Q255 200 314 236 L304 250 Q255 224 206 250 Z" fill="#2c302b"/><circle cx="255" cy="270" r="16" fill="#555"/></g>
<g id="nox"><circle cx="300" cy="210" r="34" fill="#d7263d" stroke="#fff" stroke-width="5"/><path d="M286 196 L314 224 M314 196 L286 224" stroke="#fff" stroke-width="8" stroke-linecap="round"/></g>
</svg>
'''

# letrero del paso fronterizo
SIGN = '''<div id="sign" class="clip" style="position:absolute; left:100px; top:400px; width:880px; z-index:7;" data-start="40.1" data-duration="2.15"><div id="signin" style="background:#f1f1ea; border:12px solid #16181c; border-radius:18px; padding:30px 20px; text-align:center; box-shadow:0 30px 70px rgba(0,0,0,.6); font-family:'Oswald', sans-serif; font-weight:700; color:#16181c; font-size:120px; line-height:1.0;">BORNHOLMER<br>STRASSE</div></div>
'''

# reloj de las 23:30
SVG_CLOCK = '''<svg id="clock" class="clip fx" style="left:290px; top:640px; width:500px; height:500px;" data-start="43.9" data-duration="1.8" viewBox="0 0 200 200">
<circle cx="100" cy="100" r="92" fill="#f1ede2" stroke="#16181c" stroke-width="8"/>''' + ''.join(
    f'<rect x="97" y="14" width="6" height="{16 if i%3==0 else 9}" fill="#16181c" transform="rotate({i*30} 100 100)"/>' for i in range(12)) + '''
<rect id="hh" x="96" y="50" width="8" height="54" rx="4" fill="#16181c"/>
<rect id="mh" x="98" y="22" width="4" height="82" rx="2" fill="#d7263d"/>
<circle cx="100" cy="100" r="8" fill="#16181c"/></svg>
'''

# barrera que se levanta + sello
SVG_BAR = '''<svg id="bar" class="clip fx" style="left:0; top:620px; width:1080px; height:680px;" data-start="45.72" data-duration="2.6" viewBox="0 0 540 340">
<rect x="0" y="300" width="540" height="40" fill="#2b2f36"/>
<rect x="40" y="170" width="60" height="140" fill="#cfcabd" stroke="#16181c" stroke-width="4"/>
<g id="boom"><rect x="70" y="170" width="440" height="26" rx="8" fill="#fff" stroke="#16181c" stroke-width="4"/>''' + ''.join(
    f'<rect x="{90+i*60}" y="172" width="30" height="22" fill="#d7263d"/>' for i in range(7)) + '''</g>
<circle cx="70" cy="183" r="16" fill="#16181c"/>
<g id="stmp" transform="translate(300,110) rotate(-10)"><rect x="-190" y="-46" width="380" height="92" rx="14" fill="rgba(239,230,208,.92)" stroke="#d7263d" stroke-width="10"/>
<text x="0" y="22" font-family="Oswald" font-weight="700" font-size="58" fill="#d7263d" text-anchor="middle">SIN ÓRDENES</text></g>
</svg>
'''

# gente cruzando (siluetas)
def person(x):
    return (f'<g class="pp" transform="translate({x},0)"><circle cx="0" cy="-60" r="11" fill="#0b0d10"/>'
            f'<path d="M-12 -46 L12 -46 L10 -12 L-10 -12 Z" fill="#0b0d10"/><path d="M-6 -12 L-12 0 M6 -12 L12 0" stroke="#0b0d10" stroke-width="7" stroke-linecap="round"/></g>')
SVG_CROWD = '<svg id="crowd" class="clip fx" style="left:0; top:960px; width:1080px; height:240px;" data-start="48.4" data-duration="2.6" viewBox="0 0 540 120"><g id="crowdg" transform="translate(0,110)">' + ''.join(person(-560 + i * 38) for i in range(30)) + '</g><rect x="0" y="110" width="540" height="10" fill="#ffc629"/></svg>\n'

P = []
P.append(f'''<!doctype html>
<html lang="es">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={W}, height={H}" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}">
<audio id="voz" class="clip" src="assets/voz.mp3" data-start="0" data-duration="{VOZ}" data-volume="1"></audio>
<audio id="sfx" class="clip" src="assets/sfx.wav" data-start="0" data-duration="{DUR}" data-volume="0.45"></audio>
<div id="cam">
<div id="gbg" class="clip gbg" data-start="0" data-duration="{DUR}"></div>
<div id="bm1" class="clip beam" style="left:120px" data-start="0" data-duration="3.3"></div>
<div id="bm2" class="clip beam" style="left:740px" data-start="0" data-duration="3.3"></div>
<div id="bm3" class="clip beam" style="left:120px" data-start="53.3" data-duration="{DUR-53.3:.2f}"></div>
<div id="bm4" class="clip beam" style="left:740px" data-start="53.3" data-duration="{DUR-53.3:.2f}"></div>
<div id="bm5" class="clip beam" style="left:430px" data-start="43.85" data-duration="4.5"></div>
''')
for i, (f, s, d, off, z0, z1, flt, pos) in enumerate(clips):
    P.append(f'<video id="bg{i}" class="clip bg" style="filter:{flt}; object-position:{pos}" src="assets/{f}" data-start="{s}" data-duration="{d}" data-media-start="{off}" muted playsinline></video>\n')
P.append('<div id="red1" class="clip redbg" data-start="28.1" data-duration="2.4"></div>\n')
P.append('<div id="rays1" class="clip rays" data-start="28.1" data-duration="2.4"></div>\n')
P.append('</div>\n')
P.append(f'<div id="shade" class="clip shade" data-start="0" data-duration="{DUR}"></div>\n')
P.append('<div id="fx">\n')
P.append(SVG_WALL_HOOK + SVG_WALL_FALL + SVG_WALL_END + SVG_MAP + SVG_TV + SVG_NOTE + SVG_MIC + SVG_READ + SVG_CAL2 + SVG_GUARD + SVG_CLOCK + SVG_BAR + SVG_CROWD)
DPOS = [(40, 900), (300, 940), (560, 900), (800, 940), (160, 1000), (680, 1000)]
for k, (x, y) in enumerate(DPOS):
    P.append(f'<div id="du{k}" class="clip dust" style="left:{x}px; top:{y}px" data-start="51.45" data-duration="1.9"></div>\n')
P.append('</div>\n')
P.append(SIGN)
for lid, s, d, top, inner in labels:
    P.append(f'<div id="{lid}" class="clip lbl" style="top:{top}px" data-start="{s}" data-duration="{d:.2f}"><div id="{lid}i">{inner}</div></div>\n')
for cid, s, d, inner, top in cards:
    P.append(f'<div id="c_{cid}" class="clip card" style="top:{top}px" data-start="{s}" data-duration="{d:.2f}"><div id="ci_{cid}">{inner}</div></div>\n')
for k, t in enumerate(flash_times):
    P.append(f'<div id="fl{k}" class="clip flash" data-start="{max(t-0.05,0):.2f}" data-duration="0.5"></div>\n')
for gi, (gs, ge, chunk) in enumerate(groups):
    nxt = groups[gi+1][0] if gi+1 < len(groups) else DUR
    gdur = min(ge + 0.15, nxt) - gs
    if gi == len(groups) - 1:
        gdur = DUR - gs
    ws = "".join(f'<span id="g{gi}w{j}" class="{"k" if w in KEY else ""}">{html.escape(w)}</span>' for j, (w, a, b) in enumerate(chunk))
    nch = sum(len(w) for w, _, _ in chunk)
    fs = 92 if nch <= 12 else (80 if nch <= 17 else 66)
    P.append(f'<div id="g{gi}" style="font-size:{fs}px" class="clip cap" data-start="{gs:.2f}" data-duration="{gdur:.2f}">{ws}</div>\n')

J = ["const tl = gsap.timeline({ paused: true });"]
def shake(t0, n, a, step=0.07, fx=False):
    for k in range(n):
        J.append(f'tl.to("#cam", {{x:{a*math.sin(k*2.3):.1f}, y:{a*math.cos(k*1.7):.1f}, duration:{step}}}, {t0+k*step:.2f});')
        if fx:
            J.append(f'tl.to("#fx", {{x:{0.6*a*math.sin(k*1.9):.1f}, y:{0.6*a*math.cos(k*2.2):.1f}, duration:{step}}}, {t0+k*step:.2f});')
    J.append(f'tl.to("#cam", {{x:0, y:0, duration:.12}}, {t0+n*step:.2f});')
    if fx:
        J.append(f'tl.to("#fx", {{x:0, y:0, duration:.12}}, {t0+n*step:.2f});')

for i, (f, s, d, off, z0, z1, flt, pos) in enumerate(clips):
    J.append(f'tl.fromTo("#bg{i}", {{scale:{z0}}}, {{scale:{z1}, duration:{d}, ease:"none"}}, {s});')
# reflectores
for b, a0, a1, t0, d in (("#bm1", -18, 10, 0, 3.3), ("#bm2", 16, -12, 0, 3.3), ("#bm3", -18, 10, 53.3, DUR-53.3), ("#bm4", 16, -12, 53.3, DUR-53.3), ("#bm5", -25, 25, 43.85, 4.5)):
    J.append(f'tl.fromTo("{b}", {{rotation:{a0}}}, {{rotation:{a1}, duration:{d:.2f}, ease:"sine.inOut"}}, {t0});')
# tarjetas
for cid, s, d, inner, top in cards:
    if cid == "hook":
        J.append('tl.fromTo("#ci_hook", {scale:1.05}, {scale:1, duration:.6, ease:"power2.out"}, 0);')
    elif cid == "boom":
        J.append(f'tl.fromTo("#ci_boom", {{opacity:0, scale:2.6}}, {{opacity:1, scale:1, duration:.18, ease:"power4.in"}}, {s+0.02:.2f});')
    elif cid == "end":
        J.append(f'tl.fromTo("#ci_end", {{opacity:0, scale:.9}}, {{opacity:1, scale:1, duration:.3, ease:"back.out(1.7)"}}, {s:.2f});')
    else:
        J.append(f'tl.fromTo("#ci_{cid}", {{opacity:0, scale:.85, y:30}}, {{opacity:1, scale:1, y:0, duration:.3, ease:"back.out(1.7)"}}, {s:.2f});')
    if cid != "end":
        J.append(f'tl.to("#ci_{cid}", {{opacity:0, duration:.18, ease:"power2.in"}}, {s + d - 0.2:.2f});')
for lid, s, d, top, inner in labels:
    J.append(f'tl.fromTo("#{lid}i", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.28, ease:"power2.out"}}, {s+0.05:.2f});')
    J.append(f'tl.to("#{lid}i", {{opacity:0, duration:.18}}, {s + d - 0.2:.2f});')
for gi, (gs, ge, chunk) in enumerate(groups):
    for j, (w, a, b) in enumerate(chunk):
        if gi == 0:
            continue  # visible desde el cuadro 0
        J.append(f'tl.fromTo("#g{gi}w{j}", {{opacity:0, y:40, scale:.6}}, {{opacity:1, y:0, scale:1, duration:.2, ease:"back.out(2.5)"}}, {a:.2f});')
for k, t in enumerate(flash_times):
    peak = .9 if t in BIG_FLASH else .4
    J.append(f'tl.fromTo("#fl{k}", {{opacity:0}}, {{opacity:{peak}, duration:.06}}, {max(t-0.04,0):.2f});')
    J.append(f'tl.to("#fl{k}", {{opacity:0, duration:.3, ease:"power2.out"}}, {t+0.03:.2f});')

# --- gancho: muro con nota, grieta y sacudida
J.append('tl.to("#anote", {y:-10, rotation:3, svgOrigin:"275 205", duration:.4, yoyo:true, repeat:5, ease:"sine.inOut"}, 0);')
J.append('tl.to("#acr", {attr:{"stroke-dashoffset":0}, duration:.6, ease:"power2.in"}, 1.4);')
J.append('tl.to("#acr2", {attr:{"stroke-dashoffset":0}, duration:.4}, 1.9);')
for k in (2, 3):
    J.append(f'tl.to("#as{k}", {{rotation:{-6 if k==2 else 6}, svgOrigin:"{10+k*87+(84 if k==2 else 0)} 270", duration:.25, ease:"power2.in"}}, 2.3);')
shake(2.3, 6, 16, fx=True)
J.append('tl.to("#wallA", {opacity:0, duration:.2}, 3.1);')
# --- palabra tecleada
J.append('const w1={n:0}; const WRD="INMEDIATAMENTE"; tl.to(w1, {n:14, duration:1.0, ease:"none", onUpdate:()=>{document.getElementById("typew").textContent=WRD.slice(0, Math.round(w1.n))}}, 5.13);')
# --- calendario 7 -> 9
J.append('const d1={v:7}; tl.to(d1, {v:9, duration:.8, ease:"steps(2)", onUpdate:()=>{document.getElementById("calday").textContent=Math.round(d1.v)}}, 7.1);')
J.append('tl.fromTo("#calday", {rotationX:0}, {rotationX:360, duration:.8, ease:"none"}, 7.1);')
# --- mapa
J.append('tl.fromTo("#bmap", {opacity:0, scale:.8, transformOrigin:"50% 50%"}, {opacity:1, scale:1, duration:.3, ease:"back.out(1.6)"}, 8.97);')
J.append('tl.to("#wline", {attr:{"stroke-dashoffset":0}, duration:.8, ease:"power2.inOut"}, 9.2);')
J.append('tl.fromTo("#mpin", {y:-200}, {y:0, duration:.5, ease:"bounce.out"}, 9.6);')
J.append('tl.to("#bmap", {opacity:0, duration:.18}, 10.7);')
# --- tv
J.append('tl.fromTo("#tv", {opacity:0, scale:.6, transformOrigin:"50% 50%"}, {opacity:1, scale:1, duration:.35, ease:"back.out(1.6)"}, 13.88);')
J.append('tl.to("#live", {opacity:.2, duration:.3, yoyo:true, repeat:7, ease:"steps(1)"}, 14.3);')
J.append('tl.fromTo("#tvpic", {x:-3}, {x:3, duration:.08, yoyo:true, repeat:30, ease:"none"}, 13.9);')
J.append('tl.to("#tv", {opacity:0, duration:.18}, 16.6);')
# --- nota entregada
J.append('tl.fromTo("#handnote", {x:700}, {x:0, duration:.6, ease:"power3.out"}, 16.9);')
J.append('tl.to("#nhand", {x:260, opacity:0, duration:.5, ease:"power2.in"}, 17.9);')
J.append('tl.to("#nsheet", {rotation:-4, svgOrigin:"195 190", duration:.8, yoyo:true, repeat:2, ease:"sine.inOut"}, 17.6);')
J.append('tl.fromTo("#westarr", {opacity:0, x:-40}, {opacity:1, x:0, duration:.3, ease:"back.out(2)"}, 19.6);')
J.append('tl.to("#handnote", {opacity:0, duration:.18}, 20.7);')
# --- micrófono
J.append('tl.fromTo("#micg", {x:-300}, {x:0, duration:.35, ease:"power3.out"}, 21.3);')
J.append('tl.fromTo("#waves", {opacity:0}, {opacity:1, duration:.15, yoyo:true, repeat:7}, 21.8);')
J.append('tl.to("#mic", {opacity:0, duration:.18}, 23.85);')
# --- lupa y duda
J.append('tl.fromTo("#readp", {opacity:0, y:60}, {opacity:1, y:0, duration:.3}, 24.12);')
J.append('tl.fromTo("#loupe", {x:110, y:90}, {x:270, y:150, duration:.6, ease:"sine.inOut"}, 24.3);')
J.append('tl.to("#loupe", {x:120, y:210, duration:.6, ease:"sine.inOut"}, 24.9);')
J.append('tl.to("#loupe", {x:260, y:270, duration:.6, ease:"sine.inOut"}, 25.5);')
J.append('tl.to("#loupe", {x:190, y:180, duration:.5, ease:"sine.inOut"}, 26.1);')
for k in range(3):
    J.append(f'tl.fromTo("#dots circle:nth-child({k+1})", {{opacity:0, y:10}}, {{opacity:1, y:0, duration:.2}}, {26.15+k*0.25:.2f});')
J.append('tl.fromTo("#duda", {opacity:0}, {opacity:1, duration:.2}, 26.12);')
J.append('tl.to("#readp", {opacity:0, duration:.18}, 27.85);')
# --- ¡inmediatamente!
J.append('tl.fromTo("#red1", {opacity:0}, {opacity:1, duration:.06}, 28.1);')
J.append('tl.fromTo("#rays1", {opacity:0, rotation:0}, {opacity:1, rotation:30, duration:2.3, ease:"none"}, 28.1);')
shake(28.15, 8, 22, fx=True)
# --- calendarios 9/10
J.append('tl.fromTo("#cal2", {opacity:0, y:60}, {opacity:1, y:0, duration:.3, ease:"back.out(1.6)"}, 32.22);')
J.append('tl.to("#x9", {attr:{"stroke-dashoffset":0}, duration:.4}, 32.9);')
J.append('tl.to("#o10", {attr:{"stroke-dashoffset":0}, duration:.6}, 33.5);')
J.append('tl.to("#cal2", {opacity:0, duration:.18}, 34.65);')
# --- caseta
J.append('tl.fromTo("#guard", {opacity:0, scale:.7, transformOrigin:"50% 100%"}, {opacity:1, scale:1, duration:.3, ease:"back.out(1.6)"}, 34.97);')
J.append('tl.fromTo("#nox", {scale:0, svgOrigin:"300 210"}, {scale:1, svgOrigin:"300 210", duration:.25, ease:"back.out(3)"}, 35.9);')
J.append('tl.to("#guard", {opacity:0, duration:.18}, 37.15);')
# --- letrero y grito
J.append('tl.fromTo("#signin", {rotation:-14, y:-300}, {rotation:-3, y:0, duration:.5, ease:"bounce.out"}, 40.12);')
J.append('tl.to("#signin", {rotation:2, duration:.5, yoyo:true, repeat:2, ease:"sine.inOut"}, 40.7);')
shake(42.32, 10, 14)
# --- reloj
J.append('tl.fromTo("#clock", {opacity:0, scale:.5, transformOrigin:"50% 50%"}, {opacity:1, scale:1, duration:.3, ease:"back.out(1.6)"}, 43.92);')
J.append('tl.fromTo("#mh", {rotation:0, svgOrigin:"100 100"}, {rotation:900, svgOrigin:"100 100", duration:1.2, ease:"power2.out"}, 44.0);')
J.append('tl.fromTo("#hh", {rotation:270, svgOrigin:"100 100"}, {rotation:345, svgOrigin:"100 100", duration:1.2, ease:"power2.out"}, 44.0);')
J.append('tl.to("#clock", {opacity:0, duration:.15}, 45.55);')
# --- barrera
J.append('tl.fromTo("#bar", {opacity:0}, {opacity:1, duration:.2}, 45.72);')
J.append('tl.fromTo("#boom", {rotation:0, svgOrigin:"70 183"}, {rotation:-72, svgOrigin:"70 183", duration:.9, ease:"back.out(1.2)"}, 46.2);')
J.append('tl.fromTo("#stmp", {opacity:0, scale:3}, {opacity:1, scale:1, duration:.16, ease:"power4.in"}, 46.75);')
shake(46.75, 12, 26, fx=True)
J.append('tl.to("#bar", {opacity:0, duration:.18}, 48.1);')
# --- gente cruzando
J.append('tl.fromTo("#crowdg", {x:0}, {x:620, duration:2.6, ease:"none"}, 48.4);')
J.append('tl.fromTo(".pp", {y:0}, {y:-6, duration:.18, yoyo:true, repeat:13, stagger:.04, ease:"sine.inOut"}, 48.4);')
# --- 28 años
J.append('const y1={v:0}; tl.to(y1, {v:28, duration:1.0, ease:"power2.out", onUpdate:()=>{document.getElementById("yrs").textContent=Math.round(y1.v)}}, 49.9);')
# --- el muro cae
for k in range(6):
    t = 51.55 + k * 0.12
    side = -1 if k < 3 else 1
    J.append(f'tl.to("#bs{k}", {{rotation:{side*85}, svgOrigin:"{10+k*87+(0 if side<0 else 84)} 270", y:20, duration:.45, ease:"power3.in"}}, {t:.2f});')
J.append('tl.to("#bnote", {y:-60, rotation:25, svgOrigin:"275 205", duration:.8, ease:"power2.out"}, 51.6);')
for k in range(len(DPOS)):
    J.append(f'tl.fromTo("#du{k}", {{scale:.3, opacity:0}}, {{scale:2.4, opacity:.85, y:-80, duration:.6, ease:"power1.out"}}, {51.9+k*0.07:.2f}); tl.to("#du{k}", {{opacity:0, duration:.6}}, {52.6+k*0.05:.2f});')
shake(51.9, 10, 18, fx=True)
# --- final en bucle (igual al primer cuadro)
J.append(f'tl.to("#cnote", {{y:-10, rotation:3, svgOrigin:"275 205", duration:.4, yoyo:true, repeat:3, ease:"sine.inOut"}}, 53.3);')
J.append('window.__timelines = window.__timelines || {}; window.__timelines["main"] = tl;')
P.append("</div>\n<script>\n" + "\n".join(J) + "\n</script>\n</body>\n</html>\n")
open(OUT, "w").write("".join(P))
print(len(groups), "grupos, DUR", DUR)
