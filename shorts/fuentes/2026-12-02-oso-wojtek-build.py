import html, math

W, H = 1080, 1920
VOZ = 53.08
DUR = round(VOZ + 0.6, 2)
OUT = "/home/claude/short/index.html"

segs = [
    (0.04, 2.75, "Este oso fue soldado del ejército polaco."),
    (3.06, 3.72, "De verdad."),
    (4.16, 6.14, "Tenía rango, número de serie…"),
    (6.53, 7.73, "y tomaba cerveza."),
    (8.59, 9.03, "Irán,"),
    (9.32, 10.99, "1942."),
    (11.56, 16.27, "Soldados polacos le compran a un niño un osito huérfano por unas latas de carne."),
    (16.75, 17.79, "Lo llaman Wojtek."),
    (18.19, 20.44, "Lo crían con leche en una botella de vodka."),
    (20.88, 21.33, "Crece,"),
    (21.58, 24.37, "lucha en broma con ellos y se come sus cigarrillos."),
    (24.87, 25.97, "Pero había un problema:"),
    (26.39, 27.49, "para cruzar a Italia,"),
    (27.72, 30.08, "los barcos británicos prohibían mascotas."),
    (30.58, 31.25, "¿La solución?"),
    (31.63, 32.37, "Lo alistan."),
    (32.76, 34.32, "Soldado raso Wojtek."),
    (34.81, 37.61, "En Montecassino, en 1944,"),
    (37.84, 40.70, "sus compañeros cuentan que cargaba cajas de munición."),
    (41.18, 42.77, "Su unidad cambió su escudo:"),
    (43.19, 44.86, "un oso cargando un proyectil."),
    (45.41, 46.82, "Terminó la guerra como cabo,"),
    (47.08, 51.03, "y vivió en el zoológico de Edimburgo hasta 1963."),
    (51.49, 53.08, "Porque hasta el último día…"),
]
KEY = {"oso", "soldado", "polaco.", "verdad.", "rango,", "serie…", "cerveza.", "Irán,", "1942.", "osito", "huérfano",
       "latas", "carne.", "Wojtek.", "leche", "vodka.", "Crece,", "cigarrillos.", "problema:", "Italia,", "prohibían",
       "mascotas.", "¿La", "solución?", "alistan.", "Soldado", "raso", "Montecassino,", "1944,", "cajas", "munición.",
       "escudo:", "proyectil.", "cabo,", "Edimburgo", "1963.", "último", "día…"}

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
    ("c1_oso_pie.mp4", 0.0, 4.1, 4.0, 1.25, 1.08, "saturate(.8) brightness(.62)", "50% 40%"),
    ("c9_grizzly.mp4", 4.1, 2.4, 2.0, 1.05, 1.18, "saturate(.7) brightness(.55)", "50% 50%"),
    ("c5_cerveza.mp4", 6.5, 2.0, 3.0, 1.45, 1.6, "saturate(.9) brightness(.6)", "50% 15%"),
    ("c3_canon.mp4", 8.5, 3.0, 0.0, 1.0, 1.15, "saturate(.8) sepia(.35) brightness(.6)", "50% 50%"),
    ("c2_oso_bosque.mp4", 11.5, 5.1, 0.0, 1.18, 1.0, "saturate(.85) brightness(.66)", "50% 50%"),
    ("c4_oseznos.mp4", 16.6, 4.2, 1.0, 1.3, 1.12, "saturate(.6) sepia(.3) brightness(.55)", "50% 30%"),
    ("c8_osos_zoo.mp4", 20.8, 4.0, 1.0, 1.05, 1.2, "saturate(.7) sepia(.25) brightness(.55)", "50% 50%"),
    ("c6_casquillos.mp4", 34.8, 3.1, 2.0, 1.2, 1.05, "saturate(.4) sepia(.6) brightness(.55)", "50% 50%"),
    ("c7_edimburgo.mp4", 45.3, 6.1, 0.0, 1.0, 1.14, "saturate(.8) brightness(.6)", "50% 50%"),
]
flash_times = [2.9, 4.1, 6.5, 8.5, 11.5, 14.0, 16.6, 18.1, 20.8, 24.8, 26.4, 30.6, 31.6, 34.8, 37.8, 41.0, 45.3, 47.0, 51.4]
BIG_FLASH = {24.8, 37.8}

cards = [
    ("hook", 0.0, 2.9, '<div class="hook"><span>ESTE OSO</span><span>FUE</span><span class="y">SOLDADO</span></div>', 150),
    ("real", 2.9, 1.2, '<div class="stamp r">HISTORIA<br>REAL</div>', 470),
    ("beer", 6.5, 2.0, '<div class="pill">+ CERVEZA</div>', 300),
    ("iran", 8.5, 3.0, '<div class="place"><small>ASÍ EMPIEZA</small><b>IRÁN</b><em id="yr1">1939</em></div>', 260),
    ("name", 16.6, 1.5, '<div class="tag"><small>LO LLAMAN</small><b>WOJTEK</b><em>«GUERRERO ALEGRE»</em></div>', 330),
    ("prob", 24.8, 1.6, '<div class="alarm"><span>PERO HABÍA</span><span class="y">UN PROBLEMA</span></div>', 520),
    ("sol", 30.6, 1.0, '<div class="hook"><span>¿LA</span><span class="y">SOLUCIÓN?</span></div>', 420),
    ("mc", 34.8, 3.0, '<div class="place"><small>BATALLA DE</small><b>MONTECASSINO</b><em>ITALIA · 1944</em></div>', 300),
    ("rank", 45.3, 1.7, '<div class="tag"><small>TERMINÓ LA GUERRA</small><b class="sm">SOLDADO RASO</b><em class="arr">↓</em><b>CABO</b></div>', 250),
    ("zoo", 47.0, 4.4, '<div class="place"><small>ZOOLÓGICO DE</small><b>EDIMBURGO</b><em>ESCOCIA · HASTA <span id="yr2">1947</span></em></div>', 300),
]

CSS = f'''
:root {{ --oliva:#1c2414; --oliva2:#2e3a1f; --caqui:#c9b37e; --papel:#eee3c6; --oso:#6b4426; --oso2:#8c5b34; --hocico:#c9a079; --amar:#ffc629; --rojo:#d7263d; --tinta:#1a1a12; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:var(--oliva); }}
#root {{ position:relative; width:{W}px; height:{H}px; font-family:"Montserrat", sans-serif; background:var(--oliva); }}
#cam {{ position:absolute; inset:-40px; z-index:1; }}
.bg {{ position:absolute; inset:40px; width:{W}px; height:{H}px; object-fit:cover; z-index:1; }}
.gbg {{ position:absolute; inset:0; z-index:1; background:radial-gradient(circle at 50% 40%, #3d4a28 0%, #1c2414 60%, #0e130a 100%); }}
.rays {{ position:absolute; left:-460px; top:-500px; width:2000px; height:2000px; z-index:2; background:repeating-conic-gradient(from 0deg, rgba(255,198,41,.10) 0deg 9deg, rgba(255,198,41,0) 9deg 18deg); border-radius:50%; }}
.olive {{ position:absolute; inset:0; z-index:2; background:rgba(28,36,20,.5); opacity:0; }}
.shade {{ position:absolute; inset:0; z-index:3; background:linear-gradient(180deg, rgba(14,19,10,.70) 0%, rgba(14,19,10,.25) 30%, rgba(14,19,10,.10) 50%, rgba(14,19,10,.70) 70%, rgba(14,19,10,.92) 100%); }}
#fx {{ position:absolute; inset:0; z-index:5; }}
.fx {{ position:absolute; z-index:5; overflow:visible; }}
.card {{ position:absolute; left:0; right:0; z-index:7; text-align:center; }}
.hook span {{ display:block; font-family:"Oswald", sans-serif; font-weight:700; font-size:170px; line-height:.98; color:#fff; text-transform:uppercase; -webkit-text-stroke:4px #0e130a; paint-order:stroke fill; text-shadow:0 8px 34px rgba(0,0,0,.85); }}
.hook .y {{ color:var(--amar); font-size:200px; margin-top:14px; line-height:1.0; }}
.stamp {{ display:inline-block; padding:18px 48px; border:14px solid var(--rojo); border-radius:22px; color:var(--rojo); font-family:"Oswald", sans-serif; font-weight:700; font-size:130px; line-height:1; letter-spacing:.04em; background:rgba(238,227,198,.88); transform:rotate(-9deg); }}
.stamp.g {{ border-color:#2f8f3a; color:#2f8f3a; }}
.pill {{ display:inline-block; padding:26px 64px; border-radius:999px; background:var(--amar); color:var(--tinta); font-family:"Oswald", sans-serif; font-weight:700; font-size:110px; box-shadow:0 20px 50px rgba(0,0,0,.6); }}
.place small, .tag small {{ display:block; font-family:"Space Mono", monospace; font-weight:700; font-size:44px; letter-spacing:.22em; color:var(--caqui); text-shadow:0 4px 18px rgba(0,0,0,.9); }}
.place b {{ display:block; font-family:"Oswald", sans-serif; font-weight:700; font-size:170px; line-height:1.02; color:#fff; text-shadow:0 8px 40px rgba(0,0,0,.9); }}
.place em {{ display:block; font-style:normal; font-family:"Oswald", sans-serif; font-weight:700; font-size:110px; color:var(--amar); text-shadow:0 8px 40px rgba(0,0,0,.9); font-variant-numeric:tabular-nums; }}
.tag {{ display:inline-block; padding:40px 70px 36px; background:var(--papel); border:6px solid var(--tinta); border-radius:16px; box-shadow:0 26px 60px rgba(0,0,0,.6); transform:rotate(-2deg); }}
.tag small {{ color:#6b4a1c; text-shadow:none; font-size:38px; }}
.tag b {{ display:block; font-family:"Oswald", sans-serif; font-weight:700; font-size:170px; line-height:1.05; color:var(--tinta); }}
.tag b.sm {{ font-size:90px; color:#7a6a4a; text-decoration:line-through; text-decoration-thickness:8px; text-decoration-color:var(--rojo); }}
.tag em {{ display:block; font-style:normal; font-family:"Space Mono", monospace; font-weight:700; font-size:40px; color:var(--rojo); }}
.tag em.arr {{ font-size:70px; line-height:1; }}
.alarm {{ background:var(--rojo); padding:50px 0; box-shadow:0 30px 70px rgba(0,0,0,.6); transform:rotate(-3deg) scale(1.08); }}
.alarm span {{ display:block; font-family:"Oswald", sans-serif; font-weight:700; font-size:140px; line-height:1.05; color:#fff; }}
.alarm .y {{ color:var(--amar); }}
.lbl {{ position:absolute; left:0; right:0; z-index:7; text-align:center; font-family:"Oswald", sans-serif; font-weight:700; font-size:80px; line-height:1.05; color:#fff; text-transform:uppercase; -webkit-text-stroke:3px #0e130a; paint-order:stroke fill; text-shadow:0 6px 26px rgba(0,0,0,.9); }}
.lbl .y {{ color:var(--amar); }}
.lbl small {{ display:block; font-family:"Space Mono", monospace; font-size:38px; letter-spacing:.14em; color:var(--caqui); -webkit-text-stroke:0; }}
.cap {{ position:absolute; left:40px; right:40px; top:1210px; z-index:9; display:flex; flex-wrap:wrap; justify-content:center; gap:6px 0; overflow:visible; }}
.cap span {{ display:inline-block; padding:0 14px; font-weight:900; line-height:1.1; color:#fff; text-transform:uppercase; -webkit-text-stroke:3px #0e130a; paint-order:stroke fill; text-shadow:0 6px 22px rgba(0,0,0,.85); }}
.cap span.k {{ color:var(--amar); }}
.flash {{ position:absolute; inset:0; z-index:10; background:#fff; opacity:0; }}
.boomc {{ position:absolute; z-index:4; width:300px; height:300px; border-radius:50%; background:radial-gradient(closest-side, rgba(255,230,140,.95), rgba(255,120,20,.75) 45%, rgba(120,40,10,0)); opacity:0; }}
.smk {{ position:absolute; z-index:4; width:260px; height:260px; border-radius:50%; background:radial-gradient(closest-side, rgba(60,58,50,.85), rgba(60,58,50,0)); opacity:0; }}
#form {{ position:absolute; left:110px; top:330px; width:860px; z-index:7; background:var(--papel); border-radius:10px; box-shadow:0 30px 70px rgba(0,0,0,.6); color:var(--tinta); padding:40px 50px 50px; transform:rotate(-2deg); font-family:"Space Mono", monospace; }}
#form h3 {{ font-family:"Oswald", sans-serif; font-size:58px; line-height:1.05; letter-spacing:.04em; border-bottom:5px solid var(--tinta); padding-bottom:14px; margin-bottom:24px; }}
#form h3 small {{ display:block; font-family:"Space Mono", monospace; font-size:28px; letter-spacing:.06em; color:#5a4a2a; }}
#form .f {{ display:flex; justify-content:space-between; align-items:baseline; border-bottom:3px dashed #8a7a5a; padding:14px 0; font-size:30px; font-weight:700; color:#5a4a2a; }}
#form .f b {{ font-family:"Oswald", sans-serif; font-size:64px; color:var(--tinta); opacity:0; }}
#fstamp {{ position:absolute; right:-40px; bottom:-95px; opacity:0; }}
#tagdog {{ position:absolute; left:190px; top:300px; width:700px; z-index:7; }}
#tagin {{ background:linear-gradient(150deg,#d8dbd8,#9aa09c 60%,#c9cdca); border-radius:120px; border:6px solid #5b605c; padding:60px 70px 56px 150px; box-shadow:0 28px 60px rgba(0,0,0,.6); font-family:"Space Mono", monospace; font-weight:700; color:#23272a; position:relative; }}
#tagin:before {{ content:""; position:absolute; left:52px; top:50%; width:56px; height:56px; margin-top:-28px; border-radius:50%; background:#1c2414; border:6px solid #5b605c; }}
#tagin div {{ font-size:46px; line-height:1.45; letter-spacing:.04em; }}
#tagin div b {{ font-family:"Oswald", sans-serif; font-size:76px; }}
#tagin i {{ display:inline-block; width:200px; height:36px; background:#23272a; vertical-align:middle; }}
'''

# ---------- SVGs nuevos para Wojtek ----------
def bear_salute(idp):
    # oso caricatura con gorra militar que saluda
    return f'''<g id="{idp}body">
<ellipse cx="100" cy="190" rx="62" ry="70" fill="#6b4426"/>
<ellipse cx="100" cy="200" rx="38" ry="46" fill="#c9a079"/>
<rect x="56" y="150" width="88" height="22" rx="6" fill="#4e5b30"/>
<circle cx="100" cy="161" r="7" fill="#ffc629"/>
<ellipse cx="68" cy="252" rx="24" ry="14" fill="#4f301a"/><ellipse cx="132" cy="252" rx="24" ry="14" fill="#4f301a"/>
<g id="{idp}armL"><path d="M50 160 Q30 200 42 232" stroke="#6b4426" stroke-width="26" stroke-linecap="round" fill="none"/></g>
<circle cx="62" cy="54" r="20" fill="#6b4426"/><circle cx="138" cy="54" r="20" fill="#6b4426"/>
<circle cx="62" cy="54" r="10" fill="#c9a079"/><circle cx="138" cy="54" r="10" fill="#c9a079"/>
<circle cx="100" cy="96" r="54" fill="#8c5b34"/>
<ellipse cx="100" cy="116" rx="26" ry="20" fill="#c9a079"/>
<ellipse cx="100" cy="106" rx="11" ry="8" fill="#1a120a"/>
<path d="M90 126 Q100 134 110 126" stroke="#1a120a" stroke-width="4" fill="none" stroke-linecap="round"/>
<g id="{idp}eyes"><circle cx="80" cy="88" r="6" fill="#1a120a"/><circle cx="120" cy="88" r="6" fill="#1a120a"/></g>
<path d="M44 66 Q100 20 156 66 L156 74 L44 74 Z" fill="#4e5b30"/>
<path d="M40 72 L160 72 Q168 74 172 84 L120 84 Q100 78 80 84 L28 84 Q32 74 40 72 Z" fill="#2c3519"/>
<path d="M100 40 L106 52 L119 52 L109 60 L113 72 L100 64 L87 72 L91 60 L81 52 L94 52 Z" fill="#ffc629" transform="translate(0,-2) scale(1)"/>
<g id="{idp}armR"><path d="M150 160 Q178 196 166 230" stroke="#6b4426" stroke-width="26" stroke-linecap="round" fill="none"/></g>
</g>'''

SVG_SALUTE_HOOK = f'<svg id="sal1" class="clip fx" style="left:340px; top:690px; width:400px; height:520px;" data-start="0" data-duration="2.9" viewBox="0 0 200 260">{bear_salute("a")}</svg>\n'
SVG_SALUTE_END = f'<svg id="sal2" class="clip fx" style="left:340px; top:690px; width:400px; height:520px;" data-start="51.4" data-duration="{DUR-51.4:.2f}" viewBox="0 0 200 260">{bear_salute("b")}</svg>\n'

# pin + montañas de Irán
SVG_IRAN = '''<svg id="iranmap" class="clip fx" style="left:140px; top:700px; width:800px; height:420px;" data-start="8.5" data-duration="3.0" viewBox="0 0 400 210">
<path id="mnt" d="M0 200 L60 120 L95 160 L150 70 L205 150 L250 100 L300 160 L345 110 L400 200 Z" fill="#c9b37e" opacity=".9"/>
<path d="M150 70 L135 92 L150 86 L163 94 Z M250 100 L240 115 L252 110 L262 118 Z" fill="#eee3c6"/>
<g id="pin"><path d="M200 20 C182 20 172 34 172 48 C172 70 200 96 200 96 C200 96 228 70 228 48 C228 34 218 20 200 20 Z" fill="#d7263d" stroke="#0e130a" stroke-width="4"/><circle cx="200" cy="47" r="10" fill="#eee3c6"/></g>
<ellipse id="pinsh" cx="200" cy="100" rx="22" ry="6" fill="#0e130a" opacity=".5"/>
</svg>
'''

# intercambio osito <-> latas de carne
can = lambda x: f'<g transform="translate({x},0)"><rect x="0" y="40" width="54" height="70" rx="6" fill="#b9bdb8" stroke="#3a3f3b" stroke-width="4"/><rect x="0" y="58" width="54" height="34" fill="#d7263d"/><text x="27" y="81" font-family="Oswald" font-weight="700" font-size="16" fill="#fff" text-anchor="middle">CARNE</text><ellipse cx="27" cy="40" rx="27" ry="7" fill="#d4d7d2" stroke="#3a3f3b" stroke-width="4"/></g>'
SVG_TRADE = f'''<svg id="trade" class="clip fx" style="left:60px; top:330px; width:960px; height:560px;" data-start="14.0" data-duration="2.6" viewBox="0 0 480 280">
<rect x="6" y="6" width="468" height="268" rx="20" fill="#eee3c6" stroke="#1a1a12" stroke-width="6"/>
<text x="240" y="46" font-family="Space Mono" font-weight="700" font-size="20" fill="#6b4a1c" text-anchor="middle" letter-spacing="3">EL TRATO</text>
<g id="cub" transform="translate(30,60)">
<circle cx="40" cy="30" r="16" fill="#6b4426"/><circle cx="120" cy="30" r="16" fill="#6b4426"/>
<circle cx="80" cy="80" r="56" fill="#8c5b34"/><ellipse cx="80" cy="102" rx="26" ry="20" fill="#c9a079"/>
<ellipse cx="80" cy="92" rx="10" ry="7" fill="#1a120a"/><circle cx="60" cy="72" r="7" fill="#1a120a"/><circle cx="100" cy="72" r="7" fill="#1a120a"/>
<circle cx="62" cy="70" r="2.5" fill="#fff"/><circle cx="102" cy="70" r="2.5" fill="#fff"/>
<text x="80" y="176" font-family="Oswald" font-weight="700" font-size="24" fill="#1a1a12" text-anchor="middle">1 OSITO</text></g>
<g id="arrows"><path d="M208 120 L268 120 M256 108 L270 120 L256 132" stroke="#d7263d" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M270 160 L210 160 M222 148 L208 160 L222 172" stroke="#1a1a12" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>
<g id="cans" transform="translate(290,60)">{can(0)}{can(62)}<g transform="translate(31,46)">{can(0)}</g>
<text x="85" y="176" font-family="Oswald" font-weight="700" font-size="24" fill="#1a1a12" text-anchor="middle">LATAS DE CARNE</text></g>
</svg>
'''

# botella de vodka con leche que se llena
SVG_BOTTLE = '''<svg id="bottle" class="clip fx" style="left:330px; top:280px; width:420px; height:820px;" data-start="18.1" data-duration="2.7" viewBox="0 0 120 234">
<defs><clipPath id="bclip"><path d="M48 30 L72 30 L72 70 Q100 84 100 112 L100 222 Q100 230 92 230 L28 230 Q20 230 20 222 L20 112 Q20 84 48 70 Z"/></clipPath></defs>
<g clip-path="url(#bclip)"><rect x="0" y="0" width="120" height="240" fill="#b9d3d8" opacity=".25"/><rect id="milk" x="0" y="230" width="120" height="240" fill="#fbf8ef"/></g>
<path d="M48 30 L72 30 L72 70 Q100 84 100 112 L100 222 Q100 230 92 230 L28 230 Q20 230 20 222 L20 112 Q20 84 48 70 Z" fill="none" stroke="#e8f2f3" stroke-width="5"/>
<path d="M30 118 L30 210" stroke="#ffffff" stroke-width="5" opacity=".55" stroke-linecap="round"/>
<rect x="28" y="140" width="64" height="44" rx="4" fill="#d7263d"/><text x="60" y="169" font-family="Oswald" font-weight="700" font-size="20" fill="#fff" text-anchor="middle">VODKA</text>
<path d="M50 30 L50 18 Q50 4 60 4 Q70 4 70 18 L70 30 Z" fill="#c98a4a" stroke="#7a4a1c" stroke-width="3"/>
</svg>
'''

# cigarrillo que se come a mordiscos
SVG_CIG = '''<svg id="cig" class="clip fx" style="left:140px; top:560px; width:800px; height:240px;" data-start="21.5" data-duration="3.1" viewBox="0 0 400 120">
<g id="cigbody"><rect x="40" y="44" width="250" height="34" fill="#f4f1ea" stroke="#1a1a12" stroke-width="4"/><rect x="40" y="44" width="70" height="34" fill="#d9883a" stroke="#1a1a12" stroke-width="4"/>
<circle cx="70" cy="56" r="3" fill="#a85f20"/><circle cx="90" cy="66" r="3" fill="#a85f20"/></g>
<g id="bites"><circle id="bt1" cx="290" cy="61" r="0" fill="#0e130a"/></g>
<text id="nam" x="330" y="40" font-family="Oswald" font-weight="700" font-size="44" fill="#ffc629" stroke="#0e130a" stroke-width="3" paint-order="stroke" text-anchor="middle" opacity="0">¡ÑAM!</text>
</svg>
'''

# barco de vapor + señal de prohibido mascotas
SVG_SHIP = '''<svg id="ship" class="clip fx" style="left:0px; top:330px; width:1080px; height:820px;" data-start="26.4" data-duration="4.2" viewBox="0 0 540 410">
<rect x="0" y="0" width="540" height="410" fill="#1d2b33"/>
<circle cx="440" cy="70" r="34" fill="#eee3c6" opacity=".85"/>
<g id="smoke"><circle id="sk0" cx="238" cy="120" r="14" fill="#6d7478" opacity=".8"/><circle id="sk1" cx="238" cy="120" r="14" fill="#6d7478" opacity=".8"/><circle id="sk2" cx="238" cy="120" r="14" fill="#6d7478" opacity=".8"/></g>
<g id="boat"><path d="M110 250 L430 250 L400 300 L140 300 Z" fill="#2a2420" stroke="#0e130a" stroke-width="4"/>
<rect x="160" y="210" width="200" height="40" fill="#eee3c6" stroke="#0e130a" stroke-width="4"/>
<rect x="180" y="222" width="16" height="14" fill="#1d2b33"/><rect x="210" y="222" width="16" height="14" fill="#1d2b33"/><rect x="240" y="222" width="16" height="14" fill="#1d2b33"/><rect x="270" y="222" width="16" height="14" fill="#1d2b33"/><rect x="300" y="222" width="16" height="14" fill="#1d2b33"/>
<rect x="222" y="140" width="34" height="70" fill="#c8202f" stroke="#0e130a" stroke-width="4"/><rect x="222" y="140" width="34" height="12" fill="#1a1a12"/>
<rect x="290" y="168" width="24" height="42" fill="#c8202f" stroke="#0e130a" stroke-width="4"/></g>
<g id="waves1"><path d="M-60 300 q30 -16 60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 L660 410 L-60 410 Z" fill="#2c5d73"/></g>
<g id="waves2"><path d="M-60 330 q30 -14 60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 L660 410 L-60 410 Z" fill="#1f4a5c"/></g>
<g id="itlab"><rect x="370" y="140" width="150" height="54" rx="10" fill="#ffc629" stroke="#0e130a" stroke-width="4"/><text x="445" y="179" font-family="Oswald" font-weight="700" font-size="32" fill="#1a1a12" text-anchor="middle">→ ITALIA</text></g>
<g id="nopets" transform="translate(270,170)"><circle cx="0" cy="0" r="96" fill="#eee3c6" stroke="#d7263d" stroke-width="20"/>
<g fill="#6b4426"><ellipse cx="0" cy="18" rx="30" ry="24"/><circle cx="-34" cy="-14" r="12"/><circle cx="-12" cy="-30" r="12"/><circle cx="12" cy="-30" r="12"/><circle cx="34" cy="-14" r="12"/></g>
<path d="M-66 -66 L66 66" stroke="#d7263d" stroke-width="20" stroke-linecap="round"/></g>
</svg>
'''

# oso cargando caja de munición bajo fuego
SVG_CARRY = '''<svg id="carry" class="clip fx" style="left:0px; top:330px; width:1080px; height:840px;" data-start="37.8" data-duration="3.2" viewBox="0 0 540 420">
<path d="M0 420 L0 330 Q120 300 270 320 T540 310 L540 420 Z" fill="#2a2418"/>
<g id="walker"><g id="wbody">
<ellipse cx="0" cy="40" rx="46" ry="62" fill="#4f301a"/>
<circle cx="-30" cy="-58" r="12" fill="#4f301a"/><circle cx="30" cy="-58" r="12" fill="#4f301a"/>
<circle cx="0" cy="-30" r="38" fill="#6b4426"/><ellipse cx="0" cy="-16" rx="18" ry="13" fill="#c9a079"/><ellipse cx="0" cy="-22" rx="8" ry="6" fill="#1a120a"/>
<circle cx="-14" cy="-38" r="4.5" fill="#1a120a"/><circle cx="14" cy="-38" r="4.5" fill="#1a120a"/>
<path d="M-40 10 L-52 -10 M40 10 L52 -10" stroke="#4f301a" stroke-width="22" stroke-linecap="round"/>
<g transform="translate(0,-4)"><rect x="-62" y="-6" width="124" height="54" rx="4" fill="#7a5a2a" stroke="#2a1a0a" stroke-width="5"/><rect x="-62" y="12" width="124" height="6" fill="#5a3f18"/>
<text x="0" y="38" font-family="Oswald" font-weight="700" font-size="20" fill="#ffc629" text-anchor="middle">MUNICIÓN</text></g>
</g>
<g id="legL"><rect x="-34" y="92" width="24" height="42" rx="10" fill="#4f301a"/></g><g id="legR"><rect x="10" y="92" width="24" height="42" rx="10" fill="#4f301a"/></g>
</g>
</svg>
'''

# escudo: oso cargando un proyectil
SVG_BADGE = '''<svg id="badge" class="clip fx" style="left:190px; top:330px; width:700px; height:840px;" data-start="41.0" data-duration="4.3" viewBox="0 0 350 420">
<text x="175" y="34" font-family="Space Mono" font-weight="700" font-size="22" fill="#c9b37e" text-anchor="middle" letter-spacing="3">SU NUEVO ESCUDO</text>
<g id="bdg" transform="translate(175,220)">
<circle cx="0" cy="0" r="150" fill="#eee3c6"/>
<circle id="ring" cx="0" cy="0" r="150" fill="none" stroke="#c8202f" stroke-width="16" stroke-dasharray="943" stroke-dashoffset="943"/>
<circle cx="0" cy="0" r="128" fill="none" stroke="#1a1a12" stroke-width="3"/>
<g id="bbear" fill="#3a2414">
<path d="M-40 110 L-34 40 Q-60 20 -52 -16 Q-46 -40 -20 -46 L-22 -60 Q-36 -66 -34 -84 Q-30 -100 -12 -98 Q-4 -112 14 -106 Q30 -100 26 -80 L40 -68 L28 -60 Q20 -54 12 -54 L18 -40 Q42 -30 44 0 L44 40 L52 110 L18 110 L10 60 L-6 60 L-8 110 Z"/>
<circle cx="-22" cy="-100" r="9"/>
<path d="M-40 -10 Q-70 -40 -60 -78" stroke="#3a2414" stroke-width="18" stroke-linecap="round" fill="none"/>
</g>
<g id="shell" transform="translate(-58,-92) rotate(-20)"><rect x="-14" y="-10" width="28" height="64" rx="3" fill="#ffc629" stroke="#1a1a12" stroke-width="3"/><path d="M-14 -10 Q0 -48 14 -10 Z" fill="#c98a4a" stroke="#1a1a12" stroke-width="3"/><rect x="-14" y="40" width="28" height="8" fill="#9a7a2a"/></g>
</g>
</svg>
'''

# hoja de alistamiento
FORM = '''<div id="form" class="clip" data-start="31.6" data-duration="3.2"><h3><small>EJÉRCITO POLACO · 2.º CUERPO</small>22.ª COMPAÑÍA DE SUMINISTRO DE ARTILLERÍA</h3>
<div class="f">NOMBRE <b id="f1">WOJTEK</b></div><div class="f">RANGO <b id="f2">SOLDADO RASO</b></div><div class="f">ESPECIE <b id="f3">OSO PARDO</b></div>
<div id="fstamp" class="stamp g" data-layout-allow-overlap>ALISTADO</div></div>
'''
DOG = '''<div id="tagdog" class="clip" data-start="4.1" data-duration="2.4"><div id="tagin"><div>SOLDADO</div><div><b>WOJTEK</b></div><div>RANGO ✓</div><div>N.º <i></i> ✓</div></div></div>
'''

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
''')
for i, (f, s, d, off, z0, z1, flt, pos) in enumerate(clips):
    P.append(f'<video id="bg{i}" class="clip bg" style="filter:{flt}; object-position:{pos}" src="assets/{f}" data-start="{s}" data-duration="{d}" data-media-start="{off}" muted playsinline></video>\n')
P.append(f'<div id="rays1" class="clip rays" data-start="0" data-duration="2.9"></div>\n')
P.append(f'<div id="rays2" class="clip rays" data-start="51.4" data-duration="{DUR-51.4:.2f}"></div>\n')
P.append(f'<div id="ol1" class="clip olive" style="opacity:.55" data-start="0" data-duration="2.9"></div>\n')
P.append('</div>\n')
P.append(f'<div id="shade" class="clip shade" data-start="0" data-duration="{DUR}"></div>\n')
P.append('<div id="fx">\n')
P.append(SVG_SALUTE_HOOK + SVG_SALUTE_END + SVG_IRAN + SVG_TRADE + SVG_BOTTLE + SVG_CIG + SVG_SHIP + SVG_CARRY + SVG_BADGE)
for k in range(8):
    P.append(f'<div id="bm{k}" class="clip boomc" style="left:{[60,700,380,120,760,300,560,40][k]}px; top:{[430,380,330,620,560,700,460,820][k]}px" data-start="37.8" data-duration="3.2"></div>\n')
    P.append(f'<div id="sm{k}" class="clip smk" style="left:{[60,700,380,120,760,300,560,40][k]+20}px; top:{[430,380,330,620,560,700,460,820][k]}px" data-start="37.8" data-duration="3.2"></div>\n')
P.append('</div>\n')
P.append(DOG + FORM)
# etiquetas de las animaciones
labels = [
    ("l_trade", 14.0, 2.6, 920, 'UN OSITO <span class="y">HUÉRFANO</span>'),
    ("l_bottle", 18.1, 2.7, 230, 'LECHE EN UNA<br><span class="y">BOTELLA DE VODKA</span>'),
    ("l_grow", 20.8, 0.7, 520, '<span class="y">CRECE…</span>'),
    ("l_cig", 21.5, 3.1, 330, 'SE COMÍA<br><span class="y">LOS CIGARRILLOS</span>'),
    ("l_ship", 26.4, 4.2, 230, '<small>REGLA DE LOS BARCOS BRITÁNICOS</small><span class="y">PROHIBIDO</span> MASCOTAS'),
    ("l_carry", 37.8, 3.2, 230, '<small>SEGÚN SUS COMPAÑEROS</small>CARGABA <span class="y">CAJAS DE MUNICIÓN</span>'),
    ("l_end", 51.4, DUR - 51.4, 200, 'HASTA EL<br><span class="y">ÚLTIMO DÍA…</span>'),
]
for lid, s, d, top, inner in labels:
    P.append(f'<div id="{lid}" class="clip lbl" style="top:{top}px" data-start="{s}" data-duration="{d:.2f}"><div id="{lid}i">{inner}</div></div>\n')
for cid, s, d, inner, top in cards:
    P.append(f'<div id="c_{cid}" class="clip card" style="top:{top}px" data-start="{s}" data-duration="{d}"><div id="ci_{cid}">{inner}</div></div>\n')
for k, t in enumerate(flash_times):
    P.append(f'<div id="fl{k}" class="clip flash" data-start="{max(t-0.05,0):.2f}" data-duration="0.5"></div>\n')
for gi, (gs, ge, chunk) in enumerate(groups):
    nxt = groups[gi+1][0] if gi+1 < len(groups) else DUR
    gdur = min(ge + 0.15, nxt) - gs
    ws = "".join(f'<span id="g{gi}w{j}" class="{"k" if w in KEY else ""}">{html.escape(w)}</span>' for j, (w, a, b) in enumerate(chunk))
    nch = sum(len(w) for w, _, _ in chunk)
    fs = 92 if nch <= 12 else (80 if nch <= 17 else 68)
    P.append(f'<div id="g{gi}" style="font-size:{fs}px" class="clip cap" data-start="{gs:.2f}" data-duration="{gdur:.2f}">{ws}</div>\n')

J = ["const tl = gsap.timeline({ paused: true });"]
for i, (f, s, d, off, z0, z1, flt, pos) in enumerate(clips):
    J.append(f'tl.fromTo("#bg{i}", {{scale:{z0}}}, {{scale:{z1}, duration:{d}, ease:"none"}}, {s});')
J.append('tl.fromTo("#rays1", {rotation:0}, {rotation:20, duration:2.9, ease:"none"}, 0);')
J.append(f'tl.fromTo("#rays2", {{rotation:-20}}, {{rotation:0, duration:{DUR-51.4:.2f}, ease:"none"}}, 51.4);')
J.append('tl.set("#ol1", {opacity:.55}, 0);')
# tarjetas (el gancho ya está visible en el cuadro 0)
for cid, s, d, inner, top in cards:
    if cid == "hook":
        J.append(f'tl.fromTo("#ci_hook", {{scale:1.04}}, {{scale:1, duration:.6, ease:"power2.out"}}, 0);')
    elif cid == "real":
        J.append(f'tl.fromTo("#ci_real", {{opacity:0, scale:3}}, {{opacity:1, scale:1, duration:.16, ease:"power4.in"}}, {s+0.12:.2f});')
    else:
        J.append(f'tl.fromTo("#ci_{cid}", {{opacity:0, scale:.85, y:30}}, {{opacity:1, scale:1, y:0, duration:.35, ease:"back.out(1.7)"}}, {s});')
    J.append(f'tl.to("#ci_{cid}", {{opacity:0, duration:.2, ease:"power2.in"}}, {s + d - 0.22:.2f});')
for lid, s, d, top, inner in labels:
    if lid != "l_end":
        J.append(f'tl.fromTo("#{lid}i", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.3, ease:"power2.out"}}, {s+0.1:.2f});')
        J.append(f'tl.to("#{lid}i", {{opacity:0, duration:.2}}, {s + d - 0.22:.2f});')
    else:
        J.append(f'tl.fromTo("#{lid}i", {{opacity:0, scale:.9}}, {{opacity:1, scale:1, duration:.4, ease:"back.out(1.7)"}}, {s+0.1:.2f});')
for gi, (gs, ge, chunk) in enumerate(groups):
    for j, (w, a, b) in enumerate(chunk):
        if gi == 0 and j < 3:
            continue  # visible desde el cuadro 0
        J.append(f'tl.fromTo("#g{gi}w{j}", {{opacity:0, y:40, scale:.6}}, {{opacity:1, y:0, scale:1, duration:.22, ease:"back.out(2.5)"}}, {a:.2f});')
for k, t in enumerate(flash_times):
    peak = .9 if t in BIG_FLASH else .45
    J.append(f'tl.fromTo("#fl{k}", {{opacity:0}}, {{opacity:{peak}, duration:.06}}, {max(t-0.04,0):.2f});')
    J.append(f'tl.to("#fl{k}", {{opacity:0, duration:.3, ease:"power2.out"}}, {t+0.03:.2f});')

# oso que saluda (gancho y final)
for p, t0, d in (("a", 0.0, 2.9), ("b", 51.4, DUR - 51.4)):
    sid = "#sal1" if p == "a" else "#sal2"
    J.append(f'tl.fromTo("{sid}", {{y:0}}, {{y:-14, duration:.5, ease:"sine.inOut", yoyo:true, repeat:{int(d/0.5)}}}, {t0});')
    if p == "a":
        J.append(f'tl.set("#{p}armR", {{rotation:-150, svgOrigin:"150 160"}}, 0);')
    else:
        J.append(f'tl.fromTo("#{p}armR", {{rotation:0, svgOrigin:"150 160"}}, {{rotation:-150, svgOrigin:"150 160", duration:.5, ease:"back.out(1.6)"}}, {t0+0.2:.2f});')
    J.append(f'tl.to("#{p}eyes", {{scaleY:.1, svgOrigin:"100 88", duration:.08, yoyo:true, repeat:1}}, {t0+1.3:.2f});')
J.append('tl.to("#sal1", {scale:.85, opacity:.0, duration:.25}, 2.68);')
# chapa militar
J.append('tl.fromTo("#tagin", {x:900, rotation:20}, {x:0, rotation:-4, duration:.5, ease:"back.out(1.4)"}, 4.12);')
J.append('tl.to("#tagin", {rotation:3, duration:.8, ease:"sine.inOut", yoyo:true, repeat:1}, 4.65);')
J.append('tl.to("#tagin", {y:80, opacity:0, duration:.2}, 6.28);')
# Irán: pin cae + contador de años
J.append('tl.fromTo("#pin", {y:-260}, {y:0, duration:.5, ease:"bounce.out"}, 8.7);')
J.append('tl.fromTo("#mnt", {scaleY:0, transformOrigin:"50% 100%"}, {scaleY:1, duration:.5, ease:"power2.out"}, 8.55);')
J.append('const y1={v:1939}; tl.to(y1, {v:1942, duration:.9, ease:"power2.out", onUpdate:()=>{document.getElementById("yr1").textContent=Math.round(y1.v)}}, 9.3);')
# trato
J.append('tl.fromTo("#trade", {scale:.6, opacity:0, transformOrigin:"50% 50%"}, {scale:1, opacity:1, duration:.4, ease:"back.out(1.6)"}, 14.02);')
J.append('tl.fromTo("#arrows", {x:-20}, {x:20, duration:.4, ease:"sine.inOut", yoyo:true, repeat:4}, 14.4);')
J.append('tl.fromTo("#cans", {y:-200, opacity:0}, {y:0, opacity:1, duration:.5, ease:"bounce.out"}, 14.6);')
J.append('tl.to("#cub", {rotation:-6, svgOrigin:"80 80", duration:.3, yoyo:true, repeat:5, ease:"sine.inOut"}, 14.5);')
# botella
J.append('tl.fromTo("#bottle", {y:200, opacity:0}, {y:0, opacity:1, duration:.4, ease:"back.out(1.5)"}, 18.12);')
J.append('tl.fromTo("#milk", {attr:{y:230}}, {attr:{y:60}, duration:1.8, ease:"power1.inOut"}, 18.45);')
J.append('tl.to("#bottle", {rotation:-12, transformOrigin:"50% 90%", duration:.5, yoyo:true, repeat:2, ease:"sine.inOut"}, 19.0);')
# cigarrillo comido a mordiscos
J.append('tl.fromTo("#cig", {x:-400, opacity:0}, {x:0, opacity:1, duration:.4, ease:"power2.out"}, 21.55);')
for k, t in enumerate([22.3, 22.9, 23.5]):
    J.append(f'tl.to("#cigbody", {{scaleX:{1-0.25*(k+1):.2f}, svgOrigin:"40 61", duration:.12, ease:"power4.in"}}, {t});')
    J.append(f'tl.fromTo("#nam", {{opacity:0, scale:.4, svgOrigin:"330 30"}}, {{opacity:1, scale:1.2, svgOrigin:"330 30", duration:.15}}, {t});')
    J.append(f'tl.to("#nam", {{opacity:0, duration:.2}}, {t+0.35:.2f});')
# barco
J.append('tl.fromTo("#boat", {x:-420}, {x:-40, duration:3.9, ease:"none"}, 26.4);')
J.append('tl.to("#boat", {rotation:2.5, svgOrigin:"270 280", duration:.6, yoyo:true, repeat:6, ease:"sine.inOut"}, 26.4);')
J.append('tl.fromTo("#waves1", {x:0}, {x:-120, duration:2, ease:"none", repeat:1}, 26.4);')
J.append('tl.fromTo("#waves2", {x:-120}, {x:0, duration:2, ease:"none", repeat:1}, 26.4);')
for k in range(3):
    J.append(f'tl.fromTo("#sk{k}", {{x:0, y:0, scale:.6, opacity:.85}}, {{x:{-60-20*k}, y:-110, scale:2.4, opacity:0, duration:1.3, ease:"power1.out", repeat:2}}, {26.4+k*0.43:.2f});')
J.append('tl.fromTo("#itlab", {opacity:0, y:-20}, {opacity:1, y:0, duration:.3}, 26.6);')
J.append('tl.to("#itlab", {opacity:0, duration:.2}, 27.7);')
J.append('tl.fromTo("#nopets", {scale:3.4, opacity:0, svgOrigin:"0 0"}, {scale:1, opacity:1, svgOrigin:"0 0", duration:.18, ease:"power4.in"}, 28.1);')
for k in range(4):
    J.append(f'tl.to("#cam", {{x:{14*math.sin(k*2.1):.1f}, y:{14*math.cos(k*1.3):.1f}, duration:.06}}, {28.28+k*0.06:.2f});')
J.append('tl.to("#cam", {x:0, y:0, duration:.12}, 28.55);')
# alerta problema
J.append('tl.fromTo("#ci_prob", {rotation:-6}, {rotation:-1, duration:.3, ease:"back.out(3)"}, 24.85);')
# hoja de alistamiento
J.append('tl.fromTo("#form", {y:900, rotation:8}, {y:0, rotation:-2, duration:.45, ease:"back.out(1.3)"}, 31.62);')
J.append('tl.fromTo("#f1", {opacity:0, x:-30}, {opacity:1, x:0, duration:.2}, 32.0);')
J.append('tl.fromTo("#f2", {opacity:0, x:-30}, {opacity:1, x:0, duration:.2}, 32.8);')
J.append('tl.fromTo("#f3", {opacity:0, x:-30}, {opacity:1, x:0, duration:.2}, 33.3);')
J.append('tl.fromTo("#fstamp", {opacity:0, scale:3, rotation:-30}, {opacity:1, scale:1, rotation:-12, duration:.16, ease:"power4.in"}, 33.75);')
J.append('tl.to("#form", {y:80, opacity:0, duration:.2}, 34.58);')
# Montecassino: oso cargando la caja bajo fuego + sacudida máxima
J.append('tl.fromTo("#walker", {x:-80, y:250}, {x:600, y:250, duration:3.2, ease:"none"}, 37.8);')
for k in range(8):
    t = 37.8 + k*0.4
    J.append(f'tl.to("#legL", {{y:-10, duration:.2, yoyo:true, repeat:1}}, {t:.2f}); tl.to("#legR", {{y:-10, duration:.2, yoyo:true, repeat:1}}, {t+0.2:.2f});')
    J.append(f'tl.to("#wbody", {{y:-6, duration:.2, yoyo:true, repeat:1}}, {t:.2f});')
for k in range(8):
    t0 = 37.85 + k*0.36
    J.append(f'tl.fromTo("#bm{k}", {{scale:.2, opacity:0}}, {{scale:1.6, opacity:1, duration:.18, ease:"power3.out"}}, {t0:.2f}); tl.to("#bm{k}", {{opacity:0, scale:2, duration:.35}}, {t0+0.18:.2f});')
    J.append(f'tl.fromTo("#sm{k}", {{scale:.6, opacity:0, y:0}}, {{scale:2.4, opacity:.85, y:-120, duration:.9, ease:"power1.out"}}, {t0+0.1:.2f}); tl.to("#sm{k}", {{opacity:0, duration:.5}}, {t0+1.0:.2f});')
for k in range(26):
    t = 37.8 + k*0.12
    a = 26 if k < 10 else 12
    J.append(f'tl.to("#cam", {{x:{a*math.sin(k*2.3):.1f}, y:{a*math.cos(k*1.7):.1f}, duration:.12, ease:"sine.inOut"}}, {t:.2f});')
    J.append(f'tl.to("#fx", {{x:{0.6*a*math.sin(k*1.9):.1f}, y:{0.6*a*math.cos(k*2.2):.1f}, duration:.12, ease:"sine.inOut"}}, {t:.2f});')
J.append('tl.to("#cam", {x:0, y:0, duration:.2}, 40.95); tl.to("#fx", {x:0, y:0, duration:.2}, 40.95);')
# escudo
J.append('tl.fromTo("#bdg", {scale:.3, opacity:0, svgOrigin:"0 0"}, {scale:1, opacity:1, svgOrigin:"0 0", duration:.5, ease:"back.out(1.5)"}, 41.05);')
J.append('tl.to("#ring", {attr:{"stroke-dashoffset":0}, duration:1.2, ease:"power2.inOut"}, 41.3);')
J.append('tl.fromTo("#bbear", {opacity:0, y:30}, {opacity:1, y:0, duration:.4}, 41.6);')
J.append('tl.fromTo("#shell", {opacity:0, y:-80}, {opacity:1, y:0, duration:.4, ease:"bounce.out"}, 43.2);')
J.append('tl.to("#bdg", {rotation:4, svgOrigin:"0 0", duration:.6, yoyo:true, repeat:2, ease:"sine.inOut"}, 43.6);')
J.append('tl.to("#badge", {opacity:0, duration:.2}, 45.08);')
# zoológico: contador 1947 -> 1963
J.append('const y2={v:1947}; tl.to(y2, {v:1963, duration:2.6, ease:"power1.inOut", onUpdate:()=>{document.getElementById("yr2").textContent=Math.round(y2.v)}}, 48.0);')
J.append('window.__timelines = window.__timelines || {}; window.__timelines["main"] = tl;')
P.append("</div>\n<script>\n" + "\n".join(J) + "\n</script>\n</body>\n</html>\n")
open(OUT, "w").write("".join(P))
print(len(groups), "grupos, DUR", DUR)
