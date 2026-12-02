import html, json, math, os, re, subprocess, sys

ROOT = '/home/claude/largo'
W, H = 1920, 1080
T = json.load(open(f'{ROOT}/timing.json'))
G = {c['id']: c for c in json.load(open(f'{ROOT}/guion.json'))}
CL = json.load(open(f'{ROOT}/clips.json'))

AMBAR = '#e8c547'; ROJO = '#d4372c'; PAPEL = '#efe6d3'; VERDE = '#071318'; TINTA = '#1a1c18'; MUSGO = '#7fae6a'; CIELO = '#8fc3d9'

def norm(s):
    s = s.lower()
    for a, b in zip('áéíóúü', 'aeiouu'): s = s.replace(a, b)
    return re.sub(r'[^a-z0-9ñ]', '', s)

class Comp:
    def __init__(self, cid, num, title):
        self.cid, self.num, self.title = cid, num, title
        self.OFF = 0.0 if num == 1 else 2.4
        d = T[cid]
        self.vdur = d['dur']
        self.words = [(w, s + self.OFF, e + self.OFF) for w, s, e in d['words']]
        self.DUR = round(self.OFF + self.vdur + (2.2 if num == 9 else 0.9), 2)
        self.H = []; self.J = []; self.n = 0; self.flash = []; self.shakes = []; self.sfx = []
        self.keys = set()

    def at(self, phrase, occ=1):
        toks = [norm(t) for t in phrase.split()]
        ws = [norm(w) for w, _, _ in self.words]
        c = 0
        for i in range(len(ws) - len(toks) + 1):
            if ws[i:i + len(toks)] == toks:
                c += 1
                if c == occ: return self.words[i][1]
        raise ValueError(f'{self.cid}: no encuentro "{phrase}"')

    def end_of(self, phrase):
        toks = [norm(t) for t in phrase.split()]
        ws = [norm(w) for w, _, _ in self.words]
        for i in range(len(ws) - len(toks) + 1):
            if ws[i:i + len(toks)] == toks:
                return self.words[i + len(toks) - 1][2]
        raise ValueError(phrase)

    def uid(self, p='e'):
        self.n += 1; return f'{p}{self.n}'

    def el(self, inner, s, d, cls='', style=''):
        i = self.uid()
        self.H.append(f'<div id="{i}" class="clip {cls}" style="{style}" data-start="{s:.2f}" data-duration="{d:.2f}"><div id="{i}i" class="inner">{inner}</div></div>\n')
        return i

    def pop(self, i, s, d, frm='{opacity:0, scale:.8, y:40}', ease='back.out(1.6)', out=True):
        self.J.append(f'tl.fromTo("#{i}i", {frm}, {{opacity:1, scale:1, y:0, x:0, rotation:0, duration:.45, ease:"{ease}"}}, {s + .02:.2f});')
        if out: self.J.append(f'tl.to("#{i}i", {{opacity:0, duration:.25}}, {s + d - .28:.2f});')

    def js(self, line): self.J.append(line)

# ---------------- componentes ----------------

def big_text(C, s, d, lines, size=150, top=220, stamp=None, sub=None):
    spans = ''.join(f'<span class="bl" style="color:{c}">{html.escape(t)}</span>' for t, c in lines)
    extra = f'<div class="sub">{html.escape(sub)}</div>' if sub else ''
    dm = C.uid('dm')
    C.H.append(f'<div id="{dm}" class="clip dimcard" data-start="{s:.2f}" data-duration="{d:.2f}"></div>\n')
    C.js(f'tl.fromTo("#{dm}", {{opacity:0}}, {{opacity:1, duration:.3}}, {s:.2f}); tl.to("#{dm}", {{opacity:0, duration:.3}}, {s+d-.3:.2f});')
    i = C.el(f'<div class="bigt" style="font-size:{size}px">{spans}</div>{extra}', s, d, 'card', f'top:{top}px')
    C.js(f'tl.fromTo("#{i}i .bl", {{opacity:0, y:80, skewY:6}}, {{opacity:1, y:0, skewY:0, duration:.5, stagger:.18, ease:"power3.out"}}, {s+.02:.2f});')
    if sub: C.js(f'tl.fromTo("#{i}i .sub", {{opacity:0}}, {{opacity:1, duration:.4}}, {s+.5:.2f});')
    C.js(f'tl.to("#{i}i", {{opacity:0, duration:.25}}, {s+d-.28:.2f});')
    if stamp: stamp_on(C, s + stamp[1], d - stamp[1], stamp[0], top + 40)
    return i

def stamp_on(C, s, d, text, top=300, color=ROJO, rot=-12, left=None, size=None):
    style = f'top:{top}px;' + (f'left:{left}px;' if left is not None else 'left:0;right:0;text-align:center;')
    i = C.el(f'<span class="stamp" style="color:{color};border-color:{color};{f'font-size:{size}px' if size else ''}">{html.escape(text)}</span>', s, d, 'free', style + 'z-index:9')
    C.js(f'tl.fromTo("#{i}i", {{opacity:0, scale:3, rotation:{rot-20}}}, {{opacity:1, scale:1, rotation:{rot}, duration:.18, ease:"power4.in"}}, {s:.2f});')
    C.js(f'tl.to("#{i}i", {{opacity:0, duration:.2}}, {s+d-.22:.2f});')
    C.shakes.append(s + .18); C.sfx.append(('boom', s + .15, .5))

def date_card(C, s, d, place, year, left=110, top=150):
    inner = f'<div class="tag"><div class="tag-l">{html.escape(place)}</div><div class="tag-y">{html.escape(year)}</div></div>'
    i = C.el(inner, s, d, 'free', f'left:{left}px;top:{top}px')
    C.js(f'tl.fromTo("#{i}i", {{opacity:0, x:-120}}, {{opacity:1, x:0, duration:.5, ease:"power3.out"}}, {s+.02:.2f});')
    C.js(f'tl.fromTo("#{i}i .tag-y", {{clipPath:"inset(0 100% 0 0)"}}, {{clipPath:"inset(0 0% 0 0)", duration:.6, ease:"steps(6)"}}, {s+.35:.2f});')
    C.js(f'tl.to("#{i}i", {{opacity:0, x:-60, duration:.3}}, {s+d-.32:.2f});')

def counter(C, s, d, to, label, prefix='', suffix='', top=230, fmt_thousands=False):
    i = C.el(f'<div class="cnt"><b>{prefix}<span class="num">0</span>{suffix}</b><small>{html.escape(label)}</small></div>', s, d, 'card', f'top:{top}px')
    C.pop(i, s, d)
    f = 'Math.round(o.v).toLocaleString("es-ES")' if fmt_thousands else 'Math.round(o.v)'
    C.js(f'(()=>{{const o={{v:0}}; tl.to(o, {{v:{to}, duration:1.4, ease:"power2.out", onUpdate:()=>{{document.querySelector("#{i}i .num").textContent={f}}}}}, {s+.2:.2f});}})();')
    C.sfx.append(('whoosh', s, .6))
    return i

def paper(C, s, d, title, body, stamp=None, top=170, w=1000, rot=-2, typed=True, cls='paper'):
    inner = f'<div class="{cls}" style="width:{w}px"><div class="p-h">{html.escape(title)}</div><div class="p-b">{body}</div></div>'
    i = C.el(inner, s, d, 'card', f'top:{top}px')
    C.js(f'tl.fromTo("#{i}i", {{opacity:0, y:500, rotation:{rot+8}}}, {{opacity:1, y:0, rotation:{rot}, duration:.6, ease:"power3.out"}}, {s+.02:.2f});')
    if typed:
        C.js(f'tl.fromTo("#{i}i .p-b", {{clipPath:"inset(0 0 100% 0)"}}, {{clipPath:"inset(0 0 0% 0)", duration:1.2, ease:"steps(8)"}}, {s+.5:.2f});')
    C.js(f'tl.to("#{i}i", {{opacity:0, y:-60, duration:.3}}, {s+d-.32:.2f});')
    C.sfx.append(('whoosh', s, .6))
    if stamp:
        stamp_on(C, s + stamp[1], d - stamp[1], stamp[0], top + 160)
    return i
def icon_row(C, s, d, items, top=300, title=None):
    cells = ''.join(f'<div class="ic"><div class="ic-s">{svg}</div><div class="ic-t">{html.escape(t)}</div></div>' for svg, t in items)
    tt = f'<div class="rowtitle">{html.escape(title)}</div>' if title else ''
    i = C.el(f'{tt}<div class="icrow">{cells}</div>', s, d, 'card', f'top:{top}px')
    C.js(f'tl.fromTo("#{i}i", {{opacity:0}}, {{opacity:1, duration:.3}}, {s+.02:.2f});')
    C.js(f'tl.fromTo("#{i}i .ic", {{opacity:0, y:60, scale:.6}}, {{opacity:1, y:0, scale:1, duration:.45, stagger:{min(.9, (d-1.5)/max(1,len(items))):.2f}, ease:"back.out(1.8)"}}, {s+.15:.2f});')
    C.js(f'tl.to("#{i}i", {{opacity:0, duration:.25}}, {s+d-.28:.2f});')
def subscribe(C, s, d):
    i = C.el('<div class="cta"><span class="bell">🔔</span> SUSCRÍBETE</div>', s, d, 'card', 'top:560px')
    C.pop(i, s, d)
    C.js(f'tl.to("#{i}i .cta", {{scale:1.07, duration:.4, yoyo:true, repeat:{int(d/0.4)-2}, ease:"sine.inOut"}}, {s+.6:.2f});')
    C.js(f'tl.to("#{i}i .bell", {{rotation:18, duration:.12, yoyo:true, repeat:{int(d/0.12)-4}, ease:"sine.inOut", transformOrigin:"50% 0%"}}, {s+.6:.2f});')
def title_card(C):
    i = C.el(f'<div class="chap"><div class="ch-n">CAPÍTULO {C.num - 1}</div><div class="ch-t">{html.escape(C.title.upper())}</div><div class="ch-l"></div></div>', 0, C.OFF, 'card', 'top:330px;z-index:9')
    C.js(f'tl.fromTo("#{i}i .ch-n", {{opacity:0, scaleX:1.6}}, {{opacity:1, scaleX:1, duration:.8, ease:"power3.out"}}, .05);')
    C.js(f'tl.fromTo("#{i}i .ch-t", {{opacity:0, y:60}}, {{opacity:1, y:0, duration:.6, ease:"power3.out"}}, .3);')
    C.js(f'tl.fromTo("#{i}i .ch-l", {{scaleX:0}}, {{scaleX:1, duration:.8, ease:"power3.out"}}, .5);')
    C.js(f'tl.to("#{i}i", {{opacity:0, duration:.3}}, {C.OFF-.35:.2f});')
    C.H.append(f'<div id="tcdim" class="clip" style="position:absolute;inset:0;z-index:8;background:rgba(10,14,10,.72)" data-start="0" data-duration="{C.OFF:.2f}"></div>\n')
    C.js(f'tl.to("#tcdim", {{opacity:0, duration:.35}}, {C.OFF-.4:.2f});')
    C.sfx.append(('boom', .05, .35)); C.sfx.append(('whoosh', C.OFF - .45, .6))


# ---------------- componentes nuevos (Onoda) ----------------

def fade_out(C, i, s, d):
    C.js(f'tl.to("#{i}i", {{opacity:0, duration:.25}}, {s+d-.28:.2f});')

# ---------------- paleta Anna Anderson ----------------
AMBAR = '#d9b45a'; ROJO = '#c8283a'; PAPEL = '#f1e6cf'; VERDE = '#120a12'; TINTA = '#1c1418'; HIELO = '#9cc9e0'; OKV = '#48d17a'; CIELO = HIELO

def fade_out(C, i, s, d):
    C.js(f'tl.to("#{i}i", {{opacity:0, duration:.25}}, {s+d-.28:.2f});')

WOMAN = ('<svg viewBox="0 0 200 240"><circle cx="100" cy="86" r="44" fill="currentColor"/><circle cx="104" cy="36" r="24" fill="currentColor"/>'
         '<path d="M84 122 h32 v24 h-32z" fill="currentColor"/><path d="M18 240 q8 -84 82 -100 q74 16 82 100z" fill="currentColor"/></svg>')
MAN = ('<svg viewBox="0 0 200 240"><circle cx="100" cy="82" r="42" fill="currentColor"/><path d="M66 92 q34 56 68 0 v22 q-34 44 -68 0z" fill="currentColor"/>'
       '<path d="M84 118 h32 v24 h-32z" fill="currentColor"/><path d="M18 240 q8 -88 82 -102 q74 14 82 102z" fill="currentColor"/></svg>')
BOY = ('<svg viewBox="0 0 200 240"><circle cx="100" cy="86" r="42" fill="currentColor"/><path d="M84 122 h32 v24 h-32z" fill="currentColor"/>'
       '<path d="M22 240 q8 -84 78 -98 q70 14 78 98z" fill="currentColor"/></svg>')
CROWN = ('<svg viewBox="0 0 300 230" width="{w}"><g fill="none" stroke="#d9b45a" stroke-width="12"><path d="M44 172 Q40 66 150 56 Q260 66 256 172"/><path d="M150 56 V172"/><path d="M96 172 Q90 96 150 70 Q210 96 204 172"/></g>'
         '<rect x="30" y="168" width="240" height="36" rx="8" fill="#d9b45a" stroke="#7a5a1a" stroke-width="4"/><circle cx="150" cy="44" r="15" fill="#d9b45a"/>'
         '<path d="M150 4 v30 M136 18 h28" stroke="#d9b45a" stroke-width="9"/><g fill="#c8283a"><circle cx="78" cy="186" r="9"/><circle cx="150" cy="186" r="10"/><circle cx="222" cy="186" r="9"/></g>'
         '<g fill="#f1e6cf"><circle cx="114" cy="186" r="6"/><circle cx="186" cy="186" r="6"/></g></svg>')

SVI = {
 'lupa': '<svg viewBox="0 0 100 100"><circle cx="42" cy="42" r="26" fill="rgba(156,201,224,.25)" stroke="#d9b45a" stroke-width="8"/><rect x="62" y="60" width="34" height="13" rx="6" fill="#d9b45a" transform="rotate(45 62 60)"/></svg>',
 'mazo': '<svg viewBox="0 0 100 100"><rect x="22" y="18" width="46" height="24" rx="6" fill="#8a5a2b" transform="rotate(-30 45 30)"/><rect x="44" y="34" width="10" height="52" rx="4" fill="#b07a3c" transform="rotate(-30 49 60)"/><rect x="14" y="80" width="60" height="10" rx="3" fill="#6b4422"/></svg>',
 'libro': '<svg viewBox="0 0 100 100"><path d="M10 24 q20 -8 40 4 q20 -12 40 -4 v58 q-20 -8 -40 4 q-20 -12 -40 -4z" fill="#f1e6cf" stroke="#8b7f66" stroke-width="3"/><path d="M50 28 v58" stroke="#8b7f66" stroke-width="3"/></svg>',
 'cine': '<svg viewBox="0 0 100 100"><rect x="10" y="22" width="80" height="56" rx="4" fill="#1c1418" stroke="#d9b45a" stroke-width="4"/><g fill="#d9b45a"><rect x="14" y="26" width="8" height="8"/><rect x="14" y="66" width="8" height="8"/><rect x="78" y="26" width="8" height="8"/><rect x="78" y="66" width="8" height="8"/></g><path d="M40 38 l24 12 l-24 12z" fill="#c8283a"/></svg>',
 'llave': '<svg viewBox="0 0 100 100"><circle cx="30" cy="50" r="16" fill="none" stroke="#d9b45a" stroke-width="8"/><path d="M46 50 h44 M78 50 v14 M66 50 v10" stroke="#d9b45a" stroke-width="8"/></svg>',
 'corona': '<svg viewBox="0 0 100 100"><path d="M14 74 l6 -42 l18 20 l12 -28 l12 28 l18 -20 l6 42z" fill="#d9b45a" stroke="#7a5a1a" stroke-width="3"/><rect x="14" y="72" width="72" height="10" fill="#c8283a"/></svg>',
 'x': '<svg viewBox="0 0 100 100"><path d="M24 24 L76 76 M76 24 L24 76" stroke="#c8283a" stroke-width="14" stroke-linecap="round"/></svg>',
 'doc': '<svg viewBox="0 0 100 100"><path d="M24 10 h38 l16 16 v64 h-54z" fill="#f1e6cf"/><path d="M34 40 h32 M34 52 h32 M34 64 h22" stroke="#8b7f66" stroke-width="5"/></svg>',
}

def icon_box(C, s, d, items, top=290, title=None):
    icon_row(C, s, d, items, top=top, title=title)

def hook_title(C, s, d, l1, l2):
    inner = (f'<div class="hk">{CROWN.format(w=360)}<div class="hk-1">{html.escape(l1)}</div><div class="hk-2">{html.escape(l2)}</div></div>')
    dm = C.uid('dm')
    C.H.append(f'<div id="{dm}" class="clip dimcard" data-start="{s:.2f}" data-duration="{d:.2f}"></div>\n')
    C.js(f'tl.fromTo("#{dm}", {{opacity:0}}, {{opacity:1, duration:.2}}, {s:.2f}); tl.to("#{dm}", {{opacity:0, duration:.3}}, {s+d-.3:.2f});')
    i = C.el(inner, s, d, 'card', 'top:120px')
    C.js(f'tl.fromTo("#{i}i svg", {{opacity:0, y:-300, rotation:-20}}, {{opacity:1, y:0, rotation:0, duration:.55, ease:"bounce.out"}}, {s+.02:.2f});')
    C.js(f'tl.fromTo("#{i}i .hk-1", {{opacity:0, scale:1.8}}, {{opacity:1, scale:1, duration:.35, ease:"power3.out"}}, {s+.3:.2f});')
    C.js(f'tl.fromTo("#{i}i .hk-2", {{opacity:0, y:60}}, {{opacity:1, y:0, duration:.4, ease:"power3.out"}}, {s+.7:.2f});')
    C.js(f'tl.to("#{i}i svg", {{filter:"drop-shadow(0 0 40px rgba(217,180,90,.9))", duration:.6, yoyo:true, repeat:{max(1,int(d/0.6)-2)}}}, {s+.6:.2f});')
    fade_out(C, i, s, d)
    C.sfx.append(('boom', s + .4, .5)); C.shakes.append(s + .45)

def canal(C, s, d, title, splash=True):
    i = C.uid('cn')
    roofs = ('M0 520 L0 430 L60 430 L60 380 L90 350 L120 380 L120 430 L200 430 L200 360 L240 320 L280 360 L280 430 L340 430 L340 400 L380 370 L420 400 L420 430 '
             'L520 430 L520 340 L560 300 L600 340 L600 430 L640 430 L640 250 L660 220 L680 250 L680 430 L760 430 L760 390 L820 350 L880 390 L880 430 L1000 430 L1000 370 '
             'L1050 330 L1100 370 L1100 430 L1180 430 L1180 300 L1220 260 L1260 300 L1260 430 L1330 430 L1330 380 L1380 350 L1430 380 L1430 430 L1520 430 L1520 340 '
             'L1560 310 L1600 340 L1600 430 L1700 430 L1700 390 L1760 360 L1820 390 L1820 430 L1920 430 L1920 520Z')
    wins = ''.join(f'<rect x="{x}" y="{y}" width="14" height="20" fill="#f2c46b" opacity=".85"/>' for x, y in [(80,400),(230,390),(360,410),(545,370),(560,400),(780,405),(1030,390),(1200,340),(1210,390),(1360,400),(1545,360),(1560,400),(1740,405)])
    waves = ''.join(f'<path class="wv" d="M0 {640+k*55} q120 -18 240 0 t240 0 t240 0 t240 0 t240 0 t240 0 t240 0 t240 0 t240 0" fill="none" stroke="rgba(156,201,224,{.35-k*.04:.2f})" stroke-width="4"/>' for k in range(7))
    svg = (f'<svg viewBox="0 0 1920 1080" width="1920" height="1080"><defs><linearGradient id="{i}sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#07050c"/><stop offset="1" stop-color="#2a1830"/></linearGradient></defs>'
           f'<rect width="1920" height="1080" fill="url(#{i}sk)"/><circle cx="1560" cy="150" r="70" fill="#f1e6cf" opacity=".9"/>'
           f'<path d="{roofs}" fill="#0b070d"/>{wins}<rect y="520" width="1920" height="560" fill="#0c1420"/>'
           f'<path d="M560 520 Q960 300 1360 520 L1360 560 L1300 560 Q960 380 620 560 L560 560Z" fill="#1a1216" stroke="#3a2a30" stroke-width="4"/>'
           f'<path d="M560 512 H1360" stroke="#3a2a30" stroke-width="16"/>{waves}'
           f'<g class="spl"><ellipse cx="960" cy="720" rx="40" ry="10" fill="none" stroke="#f1e6cf" stroke-width="6"/><ellipse cx="960" cy="720" rx="40" ry="10" fill="none" stroke="#9cc9e0" stroke-width="4"/></g></svg>')
    C.H.append(f'<div id="{i}" class="clip mapbox" style="background:none" data-start="{s:.2f}" data-duration="{d:.2f}"><div id="{i}i" class="inner">{svg}<div class="maptitle">{html.escape(title)}</div></div></div>\n')
    C.js(f'tl.fromTo("#{i}i", {{opacity:0, scale:1.08}}, {{opacity:1, scale:1, duration:.5}}, {s+.02:.2f});')
    C.js(f'tl.to("#{i}i .wv", {{x:-120, duration:2.4, repeat:{max(1,int(d/2.4))}, ease:"none", stagger:.15}}, {s:.2f});')
    if splash:
        C.js(f'tl.fromTo("#{i}i .spl ellipse", {{scale:.2, opacity:1, transformOrigin:"960px 720px"}}, {{scale:6, opacity:0, duration:1.6, stagger:.35, repeat:{max(0,int(d/2.2)-1)}, repeatDelay:.6, ease:"power2.out"}}, {s+.5:.2f});')
        C.sfx.append(('boom', s + .5, .4))
    C.js(f'tl.to("#{i}i", {{opacity:0, duration:.3}}, {s+d-.32:.2f});')

def cameo(C, s, d, l1, l2, q=True, top=170, color=None):
    col = color or PAPEL
    qm = '<div class="cm-q">?</div>' if q else ''
    inner = (f'<div class="cm"><div class="cm-f" style="color:{col}">{WOMAN}{qm}</div>'
             f'<div class="cm-t"><b>{html.escape(l1)}</b><span>{html.escape(l2)}</span></div></div>')
    i = C.el(inner, s, d, 'card', f'top:{top}px')
    C.js(f'tl.fromTo("#{i}i .cm-f", {{opacity:0, scale:.4, rotation:-8}}, {{opacity:1, scale:1, rotation:0, duration:.55, ease:"back.out(1.7)"}}, {s+.02:.2f});')
    if q: C.js(f'tl.fromTo("#{i}i .cm-q", {{opacity:0, scale:3}}, {{opacity:1, scale:1, duration:.3, ease:"power4.in"}}, {s+.5:.2f}); tl.to("#{i}i .cm-q", {{scale:1.15, duration:.5, yoyo:true, repeat:{max(1,int(d/0.5)-3)}}}, {s+.9:.2f});')
    C.js(f'tl.fromTo("#{i}i .cm-t b, #{i}i .cm-t span", {{opacity:0, x:80}}, {{opacity:1, x:0, duration:.4, stagger:{min(1.2, d*.25):.2f}, ease:"power3.out"}}, {s+.35:.2f});')
    C.sfx.append(('whoosh', s, .5))
    fade_out(C, i, s, d)

FAM = [('NICOLÁS', MAN, 1.0), ('ALEJANDRA', WOMAN, .97), ('OLGA', WOMAN, .9), ('TATIANA', WOMAN, .88), ('MARÍA', WOMAN, .85), ('ANASTASIA', WOMAN, .8), ('ALEXÉI', BOY, .72)]

def family(C, s, d, events, title=None, top=170):
    """events: ('hl', t, idx) resalta; ('dim', t, label) apaga a todos; ('q', t, idx) '?' sobre idx."""
    cells = ''.join(f'<div class="fm-c" id="FMx{k}"><div class="fm-f" style="height:{int(300*sc)}px">{svg}</div><div class="fm-n">{n}</div><div class="fm-q">?</div></div>' for k, (n, svg, sc) in enumerate(FAM))
    tt = f'<div class="rowtitle">{html.escape(title)}</div>' if title else ''
    i = C.el(f'{tt}<div class="fm"><div class="fm-row">{cells}</div><div class="fm-lab"></div></div>', s, d, 'card', f'top:{top}px')
    C.H[-1] = C.H[-1].replace('id="FMx', f'id="{i}f')
    C.js(f'tl.fromTo("#{i}i .fm-c", {{opacity:0, y:90}}, {{opacity:1, y:0, duration:.45, stagger:.16, ease:"back.out(1.5)"}}, {s+.02:.2f});')
    for ev in events:
        if ev[0] == 'hl':
            t, k = ev[1], ev[2]
            C.js(f'tl.to("#{i}f{k} .fm-f", {{color:"{AMBAR}", scale:1.12, duration:.35, ease:"back.out(2)"}}, {t:.2f}); tl.to("#{i}f{k} .fm-n", {{color:"{AMBAR}", duration:.3}}, {t:.2f});')
            C.sfx.append(('whoosh', t, .4))
        elif ev[0] == 'dim':
            t, lab = ev[1], ev[2]
            C.js(f'tl.to("#{i}i .fm-f", {{color:"#3b2d36", scale:1, duration:.6, stagger:.08}}, {t:.2f}); tl.to("#{i}i .fm-n", {{color:"#7a6a72", duration:.6}}, {t:.2f});')
            C.js(f'tl.set("#{i}i .fm-lab", {{textContent:"{lab}"}}, {t:.2f}); tl.fromTo("#{i}i .fm-lab", {{opacity:0, scale:2.6, rotation:-14}}, {{opacity:1, scale:1, rotation:-6, duration:.2, ease:"power4.in"}}, {t+.4:.2f});')
            C.sfx.append(('boom', t + .4, .5)); C.shakes.append(t + .5)
        elif ev[0] == 'q':
            t, k = ev[1], ev[2]
            C.js(f'tl.to("#{i}f{k} .fm-f", {{color:"{PAPEL}", scale:1.15, duration:.4}}, {t:.2f}); tl.fromTo("#{i}f{k} .fm-q", {{opacity:0, scale:3}}, {{opacity:1, scale:1, duration:.25, ease:"power4.in"}}, {t+.2:.2f});')
            C.js(f'tl.to("#{i}f{k} .fm-f", {{filter:"drop-shadow(0 0 34px rgba(241,230,207,.95))", duration:.5, yoyo:true, repeat:{max(1,int((s+d-t)/0.5)-2)}}}, {t+.3:.2f});')
            C.sfx.append(('boom', t + .2, .35))
    fade_out(C, i, s, d)

# mapa esquemático de Europa (no a escala)
EP = {'BERLÍN': (640, 560), 'SAN PETERSBURGO': (1130, 300), 'MOSCÚ': (1220, 500), 'EKATERIMBURGO': (1620, 440), 'RUSIA': (1380, 360),
      'LONDRES': (330, 520), 'POLONIA': (820, 560), 'HESSE': (540, 640)}

def europe(C, s, d, points, route=None, title=None, pulse=None):
    i = C.uid('eu')
    land = ('<path d="M120 300 Q300 200 560 260 Q760 180 980 200 Q1300 120 1760 180 L1820 760 Q1500 800 1200 760 Q980 820 800 780 Q620 860 420 820 Q260 860 160 760 Q100 600 200 520 Q120 420 120 300Z" fill="rgba(241,230,207,.09)" stroke="rgba(241,230,207,.4)" stroke-width="3"/>'
            '<path d="M240 380 Q300 340 360 380 Q380 460 330 560 Q280 600 250 540 Q220 460 240 380Z" fill="rgba(241,230,207,.12)" stroke="rgba(241,230,207,.45)" stroke-width="3"/>'
            '<path d="M900 300 Q980 340 1060 300" fill="none" stroke="rgba(156,201,224,.35)" stroke-width="10"/>'
            '<path d="M1000 470 Q1120 420 1500 430 Q1640 440 1780 400" fill="none" stroke="rgba(241,230,207,.14)" stroke-width="4" stroke-dasharray="10 10"/>')
    parts = [f'<svg viewBox="0 0 1920 1080" width="1920" height="1080">',
             f'<defs><pattern id="gr{i}" width="80" height="80" patternUnits="userSpaceOnUse"><path d="M80 0H0V80" fill="none" stroke="rgba(241,230,207,.05)" stroke-width="2"/></pattern></defs>',
             f'<rect width="1920" height="1080" fill="url(#gr{i})"/>', land]
    if route:
        pts = [EP[c] for c in route]
        dp = 'M' + ' '.join(f'{"L" if k else ""}{x} {y}' for k, (x, y) in enumerate(pts))
        parts.append(f'<path id="{i}r" d="{dp}" fill="none" stroke="{ROJO}" stroke-width="7" stroke-linecap="round" stroke-dasharray="16 12"/>')
    for k, c in enumerate(points):
        x, y = EP[c]
        col = ROJO if c == pulse else PAPEL
        anchor = 'end' if x > 1450 else 'start'
        tx = x - 34 if anchor == 'end' else x + 34
        parts.append(f'<g id="{i}c{k}"><circle cx="{x}" cy="{y}" r="13" fill="{col}"/><circle class="pl" cx="{x}" cy="{y}" r="30" fill="none" stroke="{col}" stroke-width="4" opacity=".6"/>'
                     f'<text x="{tx}" y="{y+16}" text-anchor="{anchor}" font-family="Oswald" font-weight="700" font-size="50" fill="{col}" stroke="{VERDE}" stroke-width="8" paint-order="stroke">{html.escape(c)}</text></g>')
    parts.append('</svg>')
    t = f'<div class="maptitle">{html.escape(title)}</div>' if title else ''
    C.H.append(f'<div id="{i}" class="clip mapbox" data-start="{s:.2f}" data-duration="{d:.2f}"><div id="{i}i" class="inner">{"".join(parts)}{t}<div class="mapnote">ESQUEMA · NO A ESCALA</div></div></div>\n')
    C.js(f'tl.fromTo("#{i}i", {{opacity:0, scale:1.06}}, {{opacity:1, scale:1, duration:.5}}, {s+.02:.2f});')
    for k in range(len(points)):
        C.js(f'tl.fromTo("#{i}c{k}", {{opacity:0, scale:0, transformOrigin:"50% 50%"}}, {{opacity:1, scale:1, duration:.35, ease:"back.out(2)"}}, {s+.3+k*.35:.2f});')
    C.js(f'tl.fromTo("#{i}i .pl", {{scale:.6, transformOrigin:"50% 50%"}}, {{scale:1.4, opacity:0, duration:1.1, repeat:{max(1,int(d/1.1)-1)}, ease:"power1.out"}}, {s+.6:.2f});')
    if route:
        C.js(f'(()=>{{const p=document.getElementById("{i}r"); const L=p.getTotalLength(); p.style.strokeDasharray=L; tl.fromTo(p, {{strokeDashoffset:L}}, {{strokeDashoffset:0, duration:{min(2.0, d*.4):.2f}, ease:"power1.inOut"}}, {s+.5:.2f}); tl.set(p, {{strokeDasharray:"16 12"}}, {s+.5+min(2.0, d*.4):.2f});}})();')
    C.sfx.append(('whoosh', s, .5))
    C.js(f'tl.to("#{i}i", {{opacity:0, duration:.3}}, {s+d-.32:.2f});')

SHIP = ('<g class="shp"><path d="M-70 0 L70 0 L56 22 L-58 22Z" fill="#1c1418" stroke="#f1e6cf" stroke-width="3"/><rect x="-46" y="-14" width="92" height="14" fill="#f1e6cf"/>'
        '<rect x="-34" y="-36" width="14" height="22" fill="#c8283a"/><rect x="-8" y="-36" width="14" height="22" fill="#c8283a"/><rect x="18" y="-36" width="14" height="22" fill="#c8283a"/></g>')

def atlantic(C, s, d, title, a='EUROPA', b='NUEVA YORK', reverse=False):
    i = C.uid('at')
    path = 'M1500 460 Q960 200 420 460' if not reverse else 'M420 460 Q960 200 1500 460'
    svg = (f'<svg viewBox="0 0 1920 1080" width="1920" height="1080">'
           f'<path d="M0 160 Q200 220 260 420 Q300 640 180 900 L0 900Z" fill="rgba(241,230,207,.12)" stroke="rgba(241,230,207,.45)" stroke-width="3"/>'
           f'<path d="M1920 140 Q1700 200 1640 380 Q1600 560 1700 860 L1920 880Z" fill="rgba(241,230,207,.12)" stroke="rgba(241,230,207,.45)" stroke-width="3"/>'
           + ''.join(f'<path class="aw" d="M380 {560+k*70} q60 -14 120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0" fill="none" stroke="rgba(156,201,224,.22)" stroke-width="3"/>' for k in range(4)) +
           f'<path id="{i}r" d="{path}" fill="none" stroke="{AMBAR}" stroke-width="7" stroke-dasharray="18 14" stroke-linecap="round"/>'
           f'<g><circle cx="1500" cy="460" r="15" fill="{ROJO}"/><text x="1530" y="400" text-anchor="start" font-family="Oswald" font-weight="700" font-size="54" fill="{PAPEL}" stroke="{VERDE}" stroke-width="8" paint-order="stroke">{html.escape(a)}</text></g>'
           f'<g><circle cx="420" cy="460" r="15" fill="{OKV}"/><text x="390" y="400" text-anchor="end" font-family="Oswald" font-weight="700" font-size="54" fill="{PAPEL}" stroke="{VERDE}" stroke-width="8" paint-order="stroke">{html.escape(b)}</text></g>'
           f'<g id="{i}s" transform="translate(1500 440)">{SHIP}</g></svg>')
    C.H.append(f'<div id="{i}" class="clip mapbox" data-start="{s:.2f}" data-duration="{d:.2f}"><div id="{i}i" class="inner">{svg}<div class="maptitle">{html.escape(title)}</div><div class="mapnote">ESQUEMA · NO A ESCALA</div></div></div>\n')
    C.js(f'tl.fromTo("#{i}i", {{opacity:0}}, {{opacity:1, duration:.4}}, {s+.02:.2f});')
    C.js(f'tl.to("#{i}i .aw", {{x:-120, duration:2.2, repeat:{max(1,int(d/2.2))}, ease:"none"}}, {s:.2f});')
    dur = max(2.0, d - 1.4)
    C.js(f'(()=>{{const p=document.getElementById("{i}r"); const g=document.getElementById("{i}s"); const L=p.getTotalLength(); const o={{v:0}}; '
         f'tl.to(o, {{v:1, duration:{dur:.2f}, ease:"sine.inOut", onUpdate:()=>{{const q=p.getPointAtLength(o.v*L); g.setAttribute("transform","translate("+q.x+" "+(q.y-20)+") scale({-1 if not reverse else 1},1)");}}}}, {s+.4:.2f});}})();')
    C.sfx.append(('whoosh', s, .5))
    C.js(f'tl.to("#{i}i", {{opacity:0, duration:.3}}, {s+d-.32:.2f});')

def tags(C, s, d, names, times, top=230, title=None):
    cells = ''.join(f'<div class="tg"><i></i><span>{html.escape(n)}</span></div>' + ('<div class="tg-a">→</div>' if k < len(names) - 1 else '') for k, n in enumerate(names))
    tt = f'<div class="rowtitle">{html.escape(title)}</div>' if title else ''
    i = C.el(f'{tt}<div class="tgs">{cells}</div>', s, d, 'card', f'top:{top}px')
    C.js(f'tl.set("#{i}i .tg, #{i}i .tg-a", {{opacity:0}}, {s:.2f});')
    for k, t in enumerate(times):
        C.js(f'tl.fromTo("#{i}i .tg:nth-of-type({k+1})", {{opacity:0, y:-160, rotation:-18}}, {{opacity:1, y:0, rotation:(k%2?3:-3), duration:.6, ease:"bounce.out"}}, {t:.2f});'.replace('(k%2?3:-3)', '3' if k % 2 else '-3'))
        if k: C.js(f'tl.fromTo("#{i}i .tg-a:nth-of-type({k})", {{opacity:0, x:-30}}, {{opacity:1, x:0, duration:.3}}, {t-.2:.2f});')
        C.sfx.append(('whoosh', t, .4))
    fade_out(C, i, s, d)

def compare(C, s, d, left, right, mid_events, top=140):
    """left/right: (nombre, [lineas]); mid_events: lista (t, simbolo, color)."""
    def card(t, col):
        nm, lines = t[0], t[1]
        ic = t[2] if len(t) > 2 else WOMAN
        ls = ''.join(f'<small>{html.escape(x)}</small>' for x in lines)
        return f'<div class="cp-c"><div class="cp-f" style="color:{col}">{ic}</div><b>{html.escape(nm)}</b>{ls}</div>'
    inner = f'<div class="cp">{card(left, AMBAR)}<div class="cp-m"></div>{card(right, PAPEL)}</div>'
    i = C.el(inner, s, d, 'card', f'top:{top}px')
    C.js(f'tl.fromTo("#{i}i .cp-c:first-child", {{opacity:0, x:-500}}, {{opacity:1, x:0, duration:.5, ease:"power3.out"}}, {s+.02:.2f});')
    C.js(f'tl.fromTo("#{i}i .cp-c:last-child", {{opacity:0, x:500}}, {{opacity:1, x:0, duration:.5, ease:"power3.out"}}, {s+.6:.2f});')
    for t, sym, col in mid_events:
        C.js(f'tl.set("#{i}i .cp-m", {{textContent:"{sym}", color:"{col}"}}, {t:.2f}); tl.fromTo("#{i}i .cp-m", {{opacity:0, scale:3}}, {{opacity:1, scale:1, duration:.25, ease:"power4.in"}}, {t:.2f});')
        C.sfx.append(('boom', t + .1, .4))
    C.sfx.append(('whoosh', s, .5))
    fade_out(C, i, s, d)

def blast(C, s, d, l1, l2):
    rays = ''.join(f'<path d="M150 150 L{150+140*math.cos(a/180*math.pi):.0f} {150+140*math.sin(a/180*math.pi):.0f}" stroke="{["#ffb534","#c8283a","#f1e6cf"][k%3]}" stroke-width="{14 if k%2 else 8}" stroke-linecap="round"/>' for k, a in enumerate(range(0, 360, 24)))
    fac = ('<g fill="#0b070d"><rect x="20" y="210" width="260" height="70"/><path d="M20 210 l40 -30 v30 l40 -30 v30 l40 -30 v30 l40 -30 v30z"/><rect x="220" y="140" width="22" height="70"/></g>')
    inner = (f'<div class="bl-w"><svg viewBox="0 0 300 300" width="420"><g class="rays">{rays}</g><circle class="core" cx="150" cy="150" r="46" fill="#ffd27a"/>{fac}</svg>'
             f'<div class="bl-t"><b>{html.escape(l1)}</b><span>{html.escape(l2)}</span></div></div>')
    i = C.el(inner, s, d, 'card', 'top:220px')
    C.js(f'tl.fromTo("#{i}i .rays, #{i}i .core", {{scale:0, transformOrigin:"150px 150px"}}, {{scale:1, duration:.35, ease:"back.out(3)"}}, {s+.2:.2f});')
    C.js(f'tl.to("#{i}i .rays", {{rotation:30, scale:1.1, duration:1.2, yoyo:true, repeat:{max(1,int(d/1.2)-1)}, transformOrigin:"150px 150px", ease:"sine.inOut"}}, {s+.6:.2f});')
    C.js(f'tl.fromTo("#{i}i .bl-t b, #{i}i .bl-t span", {{opacity:0, x:60}}, {{opacity:1, x:0, duration:.35, stagger:.4}}, {s+.4:.2f});')
    fl = C.uid('bf')
    C.H.append(f'<div id="{fl}" class="clip flash" data-start="{s+.15:.2f}" data-duration=".6"></div>\n')
    C.js(f'tl.fromTo("#{fl}", {{opacity:0}}, {{opacity:.8, duration:.05}}, {s+.18:.2f}); tl.to("#{fl}", {{opacity:0, duration:.45}}, {s+.24:.2f});')
    C.sfx.append(('boom', s + .2, .6)); C.shakes.append(s + .25)
    fade_out(C, i, s, d)

def year_match(C, s, d, a_lab, b_lab, year, t2):
    inner = (f'<div class="ym"><div class="ym-c"><small>{html.escape(a_lab)}</small><b>{year}</b></div>'
             f'<div class="ym-c ym-r"><small>{html.escape(b_lab)}</small><b>{year}</b></div></div>')
    i = C.el(inner, s, d, 'card', 'top:240px')
    C.js(f'tl.fromTo("#{i}i .ym-c:first-child", {{opacity:0, y:120}}, {{opacity:1, y:0, duration:.45, ease:"power3.out"}}, {s+.02:.2f});')
    C.js(f'tl.fromTo("#{i}i .ym-r", {{opacity:0, y:120}}, {{opacity:1, y:0, duration:.45, ease:"power3.out"}}, {t2:.2f});')
    C.js(f'tl.to("#{i}i .ym-c b", {{color:"{ROJO}", scale:1.12, duration:.3, yoyo:true, repeat:3}}, {t2+.5:.2f});')
    C.sfx.append(('whoosh', s, .5)); C.sfx.append(('boom', t2 + .5, .4))
    fade_out(C, i, s, d)

def court_bar(C, s, d, y0, y1, label, top=230):
    inner = (f'<div class="cb"><div class="cb-y">{y0}</div><div class="cb-bar"><div class="cb-fill"></div><div class="cb-g">{SVI["mazo"]}</div></div>'
             f'<div class="cb-l"><span>{y0}</span><span>{html.escape(label)}</span><span>{y1}</span></div></div>')
    i = C.el(inner, s, d, 'card', f'top:{top}px')
    C.js(f'tl.fromTo("#{i}i", {{opacity:0, y:60}}, {{opacity:1, y:0, duration:.4}}, {s+.02:.2f});')
    span = max(1.5, d - 2.0)
    C.js(f'tl.fromTo("#{i}i .cb-fill", {{scaleX:0, transformOrigin:"0% 50%"}}, {{scaleX:1, duration:{span:.2f}, ease:"none"}}, {s+.4:.2f});')
    C.js(f'(()=>{{const o={{v:{y0}}}; tl.to(o, {{v:{y1}, duration:{span:.2f}, ease:"none", onUpdate:()=>{{document.querySelector("#{i}i .cb-y").textContent=Math.round(o.v)}}}}, {s+.4:.2f});}})();')
    C.js(f'tl.fromTo("#{i}i .cb-g", {{rotation:0}}, {{rotation:-35, duration:.25, yoyo:true, repeat:{max(1,int(span/0.5))}, transformOrigin:"80% 80%", ease:"power2.in"}}, {s+.4:.2f});')
    C.sfx.append(('whoosh', s, .5)); C.sfx.append(('boom', s + .4 + span, .4))
    fade_out(C, i, s, d)

def film(C, s, d, title, sub):
    frames = ''.join(f'<div class="fs-f">{CROWN.format(w=150)}</div>' for _ in range(10))
    inner = (f'<div class="fs"><div class="fs-strip"><div class="fs-run">{frames}</div></div>'
             f'<div class="fs-t">{html.escape(title)}</div><div class="fs-s"><span class="fs-st">★</span> {html.escape(sub)}</div></div>')
    i = C.el(inner, s, d, 'card', 'top:150px')
    C.js(f'tl.fromTo("#{i}i", {{opacity:0}}, {{opacity:1, duration:.3}}, {s+.02:.2f});')
    C.js(f'tl.fromTo("#{i}i .fs-run", {{x:0}}, {{x:-1300, duration:{d:.2f}, ease:"none"}}, {s:.2f});')
    C.js(f'tl.fromTo("#{i}i .fs-t", {{opacity:0, scale:1.6}}, {{opacity:1, scale:1, duration:.4, ease:"power3.out"}}, {s+.4:.2f});')
    C.js(f'tl.fromTo("#{i}i .fs-s", {{opacity:0, y:40}}, {{opacity:1, y:0, duration:.4}}, {s+min(d*.45, 3.0):.2f}); tl.to("#{i}i .fs-st", {{rotation:360, duration:1.2, repeat:{max(1,int(d/1.2))}, ease:"none"}}, {s+1:.2f});')
    C.sfx.append(('whoosh', s, .5))
    fade_out(C, i, s, d)

CAT = ('<svg viewBox="0 0 100 100"><path d="M26 92 Q22 56 40 46 L36 18 L50 34 Q56 32 62 34 L76 18 L72 46 Q90 56 84 92Z" fill="currentColor"/>'
       '<path d="M84 86 Q100 70 92 52" stroke="currentColor" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="48" cy="52" r="3.5" fill="#d9b45a"/><circle cx="64" cy="52" r="3.5" fill="#d9b45a"/></svg>')

def cats(C, s, d, n, label, sub):
    cells = ''.join(f'<i>{CAT}</i>' for _ in range(n))
    inner = f'<div class="ct"><div class="ct-g">{cells}</div><div class="ct-l">{html.escape(label)}</div><div class="ct-s">{html.escape(sub)}</div></div>'
    i = C.el(inner, s, d, 'card', 'top:180px')
    st = min(.09, (d - 2) / n)
    C.js(f'tl.fromTo("#{i}i .ct-g i", {{opacity:0, scale:.2, y:30}}, {{opacity:1, scale:1, y:0, duration:.25, stagger:{st:.3f}, ease:"back.out(2)"}}, {s+.1:.2f});')
    C.js(f'tl.fromTo("#{i}i .ct-l, #{i}i .ct-s", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.4, stagger:.3}}, {s+.3+n*st:.2f});')
    C.sfx.append(('whoosh', s, .5))
    fade_out(C, i, s, d)

def sample(C, s, d, lines, top=150, frozen=True):
    flakes = ''.join(f'<text class="fk" x="{x}" y="{y}" font-size="{z}" fill="#cfe8f5">❄</text>' for x, y, z in [(40,70,46),(330,60,38),(60,330,36),(340,320,50),(190,30,30)])
    jar = (f'<svg viewBox="0 0 400 400" width="430"><rect x="80" y="70" width="240" height="290" rx="26" fill="rgba(156,201,224,.18)" stroke="#9cc9e0" stroke-width="8"/>'
           f'<rect x="70" y="50" width="260" height="40" rx="10" fill="#7a8a96"/><rect x="130" y="190" width="140" height="110" rx="12" fill="#efe2c4" stroke="#b9a47a" stroke-width="4"/>'
           f'<path d="M160 250 q20 -40 50 -10 q30 20 40 -6 q10 30 -20 40 q-40 14 -70 -24z" fill="#c98a8a" opacity=".85"/>{flakes if frozen else ""}</svg>')
    ls = ''.join(f'<div class="sm-r">{html.escape(x)}</div>' for x in lines)
    inner = f'<div class="sm">{jar}<div class="sm-tag"><div class="sm-h">MUESTRA DE TEJIDO</div>{ls}</div></div>'
    i = C.el(inner, s, d, 'card', f'top:{top}px')
    C.js(f'tl.fromTo("#{i}i svg", {{opacity:0, y:-260}}, {{opacity:1, y:0, duration:.7, ease:"bounce.out"}}, {s+.02:.2f});')
    C.js(f'tl.fromTo("#{i}i .sm-tag", {{opacity:0, rotation:12, x:120}}, {{opacity:1, rotation:-3, x:0, duration:.5, ease:"back.out(1.6)"}}, {s+.6:.2f});')
    C.js(f'tl.fromTo("#{i}i .sm-r", {{opacity:0}}, {{opacity:1, duration:.25, stagger:.35}}, {s+1.0:.2f});')
    if frozen: C.js(f'tl.to("#{i}i .fk", {{rotation:180, opacity:.4, duration:2, yoyo:true, repeat:{max(1,int(d/2))}, transformOrigin:"50% 50%"}}, {s+.6:.2f});')
    C.sfx.append(('whoosh', s, .5))
    fade_out(C, i, s, d)

def bands(seed, n=11):
    import random
    r = random.Random(seed)
    return [(r.randint(0, 3), r.choice([14, 20, 28])) for _ in range(n)]

def dna(C, s, d, left, right, match, t_verdict, top=120):
    bl = bands(7); br = bl if match else bands(31)
    def col(bs, x0):
        return ''.join(f'<rect x="{x0 + 10 + lane*0}" y="{40 + k*42}" width="150" height="{h}" rx="3" fill="#9cc9e0" opacity="{.55 + .15*lane:.2f}"/>' for k, (lane, h) in enumerate(bs))
    svg = (f'<svg viewBox="0 0 520 520" width="560"><rect x="20" y="20" width="200" height="480" rx="10" fill="rgba(12,8,14,.85)" stroke="#f1e6cf" stroke-width="4"/>'
           f'<rect x="300" y="20" width="200" height="480" rx="10" fill="rgba(12,8,14,.85)" stroke="#f1e6cf" stroke-width="4"/>'
           f'{col(bl, 35)}{col(br, 315)}<rect class="scan" x="20" y="30" width="480" height="8" fill="{AMBAR}" opacity=".9"/></svg>')
    good = match
    verdict = ('<div class="dn-v" style="color:%s;border-color:%s">%s</div>' % ((OKV, OKV, '✓ COINCIDE') if good else (ROJO, ROJO, '✕ NO COINCIDE')))
    inner = (f'<div class="dn"><div class="dn-l">{html.escape(left)}</div>{svg}<div class="dn-l">{html.escape(right)}</div></div>'
             f'<div class="dn-note">ILUSTRACIÓN</div>{verdict}')
    i = C.el(inner, s, d, 'card', f'top:{top}px')
    C.js(f'tl.fromTo("#{i}i .dn", {{opacity:0, scale:.85}}, {{opacity:1, scale:1, duration:.45, ease:"power3.out"}}, {s+.02:.2f});')
    C.js(f'tl.fromTo("#{i}i .scan", {{y:0}}, {{y:460, duration:{max(.8, t_verdict - s - .5):.2f}, ease:"sine.inOut"}}, {s+.4:.2f});')
    C.js(f'tl.fromTo("#{i}i .dn-v", {{opacity:0, scale:3, rotation:-20}}, {{opacity:1, scale:1, rotation:-6, duration:.22, ease:"power4.in"}}, {t_verdict:.2f});')
    C.sfx.append(('whoosh', s, .5)); C.sfx.append(('boom', t_verdict + .15, .55)); C.shakes.append(t_verdict + .2)
    fade_out(C, i, s, d)

def graves(C, s, d, labels, filled, events, title, top=160):
    """labels: 7 textos; filled: set de índices llenos al inicio; events: (t, idx) que se llenan."""
    cells = ''.join(f'<div class="gv-c {"on" if k in filled else ""}" id="GVx{k}"><div class="gv-b"><span>{"✓" if k in filled else "?"}</span></div><div class="gv-n">{html.escape(n)}</div></div>' for k, n in enumerate(labels))
    i = C.el(f'<div class="rowtitle">{html.escape(title)}</div><div class="gv">{cells}</div>', s, d, 'card', f'top:{top}px')
    C.H[-1] = C.H[-1].replace('id="GVx', f'id="{i}g')
    C.js(f'tl.fromTo("#{i}i .gv-c", {{opacity:0, y:-80}}, {{opacity:1, y:0, duration:.35, stagger:.14, ease:"back.out(1.6)"}}, {s+.02:.2f});')
    C.js(f'tl.to("#{i}i .gv-c:not(.on) .gv-b", {{borderColor:"{ROJO}", duration:.35, yoyo:true, repeat:{max(1,int(d/0.35)-4)}}}, {s+1.2:.2f});')
    for t, k in events:
        C.js(f'tl.set("#{i}g{k} .gv-b span", {{textContent:"✓"}}, {t:.2f}); tl.set("#{i}g{k}", {{attr:{{class:"gv-c on"}}}}, {t:.2f}); tl.fromTo("#{i}g{k} .gv-b", {{scale:1.6}}, {{scale:1, duration:.3, ease:"power4.in"}}, {t:.2f});')
        C.sfx.append(('boom', t, .35))
    fade_out(C, i, s, d)

def link(C, s, d, a, b, mid, verdict_t, verdict='✓ COINCIDE'):
    inner = (f'<div class="lk"><div class="lk-c">{html.escape(a)}</div><div class="lk-m"><svg viewBox="0 0 300 80" width="300"><path class="lk-p" d="M10 40 C60 0 90 80 150 40 C210 0 240 80 290 40" fill="none" stroke="{HIELO}" stroke-width="8"/></svg><small>{html.escape(mid)}</small></div>'
             f'<div class="lk-c">{html.escape(b)}</div></div><div class="lk-v">{html.escape(verdict)}</div>')
    i = C.el(inner, s, d, 'card', 'top:260px')
    C.js(f'tl.fromTo("#{i}i .lk-c", {{opacity:0, y:60}}, {{opacity:1, y:0, duration:.4, stagger:.5}}, {s+.02:.2f});')
    C.js(f'(()=>{{const p=document.querySelector("#{i}i .lk-p"); const L=p.getTotalLength(); p.style.strokeDasharray=L; tl.fromTo(p, {{strokeDashoffset:L}}, {{strokeDashoffset:0, duration:1.0}}, {s+.6:.2f});}})();')
    C.js(f'tl.fromTo("#{i}i .lk-m small", {{opacity:0}}, {{opacity:1, duration:.3}}, {s+1.2:.2f});')
    C.js(f'tl.fromTo("#{i}i .lk-v", {{opacity:0, scale:3}}, {{opacity:1, scale:1, duration:.22, ease:"power4.in"}}, {verdict_t:.2f});')
    C.sfx.append(('whoosh', s, .5)); C.sfx.append(('boom', verdict_t + .1, .4))
    fade_out(C, i, s, d)

def pills(C, s, d, items, top=300):
    """items: (texto, color, t)"""
    cells = ''.join(f'<div class="pl-c" style="background:{c}">{html.escape(t)}</div>' for t, c, _ in items)
    i = C.el(f'<div class="pls">{cells}</div>', s, d, 'card', f'top:{top}px')
    for k, (_, _, t) in enumerate(items):
        C.js(f'tl.fromTo("#{i}i .pl-c:nth-of-type({k+1})", {{opacity:0, scale:.4, rotation:{-8 if k%2==0 else 8}}}, {{opacity:1, scale:1, rotation:{-3 if k%2==0 else 3}, duration:.4, ease:"back.out(2)"}}, {t:.2f});')
        C.sfx.append(('whoosh', t, .35))
    fade_out(C, i, s, d)

def cameo_pair(C, s, d, a, b, t2):
    inner = (f'<div class="cpair"><div class="cpair-c"><div class="cm-f" style="color:{AMBAR}">{WOMAN}</div><b>{html.escape(a)}</b></div>'
             f'<div class="cpair-o">O</div><div class="cpair-c"><div class="cm-f" style="color:{HIELO}">{WOMAN}</div><b>{html.escape(b)}</b></div></div>')
    dm = C.uid('dm')
    C.H.append(f'<div id="{dm}" class="clip dimcard" data-start="{s:.2f}" data-duration="{d:.2f}"></div>\n')
    C.js(f'tl.fromTo("#{dm}", {{opacity:0}}, {{opacity:1, duration:.3}}, {s:.2f}); tl.to("#{dm}", {{opacity:0, duration:.3}}, {s+d-.3:.2f});')
    i = C.el(inner, s, d, 'card', 'top:150px')
    C.js(f'tl.fromTo("#{i}i .cpair-c:first-child", {{opacity:0, x:-400}}, {{opacity:1, x:0, duration:.5, ease:"power3.out"}}, {s+.02:.2f});')
    C.js(f'tl.fromTo("#{i}i .cpair-o", {{opacity:0, scale:3}}, {{opacity:1, scale:1, duration:.3}}, {t2-.3:.2f});')
    C.js(f'tl.fromTo("#{i}i .cpair-c:last-child", {{opacity:0, x:400}}, {{opacity:1, x:0, duration:.5, ease:"power3.out"}}, {t2:.2f});')
    C.js(f'tl.to("#{i}i .cpair-c:first-child", {{y:-14, duration:.8, yoyo:true, repeat:{max(1,int(d/0.8)-2)}, ease:"sine.inOut"}}, {s+.6:.2f});')
    C.js(f'tl.to("#{i}i .cpair-c:last-child", {{y:14, duration:.8, yoyo:true, repeat:{max(1,int((s+d-t2)/0.8)-2)}, ease:"sine.inOut"}}, {t2+.6:.2f});')
    C.sfx.append(('whoosh', s, .5)); C.sfx.append(('whoosh', t2, .5))
    fade_out(C, i, s, d)

def skyline_ny(C, s, d, title):
    bld = ''.join(f'<rect x="{x}" y="{1000-h}" width="{w}" height="{h}" fill="#0b070d"/>' for x, w, h in [(80,120,300),(220,90,420),(330,140,360),(490,80,520),(590,150,330),(760,110,600),(890,90,450),(1000,160,380),(1180,100,560),(1300,130,400),(1450,90,480),(1560,150,340),(1730,120,420)])
    lights = ''.join(f'<rect class="lt" x="{x}" y="{y}" width="10" height="14" fill="#f2c46b"/>' for x, y in [(250,640),(270,700),(510,560),(530,620),(790,480),(820,560),(800,640),(1210,520),(1230,600),(1480,600),(1030,700),(620,720),(1330,680)])
    svg = (f'<svg viewBox="0 0 1920 1080" width="1920" height="1080"><defs><linearGradient id="nyg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a1020"/><stop offset="1" stop-color="#4a2a3a"/></linearGradient></defs>'
           f'<rect width="1920" height="1080" fill="url(#nyg)"/>{bld}{lights}<rect y="1000" width="1920" height="80" fill="#0c1420"/></svg>')
    i = C.uid('ny')
    C.H.append(f'<div id="{i}" class="clip mapbox" style="background:none" data-start="{s:.2f}" data-duration="{d:.2f}"><div id="{i}i" class="inner">{svg}<div class="maptitle">{html.escape(title)}</div></div></div>\n')
    C.js(f'tl.fromTo("#{i}i", {{opacity:0, scale:1.1}}, {{opacity:1, scale:1, duration:1.0}}, {s+.02:.2f});')
    C.js(f'tl.fromTo("#{i}i .lt", {{opacity:0}}, {{opacity:1, duration:.2, stagger:.15}}, {s+.6:.2f});')
    C.sfx.append(('whoosh', s, .5))
    C.js(f'tl.to("#{i}i", {{opacity:0, duration:.3}}, {s+d-.32:.2f});')


HELIX = '<svg viewBox="0 0 100 100">' + ''.join(f'<line x1="{30+20*math.sin(k*.7):.0f}" y1="{8+k*7}" x2="{70-20*math.sin(k*.7):.0f}" y2="{8+k*7}" stroke="#9cc9e0" stroke-width="4"/><circle cx="{30+20*math.sin(k*.7):.0f}" cy="{8+k*7}" r="4" fill="#d9b45a"/><circle cx="{70-20*math.sin(k*.7):.0f}" cy="{8+k*7}" r="4" fill="#f1e6cf"/>' for k in range(13)) + '</svg>'

def chapter_events(C):
    a = C.at; e = C.end_of
    cid = C.cid
    if cid == 'c1':
        C.cuts = [('10577610', 0), ('19229826', a('La sacaron')), ('5674557', a('Y en poco')), ('15100272', a('del último zar')), ('30117908', a('Hubo un')), ('41247942', a('Pero mientras')), ('34891378', a('Y lo más loco'))]
        hook_title(C, 0.0, a('La sacaron') - .05, 'JURÓ QUE ERA', 'UNA PRINCESA RUSA')
        C.flash.append(0.0)
        stamp_on(C, a('durante más'), a('La sacaron') - a('durante más'), '+60 AÑOS', 705, rot=-6, size=100)
        canal(C, a('La sacaron'), a('Y en poco') - a('La sacaron'), 'UN CANAL DE BERLÍN')
        big_text(C, a('Y en poco'), a('si era la hija') - a('Y en poco'), [('EUROPA', PAPEL), ('Y ESTADOS UNIDOS', AMBAR)], size=140, top=260)
        cameo(C, a('si era la hija'), a('Hubo un') - a('si era la hija'), '¿LA HIJA', 'DEL ÚLTIMO ZAR?')
        icon_row(C, a('Hubo un'), a('Pero mientras') - a('Hubo un'), [(SVI['lupa'], 'UN DETECTIVE'), (SVI['mazo'], 'JUICIOS'), (SVI['libro'], 'LIBROS'), (SVI['cine'], 'HOLLYWOOD')], top=260)
        big_text(C, a('Pero mientras'), a('quién era') - a('Pero mientras'), [('UNA PREGUNTA', PAPEL), ('SIN RESPUESTA', AMBAR)], size=150, top=270)
        cameo(C, a('quién era'), a('Y lo más loco') - a('quién era'), '¿QUIÉN ERA', 'LA MUJER DEL CANAL?', color=HIELO)
        big_text(C, a('Y lo más loco'), a('Lo más loco es') - a('Y lo más loco'), [('Y LO MÁS LOCO', PAPEL), ('NO ES ESO…', AMBAR)], size=150, top=270)
        big_text(C, a('Lo más loco es'), C.DUR - a('Lo más loco es'), [('¿DÓNDE ESTABA', PAPEL), ('GUARDADA LA RESPUESTA?', AMBAR)], size=118, top=270)
        C.shakes.append(a('Lo más loco es') + .2)
        C.keys |= {'princesa', 'rusa', 'sesenta', 'canal', 'Berlín', 'zar', 'Hollywood.', 'canal?', 'respuesta.', 'guardada'}
    elif cid == 'c2':
        C.cuts = [('10370512', 0), ('10370518', a('El último')), ('36883800', a('Tenía una esposa')), ('11106236', a('Pero en mil')), ('36253291', a('Pasaron más')), ('13684902', a('Y en julio')), ('11515016', a('Los cuerpos')), ('11566754', a('Sin tumbas'))]
        europe(C, a('hay que viajar'), a('los zares') - a('hay que viajar'), ['SAN PETERSBURGO', 'MOSCÚ'], title='RUSIA', pulse='SAN PETERSBURGO')
        big_text(C, a('los zares'), a('El último') - a('los zares'), [('LA FAMILIA', PAPEL), ('ROMANOV', AMBAR)], size=180, top=250)
        big_text(C, a('El último'), a('Tenía una esposa') - a('El último'), [('NICOLÁS II', AMBAR), ('EL ÚLTIMO ZAR', PAPEL)], size=160, top=260)
        family(C, a('Tenía una esposa'), a('Pero en mil') - a('Tenía una esposa'), [('hl', a('Anastasia era'), 5)], title='LA FAMILIA DEL ZAR', top=150)
        date_card(C, a('Pero en mil'), a('Pasaron más') - a('Pero en mil'), 'RUSIA · REVOLUCIÓN', '1917')
        stamp_on(C, a('quedó prisionera'), a('Pasaron más') - a('quedó prisionera'), 'PRISIONEROS', 380)
        big_text(C, a('Pasaron más'), a('Y en julio') - a('Pasaron más'), [('MÁS DE UN AÑO', AMBAR), ('ENCERRADOS', PAPEL)], size=150, top=270)
        europe(C, a('Y en julio'), a('Los fusilaron') - a('Y en julio'), ['SAN PETERSBURGO', 'EKATERIMBURGO'], route=['SAN PETERSBURGO', 'EKATERIMBURGO'], title='JULIO 1918 · EKATERIMBURGO', pulse='EKATERIMBURGO')
        family(C, a('Los fusilaron'), a('Los cuerpos') - a('Los fusilaron'), [('dim', a('Los fusilaron') + .6, 'JULIO 1918'), ('hl', a('Anastasia tenía'), 5)], top=150)
        big_text(C, a('Los cuerpos'), a('Sin tumbas') - a('Los cuerpos'), [('¿Y LOS', PAPEL), ('CUERPOS?', AMBAR)], size=180, top=250, sub='nadie supo dónde estaban')
        family(C, a('Sin tumbas'), a('Y menos de dos') - a('Sin tumbas'), [('dim', a('Sin tumbas') + .1, 'EL RUMOR'), ('q', a('Que la pequeña'), 5)], top=150)
        canal(C, a('Y menos de dos'), C.DUR - a('Y menos de dos'), 'BERLÍN · 1920')
        C.keys |= {'Rusia.', 'Romanov.', 'Segundo.', 'Anastasia,', 'Alexéi.', 'revolución.', 'prisionera.', 'Ekaterimburgo,', 'todos.', 'diecisiete', 'sobrevivido.', 'escapado.', 'canal.'}
    elif cid == 'c3':
        C.cuts = [('11287848', 0), ('39060169', a('La sacaron del agua')), ('12251734', a('La llevaron')), ('13183772', a('Tenía cicatrices')), ('12160811', a('Hasta que una')), ('5114836', a('En mil novecientos veintidós')), ('12160814', a('Ahora solo'))]
        date_card(C, C.OFF + .1, a('Una mujer joven') - C.OFF - .1 + 1.5, 'BERLÍN', 'FEBRERO 1920')
        canal(C, a('Una mujer joven') + 1.5, a('Pero cuando') - a('Una mujer joven') - 1.5, 'CANAL LANDWEHR · BERLÍN')
        big_text(C, a('Pero cuando'), a('No llevaba') - a('Pero cuando'), [('¿SU NOMBRE?', AMBAR), ('NO QUISO DECIRLO', PAPEL)], size=150, top=260)
        icon_row(C, a('No llevaba'), a('La llevaron') - a('No llevaba'), [(SVI['x'], 'SIN DOCUMENTOS'), (SVI['x'], 'SIN ORIGEN'), (SVI['x'], 'SIN NOMBRE')], top=280)
        paper(C, a('La llevaron'), a('Tenía cicatrices') - a('La llevaron'), 'ASILO DALLDORF · BERLÍN',
              'NOMBRE: <b>?????</b><br>DOCUMENTOS: <b>NINGUNO</b><br>ANOTADA COMO:<br><b>FRÄULEIN UNBEKANNT</b>', top=130, w=1100)
        stamp_on(C, a('Señorita Desconocida.'), a('Tenía cicatrices') - a('Señorita Desconocida.'), 'DESCONOCIDA', 640, size=105)
        big_text(C, a('Tenía cicatrices'), a('Y pasó casi') - a('Tenía cicatrices'), [('CICATRICES', ROJO), ('EN LA CABEZA Y EL CUERPO', PAPEL)], size=130, top=270)
        counter(C, a('Y pasó casi'), a('Hasta que una') - a('Y pasó casi'), 2, 'AÑOS ENCERRADA (CASI)', top=200)
        cameo(C, a('Hasta que una'), a('En mil novecientos veintidós') - a('Hasta que una'), '¿UNA PRINCESA', 'RUSA?')
        hook_title(C, a('En mil novecientos veintidós'), a('y que había') - a('En mil novecientos veintidós'), '1922 · (RESUMEN)', '«SOY ANASTASIA»')
        family(C, a('y que había'), a('Ahora solo') - a('y que había'), [('dim', a('y que había') + .1, 'LA MATANZA'), ('q', a('y que había') + 1.0, 5)], top=150)
        big_text(C, a('Ahora solo'), C.DUR - a('Ahora solo'), [('¿LA RECONOCERÍA', PAPEL), ('SU FAMILIA?', AMBAR)], size=140, top=270)
        C.keys |= {'Berlín.', 'vida.', 'nombre,', 'decirlo.', 'documentos.', 'Dalldorf.', 'Unbekannt.', 'Desconocida.', 'cicatrices', 'rusa.', 'Anastasia,', 'reconociera.'}
    elif cid == 'c4':
        C.cuts = [('36174160', 0), ('4076130', a('Un barón')), ('7546430', a('Y entonces llegaron')), ('9388054', a('Y en mil novecientos veintisiete')), ('6549976', a('El detective volvió')), ('11887093', a('En mil novecientos dieciséis')), ('30117913', a('Y a comienzos')), ('5121701', a('Parecía el final'))]
        big_text(C, C.OFF + .05, a('Un barón') - C.OFF - .05, [('RUSOS EXILIADOS', AMBAR), ('EN BERLÍN', PAPEL)], size=150, top=260)
        tags(C, a('Un barón'), a('Y entonces llegaron') - a('Un barón'), ['FRÄULEIN UNBEKANNT', 'ANNA TSCHAIKOVSKY'], [a('Un barón') + .1, a('un nombre nuevo')], title='SU NOMBRE')
        icon_row(C, a('Y entonces llegaron'), a('Algunos salieron') - a('Y entonces llegaron'), [(SVI['llave'], 'SIRVIENTES DE LA CORTE'), (SVI['libro'], 'PROFESORES'), (SVI['corona'], 'PARIENTES ROMANOV')], top=250, title='LAS VISITAS')
        pills(C, a('Algunos salieron'), a('Pero al final') - a('Algunos salieron'), [('DUDANDO', '#5a4a52', a('Algunos salieron') + .05), ('CONVENCIDOS', '#2f6a48', a('Otros, convencidos'))])
        stamp_on(C, a('Pero al final'), a('Y en mil novecientos veintisiete') - a('Pero al final'), 'RECHAZADA', 360)
        date_card(C, a('Y en mil novecientos veintisiete'), a('contrató a') - a('Y en mil novecientos veintisiete'), 'GRAN DUQUE DE HESSE · TÍO', '1927')
        icon_row(C, a('contrató a'), a('Si ella era') - a('contrató a'), [(SVI['lupa'], 'DETECTIVE PRIVADO')], top=260)
        big_text(C, a('Si ella era'), a('El detective volvió') - a('Si ella era'), [('SI ERA FALSA…', PAPEL), ('¿QUIÉN FALTABA?', AMBAR)], size=140, top=270)
        compare(C, a('El detective volvió'), a('En mil novecientos dieciséis') - a('El detective volvió'),
                ('ANASTASIA', ['PRINCESA RUSA', 'NACIÓ EN 1901']), ('FRANZISKA SCHANZKOWSKA', ['OBRERA POLACA', 'NACIÓ EN 1896']), [(a('Era Franziska'), '=?', AMBAR)])
        blast(C, a('En mil novecientos dieciséis'), a('Después pasó') - a('En mil novecientos dieciséis'), '1916', 'EXPLOSIÓN EN UNA FÁBRICA DE MUNICIONES')
        big_text(C, a('Después pasó'), a('Y a comienzos') - a('Después pasó'), [('HERIDA EN LA CABEZA', PAPEL), ('VARIOS ASILOS', AMBAR)], size=130, top=270)
        year_match(C, a('Y a comienzos'), a('Parecía el final') - a('Y a comienzos'), 'FRANZISKA DESAPARECE', 'APARECE LA MUJER DEL CANAL', 1920, a('El mismo año'))
        stamp_on(C, a('Parecía el final'), a('Porque nadie') - a('Parecía el final'), '¿CASO CERRADO?', 340, size=120)
        stamp_on(C, a('Porque nadie'), a('Y ella, en lugar') - a('Porque nadie'), 'SIN PRUEBAS', 340)
        big_text(C, a('Y ella, en lugar'), C.DUR - a('Y ella, en lugar'), [('EN LUGAR DE ESCONDERSE…', PAPEL), ('SE SUBIÓ A UN BARCO', AMBAR)], size=118, top=270)
        C.keys |= {'Berlín.', 'Tschaikovsky.', 'visitas.', 'Romanov', 'rechazó.', 'Hesse,', 'privado.', 'nombre.', 'Schanzkowska,', 'polaca.', 'municiones', 'Berlín.', 'canal.', 'probarlo.', 'barco.'}
    elif cid == 'c5':
        C.cuts = [('16713400', 0), ('32023790', a('Para escapar')), ('11949126', a('En Nueva York la')), ('6270528', a('Una millonaria')), ('27645985', a('Pero había'))]
        atlantic(C, C.OFF + .05, a('A bordo') - C.OFF - .05 + 1.0, '6 FEB 1928 · BERENGARIA')
        big_text(C, a('La esperaba'), a('Botkin estaba') - a('La esperaba'), [('GLEB BOTKIN', AMBAR), ('HIJO DEL MÉDICO DEL ZAR', PAPEL)], size=120, top=250)
        stamp_on(C, a('Botkin estaba'), a('Para escapar') - a('Botkin estaba'), '«ES ELLA»', 360, color=OKV)
        tags(C, a('Para escapar'), a('En Nueva York la') - a('Para escapar'), ['ANNA TSCHAIKOVSKY', 'ANNA ANDERSON'], [a('Para escapar') + .1, a('Anna Anderson.')], title='UN HOTEL, UN NOMBRE FALSO')
        skyline_ny(C, a('En Nueva York la'), a('Una millonaria') - a('En Nueva York la'), 'NUEVA YORK · ALTA SOCIEDAD')
        cameo(C, a('Una millonaria'), a('Pero había') - a('Una millonaria'), 'LA PRINCESA', 'QUE VOLVIÓ DE LA MUERTE', q=False, color=AMBAR)
        big_text(C, a('Pero había'), a('Su comportamiento') - a('Pero había'), [('PERO HABÍA', PAPEL), ('UN PROBLEMA', ROJO)], size=170, top=260)
        C.shakes.append(a('Pero había') + .3)
        big_text(C, a('Su comportamiento'), a('En mil novecientos treinta') - a('Su comportamiento'), [('CADA VEZ', PAPEL), ('MÁS EXTRAÑA', AMBAR)], size=160, top=260)
        paper(C, a('En mil novecientos treinta'), a('Un año después') - a('En mil novecientos treinta'), 'NUEVA YORK · 1930 · RESUMEN', 'UN JUEZ ORDENA<br><b>INTERNARLA EN UN SANATORIO</b>', top=200, w=1150)
        atlantic(C, a('Un año después'), a('Y allí empezó') - a('Un año después'), '1931 · DE VUELTA A ALEMANIA', a='ALEMANIA', b='NUEVA YORK', reverse=True)
        big_text(C, a('Y allí empezó'), C.DUR - a('Y allí empezó'), [('UNA GUERRA', PAPEL), ('CON ABOGADOS', AMBAR)], size=170, top=250)
        C.keys |= {'Berengaria', 'York.', 'Botkin,', 'Anastasia.', 'Anderson.', 'siempre.', 'sociedad.', 'muerte.', 'problema.', 'sanatorio.', 'Alemania.', 'abogados.'}
    elif cid == 'c6':
        C.cuts = [('6699964', 0), ('40348506', a('Mientras tanto')), ('11266199', a('Su historia')), ('5636977', a('Por fin')), ('5911025', a('El misterio'))]
        court_bar(C, C.OFF + .05, a('No era solo') - C.OFF - .05, 1938, 1938, 'TRIBUNALES ALEMANES', top=230)
        big_text(C, a('No era solo'), a('El juicio siguió') - a('No era solo'), [('LA HERENCIA', AMBAR), ('DE LOS ROMANOV', PAPEL)], size=150, top=260)
        court_bar(C, a('El juicio siguió'), a('Mientras tanto') - a('El juicio siguió'), 1938, 1960, 'Y SIGUIÓ… Y SIGUIÓ…', top=230)
        big_text(C, a('Mientras tanto'), a('Su historia') - a('Mientras tanto'), [('UN PUEBLO ALEMÁN', PAPEL), ('Y SUS SEGUIDORES', AMBAR)], size=130, top=270)
        film(C, a('Su historia'), a('Millones de') - a('Su historia'), '1956 · ANASTASIA', 'INGRID BERGMAN · ÓSCAR A MEJOR ACTRIZ')
        big_text(C, a('Millones de'), a('Por fin') - a('Millones de'), [('MILLONES', AMBAR), ('CONOCIERON LA HISTORIA', PAPEL)], size=140, top=260)
        court_bar(C, a('Por fin'), a('Ella no había') - a('Por fin'), 1938, 1970, 'CASI 30 AÑOS', top=230)
        stamp_on(C, a('Ella no había'), a('Pero tampoco') - a('Ella no había'), 'NO PROBADO', 300)
        stamp_on(C, a('Pero tampoco'), a('El misterio') - a('Pero tampoco'), 'TAMPOCO LO CONTRARIO', 520, color=AMBAR, rot=-4, size=96)
        counter(C, a('Cincuenta años'), a('Y para entonces') - a('Cincuenta años'), 50, 'AÑOS DESPUÉS DEL CANAL… Y NADIE SABÍA', top=190)
        atlantic(C, a('Y para entonces'), a('Y allí, sin') - a('Y para entonces'), 'ESTADOS UNIDOS', a='ALEMANIA', b='VIRGINIA')
        big_text(C, a('Y allí, sin'), C.DUR - a('Y allí, sin'), [('SIN SABERLO…', PAPEL), ('DEJÓ UNA PISTA', AMBAR)], size=160, top=260)
        C.keys |= {'Anastasia.', 'herencia', 'Romanov.', 'décadas.', 'película.', 'Bergman,', 'Óscar', 'setenta,', 'treinta', 'abierto.', 'Unidos.', 'pista', 'todo.'}
    elif cid == 'c7':
        C.cuts = [('12486908', 0), ('19401150', a('Para los vecinos')), ('30058459', a('Vivían rodeados')), ('8534426', a('Y en mil novecientos setenta y nueve')), ('8940760', a('Como se hace')), ('6777032', a('Anna Anderson murió'))]
        date_card(C, C.OFF + .1, a('Ese mismo año') - C.OFF - .1, 'CHARLOTTESVILLE · VIRGINIA', '1968')
        pills(C, a('Ese mismo año'), a('Para los vecinos') - a('Ese mismo año'), [('SE CASA CON JACK MANAHAN', '#6b2030', a('se casó')), ('PROFESOR DE HISTORIA', '#3a2a40', a('un profesor'))])
        big_text(C, a('Para los vecinos'), a('Vivían rodeados') - a('Para los vecinos'), [('LA PAREJA MÁS', PAPEL), ('EXCÉNTRICA DEL BARRIO', AMBAR)], size=125, top=260)
        cats(C, a('Vivían rodeados'), a('Y en mil novecientos setenta y nueve') - a('Vivían rodeados'), 24, 'DECENAS DE GATOS Y PERROS', 'Y LA CASA LLENA DE BASURA')
        date_card(C, a('Y en mil novecientos setenta y nueve'), a('La operaron') - a('Y en mil novecientos setenta y nueve'), 'CHARLOTTESVILLE', '1979')
        big_text(C, a('La operaron'), a('Como se hace') - a('La operaron'), [('OPERACIÓN DE URGENCIA', AMBAR), ('UN PEDAZO DE INTESTINO', PAPEL)], size=118, top=260)
        sample(C, a('Como se hace'), a('Anna Anderson murió') - a('Como se hace'), ['HOSPITAL · CHARLOTTESVILLE', 'AGOSTO 1979', 'GUARDADA'])
        date_card(C, a('Anna Anderson murió'), a('Ese mismo día') - a('Anna Anderson murió'), 'MUERE ANNA ANDERSON', '12 FEB 1984')
        stamp_on(C, a('Ese mismo día'), a('Con ella') - a('Ese mismo día'), 'CREMADA', 360)
        big_text(C, a('Con ella'), a('Pero se equivocaban') - a('Con ella'), [('¿LA VERDAD', PAPEL), ('SE FUE CON ELLA?', AMBAR)], size=150, top=260)
        sample(C, a('Pero se equivocaban'), C.DUR - a('Pero se equivocaban'), ['UN PEDACITO', 'DE ANNA ANDERSON'], frozen=False)
        C.flash.append(a('Pero se equivocaban'))
        C.keys |= {'Charlottesville,', 'Virginia.', 'Manahan,', 'excéntrica', 'gatos', 'basura', 'intestino.', 'intestino', 'muestra', 'neumonía.', 'cremado.', 'verdad.', 'equivocaban.', 'pedacito'}
    elif cid == 'c8':
        C.cuts = [('11755685', 0), ('8926437', a('En un bosque')), ('27650713', a('Para confirmarlo')), ('35967934', a('Pero había')), ('8325997', a('Entonces alguien')), ('8540609', a('Un equipo alemán')), ('8326170', a('Pero eso no'))]
        europe(C, C.OFF + .05, a('Allí estaban') - C.OFF - .05, ['EKATERIMBURGO'], title='1991 · LA TUMBA SECRETA', pulse='EKATERIMBURGO')
        graves(C, a('Allí estaban'), a('Para confirmarlo') - a('Allí estaban'), ['ZAR', 'ZARINA', 'HIJA', 'HIJA', 'HIJA', '', ''], {0, 1, 2, 3, 4}, [], 'LO QUE ENCONTRARON', top=170)
        link(C, a('Para confirmarlo'), a('Pero había') - a('Para confirmarlo'), 'ZARINA ALEJANDRA', 'PRÍNCIPE FELIPE', 'ADN · PARIENTE VIVO', a('Coincidía.'))
        graves(C, a('Pero había'), a('De pronto') - a('Pero había'), ['ZAR', 'ZARINA', 'HIJA', 'HIJA', 'HIJA', 'ALEXÉI', 'UNA HIJA'], {0, 1, 2, 3, 4}, [], 'FALTABAN DOS', top=170)
        C.shakes.append(a('Faltaban dos') + .1)
        cameo(C, a('De pronto'), a('Entonces alguien') - a('De pronto'), '¿Y SI DECÍA', 'LA VERDAD?', color=HIELO)
        sample(C, a('Entonces alguien'), a('Un equipo alemán') - a('Entonces alguien'), ['1979 → 1994', '15 AÑOS GUARDADA', 'EQUIPO BRITÁNICO · PETER GILL'])
        big_text(C, a('Un equipo alemán'), a('En octubre') - a('Un equipo alemán'), [('Y UN EQUIPO ALEMÁN:', PAPEL), ('UNA VIEJA MUESTRA DE SANGRE', AMBAR)], size=100, top=270)
        date_card(C, a('En octubre'), a('El ADN de Anna') - a('En octubre'), 'LONDRES · RESULTADO', 'OCTUBRE 1994')
        dna(C, a('El ADN de Anna'), a('Pero eso no') - a('El ADN de Anna'), 'ANNA ANDERSON', 'ROMANOV', False, a('no coincidía') + .1)
        big_text(C, a('Pero eso no'), a('Su ADN también') - a('Pero eso no'), [('PERO ESO', PAPEL), ('NO ERA TODO', AMBAR)], size=170, top=250)
        dna(C, a('Su ADN también'), C.DUR - a('Su ADN también'), 'ANNA ANDERSON', 'KARL MAUCHER · SOBRINO NIETO DE FRANZISKA', True, a('Y esta vez') + 1.0)
        C.flash.append(a('Y esta vez') + 1.0)
        C.keys |= {'Romanov.', 'hijas.', 'Felipe,', 'Coincidía.', 'cuerpos.', 'Alexéi.', 'hijas.', 'verdad?', 'canal?', 'hospital.', 'Gill', 'sangre.', 'Anastasia.', 'zar.', 'Maucher,', 'Schanzkowska.', 'coincidía.'}
    elif cid == 'c9':
        C.cuts = [('6527134', 0), ('31799466', a('Ninguno de')), ('35368348', a('La mujer del canal se llamaba')), ('31381817', a('Y la prueba')), ('9645607', a('El detective de')), ('30728490', a('Ahora dime'))]
        date_card(C, C.OFF + .1, a('Dentro estaban') - C.OFF - .1, 'EKATERIMBURGO · OTRA TUMBA', '2007')
        graves(C, a('Dentro estaban'), a('Ninguno de') - a('Dentro estaban'), ['ZAR', 'ZARINA', 'HIJA', 'HIJA', 'HIJA', 'ALEXÉI', 'UNA HIJA'], {0, 1, 2, 3, 4}, [(a('Dentro estaban') + 1.6, 5), (a('una de sus hermanas'), 6)], 'LOS SIETE', top=170)
        family(C, a('Ninguno de'), a('Así que ahora') - a('Ninguno de'), [('dim', a('Ninguno de') + .2, 'NADIE SOBREVIVIÓ'), ('hl', a('La princesa Anastasia'), 5)], top=150)
        big_text(C, a('Así que ahora'), a('La mujer del canal se llamaba') - a('Así que ahora'), [('¿QUIÉN ERA', PAPEL), ('LA MUJER DEL CANAL?', AMBAR)], size=140, top=260)
        compare(C, a('La mujer del canal se llamaba'), a('Una explosión') - a('La mujer del canal se llamaba'),
                ('LA MUJER DEL CANAL', ['«ANASTASIA»', 'ANNA ANDERSON']), ('FRANZISKA SCHANZKOWSKA', ['NACIÓ EN 1896 · CAMPO', 'HOY POLONIA · OBRERA']), [(a('se llamaba') + .2, '=', OKV)])
        C.flash.append(a('se llamaba') + .2)
        big_text(C, a('Una explosión'), a('Y la prueba') - a('Una explosión'), [('LAS CICATRICES', ROJO), ('NO ERAN DE UNA PRINCESA', PAPEL)], size=120, top=260)
        sample(C, a('Y la prueba'), a('El detective de') - a('Y la prueba'), ['LA PRUEBA', 'HOSPITAL · VIRGINIA'], frozen=False)
        compare(C, a('El detective de'), a('Ella nunca') - a('El detective de'), ('DETECTIVE · 1927', ['DIJO: FRANZISKA'], SVI['lupa']), ('ADN · 1994', ['CONFIRMÓ: FRANZISKA'], HELIX), [(a('tenía razón'), '✓', OKV)])
        big_text(C, a('Ella nunca'), a('Ahora dime') - a('Ella nunca'), [('NUNCA LO ADMITIÓ', AMBAR), ('MURIÓ DICIENDO QUE ERA ANASTASIA', PAPEL)], size=100, top=260)
        cameo_pair(C, a('Ahora dime'), a('Te leo') - a('Ahora dime'), '¿ESTAFADORA?', '¿O DE VERDAD LO CREYÓ?', a('o una mujer'))
        big_text(C, a('Te leo'), a('Y si te gustan') - a('Te leo'), [('TE LEO EN', PAPEL), ('LOS COMENTARIOS', AMBAR)], size=150, top=260)
        subscribe(C, a('Y si te gustan'), C.DUR - a('Y si te gustan'))
        C.keys |= {'Alexéi', 'sobrevivió', 'diecisiete', 'Schanzkowska.', 'Polonia.', 'municiones.', 'cicatrices', 'princesa.', 'intestino,', 'Virginia.', 'razón.', 'admitió.', 'zar.', 'estafadora', 'enferma', 'princesa?', 'comentarios.', 'suscríbete.'}

CSS_ANNA = f'''
.bg {{ filter:saturate(.6) contrast(1.08) brightness(.92) sepia(.22) hue-rotate(-12deg) !important; }}
.shade {{ background:radial-gradient(ellipse at center, rgba(18,10,18,.10) 0%, rgba(18,10,18,.5) 70%, rgba(8,4,8,.9) 100%), linear-gradient(180deg, rgba(8,4,8,.35) 0%, rgba(8,4,8,0) 30%, rgba(8,4,8,0) 62%, rgba(8,4,8,.88) 100%) !important; }}
.dimcard {{ background:rgba(14,6,14,.58) !important; }}
.mapbox {{ background:rgba(16,9,18,.92) !important; }}
.mapnote {{ position:absolute; right:90px; top:86px; font-family:"Space Mono", monospace; font-size:30px; color:rgba(241,230,207,.6); }}
.tag {{ border-left:18px solid var(--rojo); outline:4px solid var(--ambar); outline-offset:-14px; }}
.ch-n {{ color:var(--ambar); }}
.hk {{ text-align:center; }}
.hk svg {{ display:block; margin:0 auto 10px; }}
.hk-1 {{ font-family:"Oswald", sans-serif; font-weight:700; font-size:120px; line-height:1; color:var(--papel); text-shadow:0 10px 40px rgba(0,0,0,.8); letter-spacing:.03em; }}
.hk-2 {{ font-family:"Oswald", sans-serif; font-weight:700; font-size:150px; line-height:1.02; color:var(--ambar); text-shadow:0 10px 40px rgba(0,0,0,.8); }}
.cm {{ display:flex; align-items:center; gap:70px; }}
.cm-f {{ position:relative; width:360px; height:460px; border-radius:50%; border:14px solid var(--ambar); background:radial-gradient(ellipse at center, #3a2433 0%, #160b14 75%); padding:70px 40px 0; box-shadow:0 0 0 6px #7a5a1a, 0 30px 80px rgba(0,0,0,.6); overflow:hidden; }}
.cm-f svg {{ width:100%; height:100%; }}
.cm-q {{ position:absolute; left:0; right:0; top:110px; text-align:center; font-family:"Oswald", sans-serif; font-weight:700; font-size:220px; color:var(--ambar); text-shadow:0 0 30px rgba(0,0,0,.9); }}
.cm-t {{ text-align:left; }}
.cm-t b {{ display:block; font-family:"Oswald", sans-serif; font-weight:700; font-size:110px; line-height:1.05; color:var(--papel); text-shadow:0 8px 30px rgba(0,0,0,.85); }}
.cm-t span {{ display:block; font-family:"Oswald", sans-serif; font-weight:700; font-size:92px; line-height:1.05; color:var(--ambar); text-shadow:0 8px 30px rgba(0,0,0,.85); max-width:900px; }}
.fm {{ text-align:center; }}
.fm-row {{ display:flex; gap:26px; align-items:flex-end; justify-content:center; }}
.fm-c {{ position:relative; width:210px; text-align:center; }}
.fm-f {{ width:200px; margin:0 auto; color:#cdbfa6; display:flex; align-items:flex-end; }}
.fm-f svg {{ width:100%; height:100%; }}
.fm-n {{ margin-top:14px; font-family:"Oswald", sans-serif; font-weight:700; font-size:40px; color:var(--papel); text-shadow:0 6px 20px rgba(0,0,0,.95); }}
.fm-q {{ position:absolute; left:0; right:0; top:40px; font-family:"Oswald", sans-serif; font-weight:700; font-size:150px; color:var(--ambar); opacity:0; text-shadow:0 0 30px rgba(0,0,0,.9); }}
.fm-lab {{ display:inline-block; margin-top:34px; padding:6px 36px; border:10px solid var(--rojo); color:var(--rojo); font-family:"Oswald", sans-serif; font-weight:700; font-size:90px; background:rgba(241,230,207,.14); opacity:0; }}
.tgs {{ display:flex; align-items:center; gap:30px; justify-content:center; }}
.tg {{ position:relative; background:var(--papel); color:var(--tinta); padding:34px 50px 34px 80px; font-family:"Oswald", sans-serif; font-weight:700; font-size:72px; clip-path:polygon(40px 0, 100% 0, 100% 100%, 40px 100%, 0 50%); box-shadow:0 20px 50px rgba(0,0,0,.5); }}
.tg i {{ position:absolute; left:34px; top:50%; width:22px; height:22px; margin-top:-11px; border-radius:50%; background:var(--verde); }}
.tg:last-of-type {{ background:var(--ambar); }}
.tg-a {{ font-size:110px; font-weight:900; color:var(--ambar); }}
.cp {{ display:flex; align-items:center; gap:40px; }}
.cp-c {{ width:640px; background:rgba(18,10,18,.88); border:6px solid var(--ambar); padding:40px 30px 40px; text-align:center; box-shadow:0 30px 80px rgba(0,0,0,.6); }}
.cp-f {{ width:220px; height:270px; margin:0 auto 20px; }}
.cp-f svg {{ width:100%; height:100%; }}
.cp-c b {{ display:block; font-family:"Oswald", sans-serif; font-weight:700; font-size:62px; line-height:1.05; color:var(--papel); }}
.cp-c small {{ display:block; margin-top:10px; font-family:"Space Mono", monospace; font-weight:700; font-size:36px; color:var(--ambar); }}
.cp-m {{ width:260px; font-family:"Oswald", sans-serif; font-weight:700; font-size:200px; text-align:center; text-shadow:0 10px 40px rgba(0,0,0,.8); }}
.bl-w {{ display:flex; align-items:center; gap:60px; }}
.bl-t {{ text-align:left; }}
.bl-t b {{ display:block; font-family:"Oswald", sans-serif; font-weight:700; font-size:200px; line-height:1; color:var(--ambar); text-shadow:0 10px 40px rgba(0,0,0,.8); }}
.bl-t span {{ display:block; font-family:"Oswald", sans-serif; font-weight:700; font-size:70px; color:var(--papel); max-width:900px; line-height:1.08; text-shadow:0 8px 30px rgba(0,0,0,.9); }}
.ym {{ display:flex; gap:80px; }}
.ym-c {{ width:700px; background:var(--papel); color:var(--tinta); padding:40px 30px; box-shadow:0 30px 80px rgba(0,0,0,.6); border-top:18px solid var(--ambar); }}
.ym-c small {{ display:block; font-family:"Space Mono", monospace; font-weight:700; font-size:40px; color:var(--rojo); }}
.ym-c b {{ display:inline-block; font-family:"Oswald", sans-serif; font-weight:700; font-size:220px; line-height:1; }}
.cb {{ width:1500px; text-align:center; }}
.cb-y {{ font-family:"Oswald", sans-serif; font-weight:700; font-size:240px; line-height:1; color:var(--ambar); text-shadow:0 10px 40px rgba(0,0,0,.8); font-variant-numeric:tabular-nums; }}
.cb-bar {{ position:relative; height:40px; margin:40px 120px 0; background:rgba(241,230,207,.2); border:4px solid var(--papel); }}
.cb-fill {{ position:absolute; inset:0; background:linear-gradient(90deg, var(--rojo), var(--ambar)); }}
.cb-g {{ position:absolute; right:-130px; top:-110px; width:150px; height:150px; }}
.cb-g svg {{ width:100%; height:100%; }}
.cb-l {{ display:flex; justify-content:space-between; margin:20px 120px 0; font-family:"Oswald", sans-serif; font-weight:700; font-size:54px; color:var(--papel); text-shadow:0 6px 20px rgba(0,0,0,.9); }}
.fs {{ width:1920px; text-align:center; }}
.fs-strip {{ height:300px; background:#0b070d; border-top:24px dashed #3a2a30; border-bottom:24px dashed #3a2a30; overflow:hidden; }}
.fs-run {{ display:flex; gap:30px; padding:20px 30px; width:4000px; }}
.fs-f {{ flex:none; width:330px; height:210px; background:radial-gradient(ellipse at center, #4a2e3e, #1a0e18); display:flex; align-items:center; justify-content:center; }}
.fs-t {{ margin-top:50px; font-family:"Oswald", sans-serif; font-weight:700; font-size:150px; line-height:1; color:var(--ambar); text-shadow:0 10px 40px rgba(0,0,0,.85); }}
.fs-s {{ margin-top:20px; font-family:"Oswald", sans-serif; font-weight:700; font-size:62px; color:var(--papel); text-shadow:0 6px 20px rgba(0,0,0,.9); }}
.fs-st {{ display:inline-block; color:var(--ambar); }}
.ct {{ text-align:center; }}
.ct-g {{ display:grid; grid-template-columns:repeat(12, 110px); gap:16px 22px; justify-content:center; }}
.ct-g i {{ display:block; width:110px; height:110px; color:#e8dcc4; }}
.ct-g i:nth-child(3n) {{ color:#b07a3c; }} .ct-g i:nth-child(4n) {{ color:#2b2026; filter:drop-shadow(0 0 2px #e8dcc4); }}
.ct-g svg {{ width:100%; height:100%; }}
.ct-l {{ margin-top:40px; font-family:"Oswald", sans-serif; font-weight:700; font-size:100px; color:var(--papel); text-shadow:0 8px 30px rgba(0,0,0,.85); }}
.ct-s {{ font-family:"Oswald", sans-serif; font-weight:700; font-size:60px; color:var(--ambar); text-shadow:0 6px 20px rgba(0,0,0,.9); }}
.sm {{ display:flex; align-items:center; gap:60px; }}
.sm-tag {{ background:var(--papel); color:var(--tinta); padding:34px 50px 40px; box-shadow:0 30px 80px rgba(0,0,0,.6); text-align:left; border-left:18px solid var(--rojo); }}
.sm-h {{ font-family:"Space Mono", monospace; font-weight:700; font-size:40px; color:var(--rojo); margin-bottom:12px; }}
.sm-r {{ font-family:"Oswald", sans-serif; font-weight:700; font-size:76px; line-height:1.12; }}
.dn {{ display:flex; align-items:center; gap:50px; }}
.dn-l {{ width:520px; font-family:"Oswald", sans-serif; font-weight:700; font-size:70px; line-height:1.05; color:var(--papel); text-shadow:0 8px 30px rgba(0,0,0,.9); }}
.dn-note {{ position:absolute; right:110px; top:-56px; font-family:"Space Mono", monospace; font-size:28px; color:rgba(241,230,207,.65); }}
.dn-v {{ position:absolute; left:50%; top:560px; transform:translateX(-50%); white-space:nowrap; padding:10px 46px; border:12px solid; border-radius:16px; font-family:"Oswald", sans-serif; font-weight:700; font-size:130px; background:rgba(18,10,18,.88); opacity:0; }}
.gv {{ display:flex; gap:30px; justify-content:center; }}
.gv-c {{ width:200px; text-align:center; }}
.gv-b {{ width:180px; height:290px; margin:0 auto; border:8px dashed rgba(241,230,207,.6); border-radius:90px 90px 10px 10px; display:flex; align-items:center; justify-content:center; background:rgba(18,10,18,.75); }}
.gv-b span {{ font-family:"Oswald", sans-serif; font-weight:700; font-size:130px; color:var(--ambar); }}
.gv-c.on .gv-b {{ border-style:solid; border-color:var(--papel); background:rgba(241,230,207,.18); }}
.gv-c.on .gv-b span {{ color:{OKV}; }}
.gv-n {{ margin-top:16px; font-family:"Oswald", sans-serif; font-weight:700; font-size:46px; min-height:60px; color:var(--papel); text-shadow:0 6px 20px rgba(0,0,0,.95); }}
.lk {{ display:flex; align-items:center; gap:30px; }}
.lk-c {{ background:var(--papel); color:var(--tinta); padding:40px 46px; font-family:"Oswald", sans-serif; font-weight:700; font-size:76px; box-shadow:0 30px 80px rgba(0,0,0,.6); border-top:14px solid var(--ambar); }}
.lk-m {{ text-align:center; }}
.lk-m small {{ display:block; font-family:"Space Mono", monospace; font-weight:700; font-size:36px; color:var(--papel); text-shadow:0 4px 18px rgba(0,0,0,.9); }}
.lk-v {{ position:absolute; left:50%; top:330px; transform:translateX(-50%); white-space:nowrap; padding:8px 40px; border:10px solid {OKV}; color:{OKV}; border-radius:14px; font-family:"Oswald", sans-serif; font-weight:700; font-size:110px; background:rgba(18,10,18,.88); opacity:0; }}
.pls {{ display:flex; gap:50px; justify-content:center; }}
.pl-c {{ padding:40px 60px; border:6px solid var(--papel); color:var(--papel); font-family:"Oswald", sans-serif; font-weight:700; font-size:90px; box-shadow:0 30px 80px rgba(0,0,0,.6); }}
.cpair {{ display:flex; align-items:center; gap:60px; }}
.cpair-c {{ text-align:center; width:620px; }}
.cpair-c .cm-f {{ margin:0 auto 26px; width:320px; height:410px; }}
.cpair-c b {{ display:block; font-family:"Oswald", sans-serif; font-weight:700; font-size:82px; line-height:1.05; color:var(--papel); text-shadow:0 8px 30px rgba(0,0,0,.9); }}
.cpair-o {{ font-family:"Oswald", sans-serif; font-weight:700; font-size:150px; color:var(--ambar); }}

.ic-s {{ background:rgba(18,10,18,.86) !important; border-color:var(--ambar) !important; }}
.paper b {{ color:var(--rojo); }}
.p-h {{ background:var(--tinta); color:var(--ambar); font-family:"Oswald", sans-serif; font-weight:700; font-size:54px; letter-spacing:.08em; padding:16px 44px; }}
.p-b {{ font-family:"Space Mono", monospace; font-size:62px; line-height:1.35; padding:34px 50px 44px; }}
'''
CSS = f'''
:root {{ --verde:{VERDE}; --papel:{PAPEL}; --ambar:{AMBAR}; --rojo:{ROJO}; --tinta:{TINTA}; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:var(--verde); }}
#root {{ position:relative; width:{W}px; height:{H}px; font-family:"Montserrat", sans-serif; overflow:hidden; }}
#cam {{ position:absolute; inset:-30px; z-index:1; }}
.bg {{ position:absolute; left:30px; top:30px; width:{W}px; height:{H}px; object-fit:cover; z-index:1; filter:saturate(.55) contrast(1.08) sepia(.18); }}
.shade {{ position:absolute; inset:0; z-index:2; background:radial-gradient(ellipse at center, rgba(15,26,20,.12) 0%, rgba(15,26,20,.55) 70%, rgba(8,12,9,.9) 100%), linear-gradient(180deg, rgba(8,12,9,.35) 0%, rgba(8,12,9,0) 30%, rgba(8,12,9,0) 62%, rgba(8,12,9,.88) 100%); }}
.grain {{ position:absolute; inset:0; z-index:3; opacity:.10; background-image:url(assets/grain.png); mix-blend-mode:overlay; }}
.dimcard {{ position:absolute; inset:0; z-index:4; background:rgba(10,14,10,.55); opacity:0; }}
.card {{ position:absolute; left:0; right:0; z-index:6; text-align:center; display:flex; justify-content:center; }}
.free {{ position:absolute; z-index:6; }}
.inner {{ display:inline-block; }}
.mapbox {{ position:absolute; inset:0; z-index:5; background:rgba(12,20,15,.86); }}
.mapbox .inner {{ display:block; width:{W}px; height:{H}px; }}
.maptitle {{ position:absolute; left:110px; top:70px; font-family:"Oswald", sans-serif; font-weight:700; font-size:72px; color:var(--ambar); letter-spacing:.04em; }}
.bigt {{ font-family:"Oswald", sans-serif; font-weight:700; line-height:.98; text-transform:uppercase; text-shadow:0 10px 40px rgba(0,0,0,.75); }}
.bigt .bl {{ display:block; }}
.sub {{ margin-top:22px; font-family:"Space Mono", monospace; font-size:54px; color:var(--papel); text-shadow:0 4px 18px rgba(0,0,0,.8); }}
.stamp {{ display:inline-block; padding:10px 46px; border:12px solid; border-radius:16px; font-family:"Oswald", sans-serif; font-weight:700; font-size:150px; line-height:1; letter-spacing:.04em; background:rgba(233,223,198,.18); text-shadow:none; }}
.tag {{ background:var(--papel); color:var(--tinta); padding:20px 44px 24px; border-left:18px solid var(--rojo); box-shadow:0 20px 50px rgba(0,0,0,.5); text-align:left; }}
.tag-l {{ font-family:"Space Mono", monospace; font-size:44px; letter-spacing:.06em; }}
.tag-y {{ font-family:"Oswald", sans-serif; font-weight:700; font-size:120px; line-height:1; }}
.cnt b {{ display:block; font-family:"Oswald", sans-serif; font-weight:700; font-size:300px; line-height:.95; color:var(--ambar); text-shadow:0 10px 50px rgba(0,0,0,.7); font-variant-numeric:tabular-nums; }}
.cnt small {{ display:block; margin-top:10px; font-weight:900; font-size:54px; letter-spacing:.06em; color:var(--papel); text-shadow:0 4px 18px rgba(0,0,0,.8); }}
.paper, .tele {{ background:var(--papel); color:var(--tinta); box-shadow:0 30px 80px rgba(0,0,0,.6); text-align:left; }}
.tele {{ width:1250px; padding:0 0 40px; }}
.te-h {{ background:var(--tinta); color:var(--papel); font-family:"Oswald", sans-serif; font-weight:700; font-size:44px; letter-spacing:.08em; padding:18px 40px; }}
.te-b {{ font-family:"Space Mono", monospace; font-size:66px; line-height:1.3; padding:34px 50px 0; }}
.rowtitle {{ font-family:"Oswald", sans-serif; font-weight:700; font-size:70px; color:var(--ambar); margin-bottom:40px; text-shadow:0 6px 24px rgba(0,0,0,.8); }}
.icrow {{ display:flex; gap:56px; justify-content:center; }}
.ic {{ width:260px; }}
.ic-s {{ width:230px; height:230px; margin:0 auto; background:rgba(15,26,20,.82); border:5px solid var(--papel); border-radius:30px; padding:26px; }}
.ic-s svg {{ width:100%; height:100%; }}
.ic-t {{ margin-top:20px; font-weight:900; font-size:36px; color:var(--papel); text-shadow:0 4px 16px rgba(0,0,0,.9); }}
.duo {{ display:flex; align-items:center; gap:70px; }}
.duo-c {{ background:rgba(15,26,20,.85); border:5px solid var(--papel); border-radius:30px; padding:40px 50px; }}
.duo-t {{ margin-top:16px; font-family:"Oswald", sans-serif; font-weight:700; font-size:50px; color:var(--papel); max-width:520px; }}
.duo-c small {{ display:block; font-family:"Space Mono", monospace; font-size:34px; color:var(--ambar); }}
.duo-vs {{ font-family:"Oswald", sans-serif; font-weight:700; font-size:180px; color:var(--ambar); }}
.lbl {{ font-family:"Oswald", sans-serif; font-weight:700; font-size:66px; color:var(--papel); text-shadow:0 6px 20px rgba(0,0,0,.9); }}
.pfrow {{ display:flex; gap:50px; }}
.pf {{ position:relative; width:480px; background:var(--papel); color:var(--tinta); padding:30px; box-shadow:0 24px 60px rgba(0,0,0,.6); }}
.pf-ph {{ width:220px; height:220px; margin:0 auto; background:#bfb39a; }}
.pf-ph svg {{ width:100%; height:100%; }}
.pf-n {{ margin-top:18px; font-family:"Oswald", sans-serif; font-weight:700; font-size:52px; }}
.pf-t {{ font-family:"Space Mono", monospace; font-size:34px; line-height:1.25; min-height:90px; }}
.pf-x {{ position:absolute; left:50%; top:40%; transform:translate(-50%,-50%) rotate(-14deg); padding:4px 26px; border:8px solid var(--rojo); color:var(--rojo); font-family:"Oswald", sans-serif; font-weight:700; font-size:92px; background:rgba(233,223,198,.6); }}
.news {{ width:1150px; background:#efe7d2; color:#1b1b1b; padding:36px 56px 46px; box-shadow:0 30px 80px rgba(0,0,0,.6); text-align:center; }}
.nw-top {{ font-family:"Playfair Display", serif; font-weight:900; font-size:76px; letter-spacing:.02em; }}
.nw-rule {{ height:10px; border-top:4px solid #1b1b1b; border-bottom:2px solid #1b1b1b; margin:14px 0 22px; }}
.nw-cross {{ font-size:70px; line-height:1; }}
.nw-name {{ font-family:"Oswald", sans-serif; font-weight:700; font-size:96px; line-height:1.05; }}
.nw-body {{ font-family:"Space Mono", monospace; font-size:42px; margin-top:12px; }}
.nw-cols {{ display:flex; gap:30px; margin-top:26px; }}
.nw-cols i {{ flex:1; height:90px; background:repeating-linear-gradient(180deg, #8a8578 0 6px, transparent 6px 16px); }}
.clockbox {{ display:flex; align-items:center; gap:70px; }}
.clk-t span {{ display:block; font-family:"Oswald", sans-serif; font-weight:700; font-size:230px; color:var(--ambar); line-height:1; text-shadow:0 10px 40px rgba(0,0,0,.7); }}
.clk-t small {{ display:block; font-weight:900; font-size:60px; color:var(--rojo); letter-spacing:.06em; background:var(--papel); padding:6px 22px; }}
.dsg {{ text-align:center; }}
.dsg-t {{ font-family:"Oswald", sans-serif; font-weight:700; font-size:70px; color:var(--ambar); text-shadow:0 6px 24px rgba(0,0,0,.8); }}
.cta {{ display:inline-block; padding:30px 80px; border-radius:999px; background:var(--rojo); color:#fff; font-weight:900; font-size:96px; box-shadow:0 20px 60px rgba(0,0,0,.6); }}
.bell {{ display:inline-block; }}
.vs {{ display:flex; align-items:center; gap:50px; }}
.vs-c {{ position:relative; padding:50px 70px; font-family:"Oswald", sans-serif; font-weight:700; font-size:110px; color:var(--papel); border:6px solid var(--papel); }}
.vs-m {{ font-family:"Oswald", sans-serif; font-weight:700; font-size:120px; color:var(--ambar); }}
.vx {{ position:absolute; inset:0; background:linear-gradient(35deg, transparent 46%, var(--rojo) 46%, var(--rojo) 54%, transparent 54%), linear-gradient(-35deg, transparent 46%, var(--rojo) 46%, var(--rojo) 54%, transparent 54%); }}
.door {{ text-align:center; }}
.door-t {{ margin-top:16px; font-family:"Space Mono", monospace; font-size:46px; color:var(--papel); background:rgba(15,26,20,.85); padding:8px 26px; }}
.flow {{ display:flex; align-items:center; gap:34px; }}
.fl-b {{ padding:40px 46px; font-family:"Oswald", sans-serif; font-weight:700; font-size:76px; box-shadow:0 20px 50px rgba(0,0,0,.6); }}
.fl-b small {{ display:block; font-family:"Space Mono", monospace; font-weight:400; font-size:36px; }}
.fl-a {{ font-size:110px; color:var(--ambar); font-weight:900; }}
.army-t, .tp-l, .tp-r {{ font-family:"Oswald", sans-serif; font-weight:700; font-size:66px; color:var(--papel); text-shadow:0 6px 20px rgba(0,0,0,.9); }}
.troops {{ display:flex; align-items:center; gap:20px; }}
.tp-l {{ color:#9fb9a6; }} .tp-r {{ color:var(--ambar); }}
.book {{ perspective:1200px; }}
.bk-c {{ width:560px; height:760px; background:linear-gradient(90deg, #4a1d1d 0 40px, #6b2a2a 40px); color:var(--papel); padding:110px 60px; box-shadow:30px 30px 80px rgba(0,0,0,.6); text-align:center; }}
.bk-t {{ font-family:"Oswald", sans-serif; font-weight:700; font-size:110px; line-height:1; }}
.bk-l {{ height:6px; background:var(--ambar); margin:50px 40px; }}
.bk-y {{ font-family:"Space Mono", monospace; font-size:80px; color:var(--ambar); }}
.pair {{ display:flex; gap:120px; }}
.pair b {{ display:block; font-family:"Oswald", sans-serif; font-weight:700; font-size:300px; line-height:.95; color:var(--ambar); text-shadow:0 10px 50px rgba(0,0,0,.7); }}
.pair small {{ display:block; font-weight:900; font-size:48px; color:var(--papel); max-width:520px; margin:0 auto; text-shadow:0 4px 18px rgba(0,0,0,.8); }}
.chap {{ text-align:center; }}
.ch-n {{ font-family:"Space Mono", monospace; font-size:56px; color:var(--ambar); letter-spacing:14px; }}
.ch-t {{ font-family:"Oswald", sans-serif; font-weight:700; font-size:150px; line-height:1; color:var(--papel); margin-top:14px; text-shadow:0 10px 40px rgba(0,0,0,.7); }}
.ch-l {{ height:8px; width:700px; margin:34px auto 0; background:var(--rojo); }}
.cap {{ position:absolute; left:120px; right:120px; top:900px; z-index:7; display:flex; flex-wrap:wrap; justify-content:center; }}
.cap span {{ display:inline-block; padding:0 11px; font-weight:900; font-size:62px; line-height:1.1; color:#fff; text-transform:uppercase; -webkit-text-stroke:3px #0b0f0c; paint-order:stroke fill; text-shadow:0 5px 18px rgba(0,0,0,.85); }}
.cap span.k {{ color:var(--ambar); }}
.flash {{ position:absolute; inset:0; z-index:10; background:#fff; opacity:0; }}

'''
CSS += CSS_ANNA
def build(cid, num):
    C = Comp(cid, num, G[cid]['titulo'])
    if num > 1: title_card(C)
    chapter_events(C)
    # clips de fondo
    clips = CL[cid]
    durs = []
    for c in clips:
        p = f'{ROOT}/clips/{c[0]}.mp4'
        durs.append(float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p])))
    n = len(clips)
    caps = [dd - 0.3 for dd in durs]
    lo, hi = 0.0, 30.0
    for _ in range(60):
        X = (lo + hi) / 2
        if sum(min(c, X) for c in caps) < C.DUR: lo = X
        else: hi = X
    lens = [min(c, hi) for c in caps]
    bg = []
    t = 0.0
    for k, (cl, ln) in enumerate(zip(clips, lens)):
        if t >= C.DUR - 0.05: break
        ln = min(ln, C.DUR - t) if k < n - 1 else C.DUR - t
        bg.append((cl[0], t, ln, k % 2))
        t += ln
    if getattr(C, 'cuts', None):
        bg = []
        cs = C.cuts
        ids = [c[0] for c in clips]
        assert len(set(x for x, _ in cs)) == len(cs), cid
        dmap = dict(zip(ids, durs))
        for cl, _ in cs: assert cl in ids, (cid, cl)
        L = [dmap[cl] - 0.4 for cl, _ in cs]
        lb = [0.0] * len(cs)
        lb[-1] = C.DUR - L[-1]
        for k in range(len(cs) - 2, -1, -1): lb[k] = lb[k + 1] - L[k]
        starts = []
        for k, (cl, an) in enumerate(cs):
            if k == 0: st = 0.0
            else:
                ps = starts[-1]
                st = min(max(an, lb[k], ps + 2.0), ps + L[k - 1])
            starts.append(st)
        for k, (cl, _) in enumerate(cs):
            en = starts[k + 1] if k + 1 < len(cs) else C.DUR
            if en - starts[k] > dmap[cl] - 0.3: print('AVISO clip corto', cid, cl, round(en - starts[k], 1), dmap[cl])
            bg.append((cl, starts[k], en - starts[k], k % 2))
    P = []
    P.append(f'<!doctype html>\n<html lang="es"><head><meta charset="UTF-8" /><meta name="viewport" content="width={W}, height={H}" />'
             '<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>'
             f'<style>{CSS}</style></head><body>\n'
             f'<div id="root" data-composition-id="main" data-start="0" data-duration="{C.DUR}" data-width="{W}" data-height="{H}">\n'
             f'<audio id="voz" class="clip" src="assets/voz{num}.mp3" data-start="{C.OFF}" data-duration="{C.vdur:.2f}" data-volume="1"></audio>\n'
             f'<audio id="sfx" class="clip" src="assets/sfx{num}.wav" data-start="0" data-duration="{C.DUR}" data-volume="1"></audio>\n<div id="cam">\n')
    for j, (f, s, d, z) in enumerate(bg):
        P.append(f'<video id="bg{j}" class="clip bg" src="assets/{f}.mp4" data-start="{s:.2f}" data-duration="{d:.2f}" data-media-start="0.2" muted playsinline></video>\n')
    P.append('</div>\n')
    P.append(f'<div id="shade" class="clip shade" data-start="0" data-duration="{C.DUR}"></div>\n<div id="grain" class="clip grain" data-start="0" data-duration="{C.DUR}"></div>\n')
    cutf = [s for _, s, _, _ in bg[1:]]
    allfl = sorted(set(round(x, 2) for x in cutf + C.flash))
    for k2, tt in enumerate(allfl):
        P.append(f'<div id="fl{k2}" class="clip flash" data-start="{max(tt-.05,0):.2f}" data-duration=".45"></div>\n')
    P.extend(C.H)
    # subtítulos
    groups = []
    cur = []
    for w, s, e in C.words:
        cur.append((w, s, e))
        if len(cur) >= 5 or re.search(r'[.?!…:;,]$', w) and len(cur) >= 2 or re.search(r'[.?!…]$', w):
            groups.append(cur); cur = []
    if cur: groups.append(cur)
    J = ['const tl = gsap.timeline({ paused: true });']
    for gi, gr in enumerate(groups):
        gs, ge = gr[0][1], gr[-1][2]
        nxt = groups[gi + 1][0][1] if gi + 1 < len(groups) else C.DUR
        gd = min(ge + .25, nxt) - gs
        spans = ''.join(f'<span id="g{gi}w{j}" class="{"k" if w in C.keys else ""}">{html.escape(w)}</span>' for j, (w, a, b) in enumerate(gr))
        P.append(f'<div id="g{gi}" class="clip cap" data-start="{gs:.2f}" data-duration="{gd:.2f}">{spans}</div>\n')
        for j, (w, a, b) in enumerate(gr):
            J.append(f'tl.fromTo("#g{gi}w{j}", {{opacity:0, y:24}}, {{opacity:1, y:0, duration:.16, ease:"power2.out"}}, {a:.2f});')
    for j, (f, s, d, z) in enumerate(bg):
        z0, z1 = (1.0, 1.08) if z else (1.08, 1.0)
        J.append(f'tl.fromTo("#bg{j}", {{scale:{z0}}}, {{scale:{z1}, duration:{d:.2f}, ease:"none"}}, {s:.2f});')
    for k2, tt in enumerate(allfl):
        pk = .85 if tt in [round(x, 2) for x in C.flash] else .28
        J.append(f'tl.fromTo("#fl{k2}", {{opacity:0}}, {{opacity:{pk}, duration:.05}}, {max(tt-.04,0):.2f}); tl.to("#fl{k2}", {{opacity:0, duration:.3}}, {tt+.03:.2f});')
    for sh in C.shakes:
        for q in range(6):
            J.append(f'tl.to("#cam", {{x:{18*math.sin(q*2.3):.1f}, y:{14*math.cos(q*1.7):.1f}, duration:.06}}, {sh+q*.06:.2f});')
        J.append(f'tl.to("#cam", {{x:0, y:0, duration:.12}}, {sh+.38:.2f});')
    J.extend(C.J)
    J.append('window.__timelines = window.__timelines || {}; window.__timelines["main"] = tl;')
    P.append('</div>\n<script>\n' + '\n'.join(J) + '\n</script>\n</body></html>\n')
    d = f'{ROOT}/proj/{cid}'
    os.makedirs(f'{d}/assets', exist_ok=True)
    open(f'{d}/index.html', 'w').write(''.join(P))
    # enlaces a assets
    for f in [f'voz{num}.mp3', 'grain.png']:
        src = f'{ROOT}/assets/{f}'; dst = f'{d}/assets/{f}'
        if not os.path.exists(dst): os.symlink(src, dst)
    for c in clips:
        src = f'{ROOT}/clips/{c[0]}.mp4'; dst = f'{d}/assets/{c[0]}.mp4'
        if not os.path.exists(dst): os.symlink(src, dst)
    for f in ['hyperframes.json', 'package.json', 'meta.json']:
        subprocess.run(['cp', f'/home/claude/videos-historias/plantilla/{f}', d])
    json.dump({'dur': C.DUR, 'off': C.OFF, 'sfx': C.sfx, 'bg': bg, 'shakes': C.shakes}, open(f'{d}/info.json', 'w'))
    print(cid, 'dur', C.DUR, 'clips', len(bg), 'subs', len(groups), 'eventos', len(C.H))

if __name__ == '__main__':
    ids = sys.argv[1:] or [f'c{i}' for i in range(1, 10)]
    for cid in ids:
        build(cid, int(cid[1:]))
