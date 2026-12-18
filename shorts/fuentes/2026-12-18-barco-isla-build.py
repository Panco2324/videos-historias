import html, math, random
random.seed(7)
W,H=1080,1920
VOZ=51.54; DUR=52.0
segs=[(0.0,2.31,"Disfrazaron un barco de guerra de isla."),(2.75,3.45,"Y funcionó."),
(3.97,5.91,"56 metros de acero,"),(6.25,8.16,"escondidos bajo ramas de árbol."),
(8.73,10.97,"Marzo de 1942."),(11.57,12.96,"Japón invade Java,"),(13.18,14.47,"en la actual Indonesia,"),
(14.82,17.19,"y los barcos aliados reciben una orden:"),(17.65,18.78,"huir a Australia."),
(19.35,20.55,"El Abraham Crijnssen,"),(20.76,22.01,"un dragaminas holandés,"),(22.29,24.22,"no puede defenderse de los aviones."),
(24.66,26.23,"Y el cielo es de Japón."),(26.78,27.38,"Entonces,"),(27.59,30.56,"la tripulación corta ramas y cubre el barco entero."),
(31.01,32.16,"Lo que queda a la vista,"),(32.36,33.59,"lo pintan como roca."),(34.11,35.23,"Pero había un problema."),
(35.63,37.02,"Las islas no se mueven."),(37.54,38.39,"Así que de día,"),(38.57,39.85,"quietos junto a la costa."),
(40.29,41.98,"Y de noche, a toda máquina."),(42.49,44.95,"Los otros tres barcos de su grupo se perdieron."),
(45.41,46.94,"La isla llegó a Australia."),(47.39,49.53,"Fue el último barco en escapar de Java."),(49.98,51.4,"Todo porque sus marinos…")]
KEY=set("Disfrazaron barco isla. funcionó. 56 acero, ramas árbol. 1942. Java, Indonesia, orden: Australia. Crijnssen, dragaminas aviones. cielo Japón. Japón corta entero. roca. problema. islas mueven. día, quietos noche, máquina. tres perdieron. último escapar marinos…".split())
groups=[]
for s,e,t in segs:
    ws=t.split(); L=[len(w)+1 for w in ws]; tot=sum(L); c=s; tm=[]
    for w,l in zip(ws,L):
        d=(e-s)*l/tot; tm.append((w,c,c+d)); c+=d
    for i in range(0,len(tm),3):
        ch=tm[i:i+3]; groups.append((ch[0][1],ch[-1][2],ch))
clips=[("c01",3.9,2.3,1.0,1.14),("c02",6.2,2.48,1.2,1.0),("c03",8.68,2.85,1.0,1.12),("c04",11.53,3.25,1.15,1.0),
("c05",19.3,2.95,1.0,1.15),("c06",22.25,4.48,1.12,1.0),("c07",26.73,1.85,1.0,1.15),("c08",30.96,3.1,1.15,1.0),
("c09",34.06,3.43,1.0,1.1),("c10",37.49,2.76,1.1,1.0),("c11",40.25,2.2,1.0,1.1),("c12",42.45,2.92,1.1,1.0),
("c13",45.37,1.98,1.0,1.12),("c14",47.35,2.6,1.15,1.0)]
cuts=[3.9,6.2,8.68,11.53,14.78,19.3,22.25,26.73,28.55,30.96,34.06,37.49,40.25,42.45,45.37,47.35,49.95]

# ------- dibujo
def palm(h=150,c="#2f9d58",c2="#1c6b3c"):
    fr=""
    for a in (-170,-145,-115,-80,-50,-25,5):
        r=math.radians(a); x,y=78*math.cos(r),70*math.sin(r)
        fr+=f'<path d="M0 {-h} Q{x*.6:.0f} {-h+y*.9-22:.0f} {x:.0f} {-h+y+34:.0f} Q{x*.45:.0f} {-h+y*.5+6:.0f} 0 {-h} Z" fill="{c if a%2 else c2}" stroke="#0d3a22" stroke-width="2"/>'
    return f'<path d="M-7 0 Q8 {-h*.5:.0f} -4 {-h} L5 {-h} Q20 {-h*.5:.0f} 9 0 Z" fill="#8a5a32" stroke="#3d2410" stroke-width="2"/>'+fr
def branch(h=420,c="#2c8a4d",c2="#45b870"):
    o=f'<path d="M0 0 Q18 {-h/2} 0 {-h}" stroke="#6b4022" stroke-width="9" fill="none"/>'
    for i in range(9):
        y=-30-i*(h-30)/9; l=130-i*8
        for sg in (-1,1): o+=f'<path d="M4 {y:.0f} Q{sg*l*.45:.0f} {y-62:.0f} {sg*l} {y-46:.0f} Q{sg*l*.6:.0f} {y+6:.0f} 4 {y:.0f} Z" fill="{c if (i+sg)%4 else c2}" stroke="#0f4426" stroke-width="3"/>'
    return o
def bush(w=70,c="#2c8a4d",c2="#3fb169",c3="#1d6238"):
    o=""
    for dx,dy,r,k in ((-.45,-.22,.36,c3),(.45,-.2,.38,c3),(0,-.3,.5,c),(-.22,-.5,.32,c2),(.26,-.46,.3,c2),(0,-.72,.24,c)):
        o+=f'<circle cx="{dx*w:.0f}" cy="{dy*w:.0f}" r="{r*w:.0f}" fill="{k}"/>'
    for i in range(7):
        a=math.pi*(i+.5)/7; x,y=-math.cos(a)*w*.75,-math.sin(a)*w*.85
        o+=f'<path d="M{x*.5:.0f} {y*.5:.0f} Q{x:.0f} {y*.6:.0f} {x:.0f} {y:.0f} Q{x*.5:.0f} {y:.0f} {x*.5:.0f} {y*.5:.0f}" fill="{c2 if i%2 else c}"/>'
    return o
FOL=[("b",90,292,60),("p",150,290,130),("b",205,288,78),("b",300,284,86),("p",330,240,150),("b",385,205,82),("b",470,170,92),("p",500,150,140),("b",560,195,88),("p",625,235,160),("b",660,270,84),("b",740,282,80),("p",785,284,125),("b",850,280,66),("b",905,276,46)]
def hull(p,grey="#8d99a3",dark="#5d6973",rock=False):
    o=f'''<g><path d="M30 262 L975 240 L925 400 L110 400 Z" fill="{grey}" stroke="#222b33" stroke-width="6"/>
<path d="M92 360 L938 360 L925 400 L110 400 Z" fill="#7a2f2a"/><path d="M36 280 L970 258" stroke="{dark}" stroke-width="6"/>'''
    o+="".join(f'<circle cx="{200+i*70}" cy="312" r="11" fill="#26313a" stroke="{dark}" stroke-width="4"/>' for i in range(9))
    o+=f'''<rect x="330" y="186" width="330" height="66" fill="{grey}" stroke="#222b33" stroke-width="5"/>
<rect x="380" y="122" width="170" height="66" fill="{grey}" stroke="#222b33" stroke-width="5"/>'''
    o+="".join(f'<rect x="{394+i*38}" y="138" width="26" height="22" fill="#26313a"/>' for i in range(4))
    o+=f'''<path d="M585 188 L592 92 L650 92 L657 188 Z" fill="{dark}" stroke="#222b33" stroke-width="5"/><rect x="590" y="104" width="62" height="16" fill="#26313a"/>
<path d="M465 122 L465 10 M432 46 L498 46" stroke="#222b33" stroke-width="8"/><rect x="180" y="226" width="70" height="36" fill="{dark}" stroke="#222b33" stroke-width="5"/><path d="M182 240 L84 214" stroke="#222b33" stroke-width="12" stroke-linecap="round"/></g>'''
    return o
def fol(p):
    return "".join(f'<g transform="translate({x},{y})"><g class="{p}f">{palm(s) if k=="p" else bush(s)}</g></g>' for k,x,y,s in FOL)
def ship(p,x,y,s,f=True,extra=""):
    return f'<g transform="translate({x},{y}) scale({s})"><g id="{p}bob">{hull(p)}{extra}{fol(p) if f else ""}</g></g>'
def plane(p,x,y,s,c="#10181d"):
    return f'<g transform="translate({x},{y}) scale({s})"><g id="{p}" ><path d="M0 -70 Q12 -60 12 -26 L112 4 L112 24 L12 16 L8 62 L38 78 L38 90 L0 84 L-38 90 L-38 78 L-8 62 L-12 16 L-112 24 L-112 4 L-12 -26 Q-12 -60 0 -70 Z" fill="{c}"/><rect x="-36" y="-76" width="72" height="5" rx="2" fill="{c}" opacity=".6"/></g></g>'
def waves(p,y,cols,n=14):
    o=""
    for k,c in enumerate(cols):
        yy=y+k*70; d=f"M-240 {yy} "+"".join("q40 -26 80 0 t80 0 " for _ in range(n-4))+f"V1920 H-240 Z"
        o+=f'<g id="{p}w{k}"><path d="{d}" fill="{c}"/></g>'
    return o
def svg(i,body,defs=""): return f'<svg id="{i}" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">{defs}{body}</svg>'

SC=[]; J=["const tl=gsap.timeline({paused:true});"]; A=J.append
def scene(i,s,e,body,z=5): SC.append(f'<div id="{i}" class="clip sc" style="z-index:{z}" data-start="{s:.2f}" data-duration="{e-s:.2f}">{body}</div>\n')
def T(i,top,inner,cls=""): return f'<div id="{i}" class="t {cls}" style="top:{top}px">{inner}</div>'
def pop(sel,t,y=40): A(f'tl.fromTo("{sel}",{{opacity:0,scale:.7,y:{y}}},{{opacity:1,scale:1,y:0,duration:.28,ease:"back.out(1.9)"}},{t:.2f});')
def leaves(p,t,d=.9,each=None):
    A(f'tl.fromTo(".{p}f",{{scale:0,svgOrigin:"0 0"}},{{scale:1,svgOrigin:"0 0",duration:.32,ease:"back.out(2.2)",stagger:{{amount:{d},from:"random"}}}},{t:.2f});')
def shake(t,n,a):
    for k in range(n): A(f'tl.to("#cam",{{x:{a*math.sin(k*2.3):.1f},y:{a*math.cos(k*1.7):.1f},duration:.06}},{t+k*.06:.2f});')
    A(f'tl.to("#cam",{{x:0,y:0,duration:.1}},{t+n*.06:.2f});')
def drift(p,s,d,amp=80):
    for k in range(3): A(f'tl.fromTo("#{p}w{k}",{{x:{amp if k%2 else 0}}},{{x:{0 if k%2 else amp},duration:{d},ease:"none"}},{s});')
def bob(p,s,d): A(f'tl.fromTo("#{p}bob",{{y:-6,rotation:-.8,svgOrigin:"500 400"}},{{y:8,rotation:.9,svgOrigin:"500 400",duration:.95,yoyo:true,repeat:{max(1,int(d/.95))},ease:"sine.inOut"}},{s});')

# 1 gancho / 14 final
SKY='<defs><linearGradient id="sky{0}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#06232c"/><stop offset=".55" stop-color="#0f6d70"/><stop offset="1" stop-color="#ffb35c"/></linearGradient></defs>'
def seascene(p):
    b=f'<rect width="1080" height="1130" fill="url(#sky{p})"/><circle cx="800" cy="900" r="150" fill="#ffd98a"/><circle cx="800" cy="900" r="230" fill="#ffd98a" opacity=".22"/>'
    b+=f'<path d="M0 1080 Q120 1010 260 1060 T560 1070 V1130 H0 Z" fill="#0d4a4f" opacity=".7"/>'
    b+=plane(p+"pl",200,700,.75)
    b+=ship(p,40,690,1.0)+waves(p,1075,["#0e5a63","#0a434c","#072f37"])
    return svg(p+"svg",b,SKY.format(p))
scene("s1",0,3.9,seascene("a")+T("h1",190,'<b>BARCO DE GUERRA</b><b class="y big2">DISFRAZADO</b><b class="big2">DE ISLA</b>')+'<div id="ok" class="okst">¡Y FUNCIONÓ!</div>')
# en el cuadro 0 ya hay follaje: solo algunas ramas brotan
A('tl.fromTo(".af:nth-child(1)",{scale:1},{scale:1,duration:.1},0);')
sel=['1','4','6','9','12','13']
A('const af=document.querySelectorAll(".af"); [0,3,5,8,11,14].forEach((k,i)=>{tl.fromTo(af[k],{scale:0,svgOrigin:"0 0"},{scale:1,svgOrigin:"0 0",duration:.3,ease:"back.out(2.4)"},.25+i*.22);});')
bob("a",0,3.9); drift("a",0,3.9)
A('tl.fromTo("#apl",{x:-250,y:0,rotation:80},{x:1100,y:-60,rotation:84,duration:3.9,ease:"none"},0);')
A('tl.fromTo("#h1",{scale:1.06},{scale:1,duration:.5,ease:"power2.out"},0);')
A('tl.fromTo("#ok",{opacity:0,scale:3,rotation:-18},{opacity:1,scale:1,rotation:-7,duration:.16,ease:"power4.in"},2.72);'); shake(2.88,7,16)

# 2: plano con cota 56 m
blue=f'<g fill="none" stroke="#9fe8ff" stroke-width="5">'
b='<rect x="40" y="610" width="1000" height="590" rx="10" fill="#0b3f63" opacity=".93"/>'+"".join(f'<path d="M{40+i*50} 610 V1200" stroke="#5fb4dd" stroke-width="1" opacity=".35"/>' for i in range(21))+"".join(f'<path d="M40 {610+i*50} H1040" stroke="#5fb4dd" stroke-width="1" opacity=".35"/>' for i in range(12))
b+='<g transform="translate(90,680) scale(.9)" fill="none" stroke="#d8f5ff" stroke-width="6"><path class="bp" pathLength="1" d="M30 262 L975 240 L925 400 L110 400 Z"/><path class="bp" pathLength="1" d="M330 254 V186 H660 V246 M380 186 V122 H550 V186 M585 188 L592 92 L650 92 L657 188 M465 122 V10 M432 46 H498 M182 240 L84 214 M180 256 V226 H250 V254"/></g>'
b+='<g id="dim" stroke="#ffc629" stroke-width="7"><path d="M118 1120 H966 M118 1090 V1150 M966 1090 V1150"/><path d="M118 1120 l28 -16 v32 Z M966 1120 l-28 -16 v32 Z" fill="#ffc629"/></g>'
scene("s2",3.9,6.2,svg("s2v",b)+T("m56",250,'<b class="num y"><i id="n56">0</i> m</b><em>DE ACERO</em>'))
A('tl.fromTo(".bp",{attr:{"stroke-dasharray":"1 1","stroke-dashoffset":1}},{attr:{"stroke-dashoffset":0},duration:1.1,ease:"power1.inOut"},3.95);')
A('tl.fromTo("#dim",{scaleX:0,svgOrigin:"542 1120"},{scaleX:1,svgOrigin:"542 1120",duration:.8,ease:"power3.out"},4.2);')
A('const n5={v:0};tl.to(n5,{v:56,duration:1,ease:"power2.out",onUpdate:()=>{document.getElementById("n56").textContent=Math.round(n5.v)}},4.0);')
# 3: cortina de ramas
b=""
for i in range(24):
    x=(i%6)*205+(i//6%2)*100-10+random.randint(-40,40); y=800+(i//6)*140+random.randint(-40,40)
    b+=f'<g transform="translate({x},{y}) rotate({random.randint(-75,75)})"><g class="cf">{branch(400,*random.choice([("#2c8a4d","#45b870"),("#1f6b3b","#2f9d58"),("#4f8f2e","#79b83f")]))}</g></g>'
scene("s3",6.2,8.68,svg("s3v",b)+T("hid",240,'<b>ESCONDIDOS</b><em class="y">BAJO RAMAS</em>'))
A('tl.fromTo(".cf",{opacity:0,y:-900,rotation:50},{opacity:1,y:0,rotation:0,duration:.6,ease:"power2.out",stagger:.04},6.22);'); pop("#hid",6.3)
A('tl.to(".cf",{rotation:5,duration:.5,yoyo:true,repeat:2,ease:"sine.inOut"},7.5);')
# 4: bitácora fecha
b='<g id="log"><rect x="120" y="560" width="840" height="600" rx="16" fill="#5b3a22"/><rect x="150" y="585" width="390" height="550" fill="#f1e4c3"/><rect x="540" y="585" width="390" height="550" fill="#e9d9b2"/><path d="M540 585 V1135" stroke="#a98e5c" stroke-width="6"/>'+"".join(f'<path d="M175 {650+i*52} H515 M565 {650+i*52} H905" stroke="#b9a473" stroke-width="3"/>' for i in range(9))+'<text x="345" y="880" font-family="Bops" font-size="104" fill="#1f3a44" text-anchor="middle">MARZO</text><text x="735" y="890" font-family="Bops" font-size="134" fill="#b3261e" text-anchor="middle" id="yr">1939</text></g>'
scene("s4",8.68,11.53,svg("s4v",b)+T("bk",300,'<b>SEGUNDA GUERRA</b><em class="y">MUNDIAL</em>'))
A('tl.fromTo("#s4v",{y:900},{y:0,duration:.5,ease:"back.out(1.3)"},8.7);tl.fromTo("#log",{rotation:10,svgOrigin:"540 860"},{rotation:-3,svgOrigin:"540 860",duration:.7},8.7);'); pop("#bk",8.9)
A('const yv={v:1939};tl.to(yv,{v:1942,duration:1.2,ease:"none",onUpdate:()=>{document.getElementById("yr").textContent=Math.round(yv.v)}},9.1);')
# 5: Java con flechas
JAVA="M130 900 Q150 860 210 868 L270 880 Q330 868 380 890 L470 902 Q520 880 560 872 Q600 900 660 912 L760 918 Q830 920 905 960 Q890 1000 800 992 L690 985 Q600 990 520 972 L400 962 Q300 960 230 936 Q160 930 130 900 Z"
b=f'<rect x="50" y="590" width="980" height="610" rx="40" fill="#0b3b46" opacity=".9"/><path id="jv" d="{JAVA}" fill="#3fb169" stroke="#eafff0" stroke-width="6"/>'
for k,(x,yy) in enumerate(((240,850),(470,860),(700,890))): b+=f'<g class="ar"><path d="M{x} {yy-210} q40 90 20 130 l-34 -6 l58 74 l30 -90 l-28 8 q16 -70 -10 -126 Z" fill="#ff5a3c" stroke="#3b0b04" stroke-width="5"/></g>'
b+='<text x="520" y="952" font-family="Bops" font-size="76" fill="#06232c" text-anchor="middle">JAVA</text><g id="idn"><rect x="270" y="1060" width="540" height="90" rx="45" fill="#ffc629"/><text x="540" y="1125" font-family="Bops" font-size="58" fill="#06232c" text-anchor="middle">HOY, INDONESIA</text></g>'
scene("s5",11.53,14.78,svg("s5v",b)+T("inv",300,'<b>JAPÓN INVADE</b><b class="y big2">JAVA</b>')); pop("#inv",11.58)
A('tl.fromTo("#jv",{opacity:0},{opacity:1,duration:.3},11.55);tl.fromTo(".ar",{y:-260,opacity:0},{y:0,opacity:1,duration:.35,ease:"power3.in",stagger:.18},11.8);tl.fromTo("#idn",{opacity:0,y:60},{opacity:1,y:0,duration:.3,ease:"back.out(2)"},13.2);'); shake(12.3,6,9)
# 6: lámpara de señales
b='<rect width="1080" height="1920" fill="#071c26"/><g id="beam"><path d="M540 860 L-300 300 L-300 1500 Z" fill="#fff2b0" opacity=".35"/><path d="M540 860 L1380 300 L1380 1500 Z" fill="#fff2b0" opacity=".35"/></g><g><rect x="516" y="1040" width="48" height="180" fill="#3d4a52"/><path d="M400 1200 H680 V1230 H400 Z" fill="#3d4a52"/><circle cx="540" cy="880" r="190" fill="#56666f" stroke="#1a2329" stroke-width="10"/><circle id="lens" cx="540" cy="880" r="150" fill="#fff6cf"/><g id="shut">'+"".join(f'<rect class="sh" x="395" y="{738+i*48}" width="290" height="46" fill="#26323a" stroke="#11191e" stroke-width="3"/>' for i in range(6))+'</g><circle cx="540" cy="880" r="165" fill="none" stroke="#1a2329" stroke-width="32"/></g>'
scene("s6",14.78,17.25,svg("s6v",b)+T("ord",250,'<em>LOS BARCOS ALIADOS</em><em class="y">RECIBEN UNA ORDEN</em>'))
pop("#ord",14.85); t=15.0
for d in (.3,.12,.35,.12,.4,.12,.35):
    if t+d>17.1: break
    A(f'tl.set(".sh",{{opacity:.06}},{t:.2f});tl.set("#beam",{{opacity:1}},{t:.2f});tl.set(".sh",{{opacity:1}},{t+d:.2f});tl.set("#beam",{{opacity:0}},{t+d:.2f});'); t+=d+.12
A('tl.set("#beam",{opacity:0},14.78);')
# 7: ruta en la carta
b='<rect width="1080" height="1920" fill="#e9dcb8"/>'+"".join(f'<path d="M{i*120} 0 V1920 M0 {i*120} H1080" stroke="#c9b582" stroke-width="3"/>' for i in range(17))
b+='<g transform="translate(60,160) scale(.55)"><path d="'+JAVA+'" fill="#3f8f5d" stroke="#1f3a2a" stroke-width="8"/></g><path d="M560 690 l50 8 l30 -10 l20 18 l-60 14 Z M680 696 l70 -8 l40 16 l-90 14 Z M820 690 l60 6 l-20 20 l-40 -4 Z" fill="#3f8f5d" stroke="#1f3a2a" stroke-width="4"/><text x="330" y="610" font-family="Bops" font-size="64" fill="#1f3a2a" text-anchor="middle">JAVA</text>'
b+='<path d="M560 1920 L540 1420 Q520 1260 620 1190 Q700 1150 760 1080 Q800 1020 870 1010 Q930 960 1000 980 L1080 940 V1920 Z" fill="#d08a3e" stroke="#5b3410" stroke-width="8"/><text x="850" y="1200" font-family="Bops" font-size="58" fill="#5b3410" text-anchor="middle">AUSTRALIA</text>'
b+='<path id="rt" d="M500 690 Q560 760 600 740 Q640 800 520 920 Q430 1040 520 1250" fill="none" stroke="#b3261e" stroke-width="12" stroke-dasharray="26 18"/><rect id="rtm" x="400" y="690" width="330" height="600" fill="none"/><g id="xx"><path d="M496 1226 l48 48 m0 -48 l-48 48" stroke="#b3261e" stroke-width="16"/></g>'
b+='<defs><clipPath id="rc"><rect id="rcr" x="380" y="680" width="400" height="600"/></clipPath></defs>'
b=b.replace('<path id="rt"','<g clip-path="url(#rc)"><path id="rt"',1).replace('stroke-dasharray="26 18"/>','stroke-dasharray="26 18"/></g>',1)
scene("s7",17.25,19.3,svg("s7v",b)+T("hui",230,'<b class="ink">ORDEN: HUIR</b><b class="red big3">A AUSTRALIA</b>'))
pop("#hui",17.3); A('tl.fromTo("#rcr",{attr:{height:0}},{attr:{height:600},duration:1.1,ease:"power1.inOut"},17.5);tl.fromTo("#xx",{opacity:0,scale:3,svgOrigin:"520 1250"},{opacity:1,scale:1,svgOrigin:"520 1250",duration:.2,ease:"power3.in"},18.55);')
A('tl.fromTo("#s7v",{scale:1.0},{scale:1.08,duration:2,ease:"none"},17.25);')
# 8: salvavidas con nombre
b='<g id="ring"><circle cx="540" cy="880" r="255" fill="none" stroke="#f7f3e8" stroke-width="120"/>'+"".join(f'<path d="M540 880 m-255 0" /><path d="M{540+195*math.cos(a-.24):.0f} {880+195*math.sin(a-.24):.0f} L{540+315*math.cos(a-.2):.0f} {880+315*math.sin(a-.2):.0f} A315 315 0 0 1 {540+315*math.cos(a+.2):.0f} {880+315*math.sin(a+.2):.0f} L{540+195*math.cos(a+.24):.0f} {880+195*math.sin(a+.24):.0f} Z" fill="#e2532f"/>' for a in (.785,2.356,3.927,5.498))+'<circle cx="540" cy="880" r="318" fill="none" stroke="#1a2329" stroke-width="6"/><circle cx="540" cy="880" r="193" fill="none" stroke="#1a2329" stroke-width="6"/></g>'
b+='<g id="mini">'+ship("m",330,770,.42,False)+'</g>'
scene("s8",19.3,22.25,svg("s8v",b)+T("nm",210,'<b>ABRAHAM</b><b class="y big3">CRIJNSSEN</b>')+T("dr",1140,'<em class="pill">DRAGAMINAS HOLANDÉS</em>'))
pop("#nm",19.35); pop("#dr",20.75)
A('tl.fromTo("#ring",{scale:0,rotation:-200,svgOrigin:"540 880"},{scale:1,rotation:0,svgOrigin:"540 880",duration:.7,ease:"back.out(1.4)"},19.32);tl.to("#ring",{rotation:25,svgOrigin:"540 880",duration:2.2,ease:"none"},20.05);tl.fromTo("#mini",{opacity:0,x:-120},{opacity:1,x:0,duration:.5},19.8);'); bob("m",19.8,2.4)
# 9: aviones + mira
b="".join(plane(f"pn{k}",x,y,s) for k,(x,y,s) in enumerate(((540,640,1.5),(270,800,1.1),(810,800,1.1),(120,960,.8),(960,960,.8))))
b+='<g id="sight" fill="none" stroke="#ff4a2e" stroke-width="9"><circle cx="540" cy="1060" r="135"/><path d="M540 890 V990 M540 1130 V1230 M370 1060 H470 M610 1060 H710"/></g><g id="tiny">'+ship("ti",440,985,.2,False)+'</g>'
scene("s9",22.25,26.73,svg("s9v",b)+T("nod",230,'<b>SIN DEFENSA</b><em class="y">CONTRA LOS AVIONES</em>')+T("sk",230,'<b>EL CIELO</b><b class="rd">ERA DE JAPÓN</b>'))
pop("#nod",22.35); A('tl.to("#nod",{opacity:0,duration:.15},24.45);'); pop("#sk",24.65)
A('tl.set("#sk",{opacity:0},22.25);')
for k in range(5): A(f'tl.fromTo("#pn{k}",{{y:{900+k*60}}},{{y:{-30 if k else 0},duration:.9,ease:"power2.out"}},{22.35+k*.12:.2f});tl.to("#pn{k}",{{y:-1100,duration:1.7,ease:"power2.in"}},{24.9+k*.06:.2f});')
A('tl.fromTo("#sight",{scale:2.6,opacity:0,svgOrigin:"540 1060"},{scale:1,opacity:1,svgOrigin:"540 1060",duration:.5,ease:"power3.out"},23.3);tl.to("#sight",{opacity:.25,duration:.15,yoyo:true,repeat:9},23.9);'); shake(24.68,7,12)
# 10: machete
b='<path id="cutl" d="M80 1150 L1000 620" stroke="#ffffff" stroke-width="16" stroke-linecap="round" pathLength="1"/><g id="mach"><path d="M0 0 L420 -60 Q470 -50 455 -10 L20 46 Z" fill="#dfe7ea" stroke="#222b33" stroke-width="7"/><rect x="-170" y="-6" width="185" height="50" rx="16" fill="#6b4022" stroke="#2a160a" stroke-width="7"/></g><g id="fall1" transform="translate(760,620)"><g id="fl1">'+palm(170)+'</g></g><g transform="translate(330,700)"><g id="fl2">'+branch(380)+'</g></g>'
scene("s10",26.73,28.55,svg("s10v",b)+T("ent",260,'<b>CORTAN</b><b class="y big2">RAMAS</b>')); pop("#ent",27.5)
A('tl.fromTo("#mach",{x:-200,y:1500,rotation:-70},{x:640,y:800,rotation:20,duration:.35,ease:"power4.in"},27.2);tl.to("#mach",{x:1300,y:500,duration:.3},27.6);tl.fromTo("#cutl",{attr:{"stroke-dasharray":"1 1","stroke-dashoffset":1}},{attr:{"stroke-dashoffset":0},duration:.15},27.5);tl.to("#cutl",{opacity:0,duration:.3},27.75);')
A('tl.fromTo("#fl1",{y:0},{y:900,rotation:140,duration:.9,ease:"power2.in"},27.6);tl.fromTo("#fl2",{y:0},{y:900,rotation:-120,duration:.95,ease:"power2.in"},27.65);')
# 11: vista cenital: barco cubierto
b='<rect width="1080" height="1920" fill="#0c6a73"/>'+"".join(f'<path d="M{(i*173)%1000} {520+(i*97)%760} q30 -16 60 0 t60 0" stroke="#3fa6aa" stroke-width="6" fill="none"/>' for i in range(18))
b+='<g id="top"><path d="M540 560 Q660 690 660 860 V1120 Q660 1210 600 1220 H480 Q420 1210 420 1120 V860 Q420 690 540 560 Z" fill="#8d99a3" stroke="#222b33" stroke-width="8"/><rect x="470" y="820" width="140" height="190" fill="#b4bec6" stroke="#222b33" stroke-width="6"/><circle cx="540" cy="1080" r="38" fill="#5d6973" stroke="#222b33" stroke-width="6"/><circle cx="540" cy="730" r="32" fill="#5d6973" stroke="#222b33" stroke-width="6"/><path d="M540 730 V640" stroke="#222b33" stroke-width="12"/>'
pts=[(540,640),(490,720),(600,720),(440,800),(540,800),(640,800),(430,900),(520,890),(620,900),(450,1000),(560,990),(650,1000),(430,1090),(530,1090),(630,1090),(470,1180),(570,1190)]
b+="".join(f'<g transform="translate({x},{y+50})"><g class="tf">{bush(86)}</g></g>' for x,y in pts)+'</g>'
scene("s11",28.55,30.96,svg("s11v",b)+T("cov",230,'<b>BARCO ENTERO</b><b class="y big2">CUBIERTO</b>')); pop("#cov",28.65); leaves("t",28.7,1.35)
A('tl.fromTo("#top",{rotation:-9,svgOrigin:"540 900"},{rotation:7,svgOrigin:"540 900",duration:2.4,ease:"none"},28.55);')
# 12: rodillo que pinta roca
rk="".join(f'<path d="M{x} {y} l{60+(x*7)%50} {-20-(y%30)} l{40+(x%40)} 50 l-50 {40+(y%25)} l-70 -14 Z" fill="{c}" stroke="#3d3427" stroke-width="4"/>' for x,y,c in [(60+(i%8)*125+(i//8)*50,760+(i//8)*115,["#8c7d66","#6f6350","#a39378","#5c5243"][(i*3+i//8)%4]) for i in range(32)])
b='<defs><clipPath id="pc"><rect id="pcr" x="-200" y="660" width="0" height="520"/></clipPath><clipPath id="hc"><path d="M0 690 H1080 V1170 H0 Z"/></clipPath></defs><g clip-path="url(#hc)"><rect x="0" y="690" width="1080" height="480" fill="#8d99a3"/>'+"".join(f'<circle cx="{150+i*195}" cy="860" r="40" fill="#26313a" stroke="#5d6973" stroke-width="12"/>' for i in range(5))+'<path d="M0 1000 H1080" stroke="#5d6973" stroke-width="8"/><g clip-path="url(#pc)"><rect x="0" y="690" width="1080" height="480" fill="#776a55"/>'+rk+'</g></g><path d="M0 690 H1080 M0 1170 H1080" stroke="#222b33" stroke-width="10"/><g id="roll"><rect x="-40" y="670" width="80" height="520" rx="30" fill="#a39378" stroke="#3d3427" stroke-width="8"/><path d="M0 1190 V1240 H120 V1330" stroke="#333" stroke-width="18" fill="none"/></g>'
scene("s12",30.96,34.06,svg("s12v",b)+T("rk",250,'<b>PINTADO COMO</b><b class="y big2">ROCA</b>')); pop("#rk",32.3)
A('tl.fromTo("#roll",{x:-80},{x:1200,duration:2.3,ease:"sine.inOut"},31.15);tl.fromTo("#pcr",{attr:{width:120}},{attr:{width:1400},duration:2.3,ease:"sine.inOut"},31.15);')
# 13: binoculares
b='<defs><mask id="bm"><rect width="1080" height="1920" fill="#fff"/><circle cx="330" cy="860" r="330" fill="#000"/><circle cx="750" cy="860" r="330" fill="#000"/></mask></defs><g id="isl">'+ship("z",250,600,.6)+'<path d="M200 842 H900" stroke="#eafcff" stroke-width="12" stroke-dasharray="60 26"/></g><rect width="1080" height="1920" fill="#04090b" mask="url(#bm)"/><path d="M540 720 V1000 M400 860 H680" stroke="#ffc629" stroke-width="5"/>'+"".join(f'<path d="M{420+i*40} 845 V875" stroke="#ffc629" stroke-width="4"/>' for i in range(7))
b+='<g id="qm"><text x="860" y="760" font-family="Bops" font-size="240" fill="#ffc629" stroke="#04090b" stroke-width="10">?</text></g>'
scene("s13",34.06,37.49,svg("s13v",b)+T("pr",230,'<b>UN PROBLEMA…</b>')+T("mv",200,'<b>LAS ISLAS</b><b class="y big3">NO SE MUEVEN</b>'))
pop("#pr",34.12); A('tl.to("#pr",{opacity:0,duration:.12},35.45);tl.set("#mv",{opacity:0},34.06);tl.fromTo("#mv",{opacity:0,scale:2.2},{opacity:1,scale:1,duration:.16,ease:"power4.in"},35.6);tl.fromTo("#isl",{x:-420},{x:330,duration:3.4,ease:"none"},34.06);tl.fromTo("#qm",{opacity:0,y:60},{opacity:1,y:0,duration:.25,ease:"back.out(3)"},35.9);'); shake(35.75,12,26); bob("z",34.06,3.4)
# 14: de día quieto con ancla
b='<circle id="sun" cx="900" cy="640" r="85" fill="#ffd95a"/><g id="sr" stroke="#ffd95a" stroke-width="12" stroke-linecap="round">'+"".join(f'<path d="M{900+115*math.cos(i*.785):.0f} {640+115*math.sin(i*.785):.0f} L{900+155*math.cos(i*.785):.0f} {640+155*math.sin(i*.785):.0f}"/>' for i in range(8))+'</g>'
b+='<g id="anc" fill="none" stroke="#1a2329" stroke-width="16"><path d="M300 400 V1060" stroke-dasharray="20 12"/><circle cx="300" cy="1082" r="20"/><path d="M300 1102 V1210 M255 1130 H345 M225 1160 Q300 1260 375 1160"/></g>'+ship("d",120,600,.82)
scene("s14",37.49,40.25,svg("s14v",b)+T("dia",230,'<b>DE DÍA:</b><b class="y big2">QUIETOS</b>')); pop("#dia",37.55)
A('tl.fromTo("#anc",{y:-700},{y:0,duration:.5,ease:"bounce.out"},38.5);tl.fromTo("#sr",{rotation:0,svgOrigin:"900 640"},{rotation:90,svgOrigin:"900 640",duration:2.8,ease:"none"},37.49);'); bob("d",37.49,2.7)
# 15: telégrafo de máquinas
tx=""
for a,n in ((-150,"ALTO"),(-110,"LENTO"),(-70,"MEDIA"),(-30,"TODA")):
    r=math.radians(a); tx+=f'<text transform="translate({540+205*math.cos(r):.0f},{930+205*math.sin(r):.0f}) rotate({a+90})" font-family="Bops" font-size="36" fill="{"#b3261e" if n=="TODA" else "#1f2a30"}" text-anchor="middle">{n}</text><path d="M{540+120*math.cos(r+.35):.0f} {930+120*math.sin(r+.35):.0f} L{540+270*math.cos(r+.35):.0f} {930+270*math.sin(r+.35):.0f}" stroke="#1f2a30" stroke-width="5"/>'
b='<g id="tele"><path d="M480 1180 L600 1180 L640 1240 H440 Z" fill="#9c7422"/><circle cx="540" cy="930" r="305" fill="#c9992f" stroke="#4d3706" stroke-width="10"/><circle cx="540" cy="930" r="268" fill="#f4ecd4" stroke="#4d3706" stroke-width="6"/>'+tx+'<g id="lev"><path d="M532 930 L540 700 L548 930 Z" fill="#b3261e" stroke="#4a0c08" stroke-width="4"/></g><circle cx="540" cy="930" r="34" fill="#c9992f" stroke="#4d3706" stroke-width="8"/></g>'
scene("s15",40.25,42.45,svg("s15v",b)+T("noc",210,'<b>DE NOCHE:</b><b class="y big3">A TODA MÁQUINA</b>')); pop("#noc",40.3)
A('tl.fromTo("#tele",{scale:.5,opacity:0,svgOrigin:"540 930"},{scale:1,opacity:1,svgOrigin:"540 930",duration:.3,ease:"back.out(1.7)"},40.3);tl.fromTo("#lev",{rotation:-60,svgOrigin:"540 930"},{rotation:60,svgOrigin:"540 930",duration:.5,ease:"back.out(2)"},41.1);'); shake(41.5,9,10)
# 16: tres barcos se hunden
b=""
for k,x in enumerate((20,370,720)): b+=f'<g transform="translate({x},780)"><g id="sk{k}"><g transform="scale(.34)">{hull("k")}</g></g><g id="xk{k}"><path d="M90 10 L250 150 M250 10 L90 150" stroke="#ff4a2e" stroke-width="22" stroke-linecap="round"/></g></g>'
b+='<g id="sea16"><path d="M-100 935 '+"q40 -20 80 0 t80 0 "*8+'V1920 H-100 Z" fill="#0a1a20" opacity=".9"/></g>'
scene("s16",42.45,45.37,svg("s16v",b)+T("per",230,'<b>LOS OTROS 3</b><b class="rd big3">SE PERDIERON</b>')); pop("#per",42.5)
for k in range(3): A(f'tl.to("#sk{k}",{{y:260,rotation:{-24 if k%2 else 20},duration:1.3,ease:"power2.in"}},{42.9+k*.4:.2f});tl.to("#sk{k}",{{opacity:0,duration:.4}},{43.8+k*.4:.2f});tl.fromTo("#xk{k}",{{opacity:0,scale:2.5}},{{opacity:1,scale:1,duration:.15,ease:"power3.in"}},{43.1+k*.45:.2f});')
A('tl.fromTo("#sea16",{x:0},{x:80,duration:2.9,ease:"none"},42.45);')
# 17: llegada
b=ship("e",100,560,.86)+waves("e",905,["#0e7f8a","#0a626c","#084b54"])
b+='<g id="sgn"><rect x="720" y="900" width="18" height="300" fill="#6b4022"/><path d="M560 880 H960 L1030 945 L960 1010 H560 Z" fill="#ffc629" stroke="#2a160a" stroke-width="8"/><text x="775" y="966" font-family="Bops" font-size="58" fill="#06232c" text-anchor="middle">AUSTRALIA</text></g>'
scene("s17",45.37,47.35,svg("s17v",b)+T("lle",230,'<b class="big2">¡LA ISLA</b><b class="y big2">LLEGÓ!</b>')); pop("#lle",45.45)
A('tl.fromTo("#s17v > g:first-of-type",{x:-900},{x:100,duration:1,ease:"power2.out"},45.37);tl.fromTo("#sgn",{y:500},{y:0,duration:.4,ease:"back.out(1.6)"},45.9);'); drift("e",45.37,2); shake(46.0,6,12)
# 18: ultimo en escapar: puerta que se cierra
b='<g id="gl"><rect x="-40" y="600" width="540" height="620" fill="#26323a" stroke="#0c1216" stroke-width="10"/>'+"".join(f'<rect x="-20" y="{630+i*96}" width="490" height="66" fill="#34434d"/>' for i in range(6))+'</g><g id="gr"><rect x="580" y="600" width="540" height="620" fill="#26323a" stroke="#0c1216" stroke-width="10"/>'+"".join(f'<rect x="610" y="{630+i*96}" width="490" height="66" fill="#34434d"/>' for i in range(6))+'</g><g id="esc">'+ship("y",330,720,.42)+'</g><g id="pst"><rect x="270" y="800" width="540" height="170" rx="20" fill="#b3261e" stroke="#fff" stroke-width="10"/><text x="540" y="918" font-family="Bops" font-size="92" fill="#fff" text-anchor="middle">JAVA CAE</text></g>'
scene("s18",47.35,49.95,svg("s18v",b)+T("ult",230,'<b class="y big2">EL ÚLTIMO</b><em>EN ESCAPAR DE JAVA</em>')); pop("#ult",47.45)
A('tl.fromTo("#gl",{x:-420},{x:40,duration:1.2,ease:"power2.in"},47.5);tl.fromTo("#gr",{x:420},{x:-40,duration:1.2,ease:"power2.in"},47.5);tl.fromTo("#esc",{scale:.8,svgOrigin:"540 900"},{scale:3,svgOrigin:"540 900",duration:1.15,ease:"power2.in"},47.45);tl.fromTo("#ybob",{y:0},{y:900,duration:1.15,ease:"power3.in"},47.5);tl.fromTo("#pst",{opacity:0,scale:2.6,svgOrigin:"540 885"},{opacity:1,scale:1,svgOrigin:"540 885",duration:.16,ease:"power4.in"},48.75);'); shake(48.7,8,18)
# 19 bucle
scene("s19",49.95,DUR,seascene("q")+T("fin",190,'<b>TODO PORQUE</b><b class="y big3">SUS MARINOS…</b>'))
pop("#fin",50.0); bob("q",49.95,2); drift("q",49.95,2.05); A('tl.fromTo("#qpl",{x:-600,rotation:80},{x:-250,rotation:80,duration:2.05,ease:"none"},49.95);')

CSS='''@font-face{font-family:"Bops";src:url(assets/bops.woff2)}@font-face{font-family:"Barl";src:url(assets/barlow.woff2);font-weight:900}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#06232c}
#root{position:relative;width:1080px;height:1920px;background:#06232c;font-family:"Barl",sans-serif;overflow:hidden}
#cam{position:absolute;inset:0;z-index:1}.bg{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:2}
.sc{position:absolute;inset:0;z-index:5}.shade{position:absolute;inset:0;z-index:4;background:linear-gradient(180deg,rgba(3,18,24,.75) 0%,rgba(3,18,24,.2) 36%,rgba(3,18,24,.1) 55%,rgba(3,18,24,.5) 72%,rgba(3,18,24,.65) 100%)}
.low{position:absolute;left:0;right:0;bottom:0;height:720px;z-index:8;background:linear-gradient(180deg,rgba(3,18,24,0),rgba(3,18,24,.42) 40%)}
.t{position:absolute;left:30px;right:30px;text-align:center}.t b{display:block;font-family:"Bops";font-weight:400;font-size:102px;line-height:1.06;color:#fff;-webkit-text-stroke:12px #04161c;paint-order:stroke fill}
.t .big2{font-size:146px}.t .big3{font-size:124px}.t .y{color:#ffc629}.t .rd{color:#ff6a4d}.t .num{font-size:240px}.t i{font-style:normal}
.t em{display:block;font-style:normal;font-family:"Bops";font-size:84px;line-height:1.1;color:#fff;-webkit-text-stroke:10px #04161c;paint-order:stroke fill}.t em.y{color:#ffc629}
.t em.pill{display:inline-block;font-size:60px;background:#ffc629;color:#06232c;-webkit-text-stroke:0;padding:10px 40px;border-radius:14px}
.t .ink{color:#1f3a44;-webkit-text-stroke:0}.t .red{color:#b3261e;-webkit-text-stroke:0}
.okst{position:absolute;left:120px;right:120px;top:1000px;text-align:center;font-family:"Bops";font-size:112px;color:#06232c;background:#ffc629;border:10px solid #06232c;border-radius:18px;padding:12px 0;opacity:0}
.cap{position:absolute;left:40px;right:40px;top:1290px;z-index:9;display:flex;flex-wrap:wrap;justify-content:center;gap:4px 0}
.cap span{display:inline-block;padding:0 13px;font-weight:900;line-height:1.08;color:#fff;text-transform:uppercase;-webkit-text-stroke:12px #04161c;paint-order:stroke fill}.cap span.k{color:#ffc629}
.flash{position:absolute;inset:0;z-index:10;background:#eafff6;opacity:0}'''
P=[f'<!doctype html><html lang="es"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/><script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>{CSS}</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">\n<audio id="voz" class="clip" src="assets/voz.mp3" data-start="0" data-duration="{VOZ}" data-volume="1"></audio><audio id="sfx" class="clip" src="assets/sfx.wav" data-start="0" data-duration="{DUR}" data-volume="0.45"></audio>\n<div id="cam">\n']
for i,(f,s,d,a,z) in enumerate(clips):
    P.append(f'<video id="bg{i}" class="clip bg" src="assets/{f}.mp4" data-start="{s}" data-duration="{d}" data-media-start="0" muted playsinline></video>\n')
    A(f'tl.fromTo("#bg{i}",{{scale:{a}}},{{scale:{z},duration:{d},ease:"none"}},{s});')
P.append(f'<div id="shade" class="clip shade" data-start="0" data-duration="{DUR}"></div>\n'+"".join(SC)+f'</div><div id="low" class="clip low" data-start="0" data-duration="{DUR}"></div>\n')
for k,t in enumerate(cuts):
    P.append(f'<div id="fl{k}" class="clip flash" data-start="{t-.05:.2f}" data-duration=".45"></div>\n')
    A(f'tl.fromTo("#fl{k}",{{opacity:0}},{{opacity:.5,duration:.05}},{t-.04:.2f});tl.to("#fl{k}",{{opacity:0,duration:.25}},{t+.02:.2f});')
for i,(gs,ge,ch) in enumerate(groups):
    nx=groups[i+1][0] if i+1<len(groups) else DUR
    gd=(min(ge+.15,nx) if i+1<len(groups) else DUR)-gs
    n=sum(len(w) for w,_,_ in ch); fs=118 if n<=12 else(104 if n<=17 else 88)
    P.append(f'<div id="g{i}" class="clip cap" style="font-size:{fs}px" data-start="{gs:.2f}" data-duration="{gd:.2f}">'+"".join(f'<span id="g{i}w{j}" class="{"k" if w in KEY else ""}">{html.escape(w)}</span>' for j,(w,a,b) in enumerate(ch))+'</div>\n')
    if i:
        for j,(w,a,b) in enumerate(ch): A(f'tl.fromTo("#g{i}w{j}",{{opacity:0,y:36,rotation:-6}},{{opacity:1,y:0,rotation:0,duration:.18,ease:"back.out(2.4)"}},{a:.2f});')
A('window.__timelines=window.__timelines||{};window.__timelines["main"]=tl;')
P.append("</div><script>\n"+"\n".join(J)+"\n</script></body></html>")
open("/home/claude/short/index.html","w").write("".join(P)); print(len(groups),DUR)
