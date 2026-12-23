import html, math, random
random.seed(23)
VOZ=52.04; DUR=52.64
segs=[(0.0,2.86,"Un taladro hizo desaparecer un lago entero."),(3.42,6.34,"Con un agujero de apenas 36 centímetros."),
(6.88,8.61,"Luisiana, Estados Unidos,"),(8.90,11.43,"20 de noviembre de 1980."),(11.98,14.51,"En el lago Peigneur, de 3 metros de hondo,"),
(14.78,17.27,"una plataforma perforaba buscando petróleo."),(17.77,18.92,"Pero había un problema."),
(19.41,23.99,"Debajo había una mina de sal gigante, con 55 mineros adentro."),(24.54,25.79,"El taladro la perforó."),
(26.27,30.30,"El lago empezó a caer dentro de la mina y se formó un remolino enorme."),(30.74,34.46,"Se tragó la plataforma, 11 barcazas y parte de una isla."),
(34.92,38.79,"Un canal corrió al revés y creó la cascada más alta de Luisiana."),(39.24,42.47,"De la mina salieron chorros de agua de 120 metros."),
(42.95,43.72,"¿Y los mineros?"),(44.13,45.71,"Salieron los 55."),(46.01,46.84,"Nadie murió."),(47.34,50.01,"El lago de 3 metros quedó con 60 de hondo."),(50.45,51.95,"Y todo empezó cuando…")]
KEY=set("taladro desaparecer lago entero. 36 centímetros. Luisiana, 1980. Peigneur, 3 metros petróleo. problema. mina sal 55 perforó. caer remolino enorme. tragó plataforma, 11 barcazas isla. revés cascada alta 120 metros. ¿Y mineros? Nadie murió. 60 hondo. todo empezó".split())
WT={"36":9,"20":7,"1980.":22,"3":5,"55":15,"11":5,"120":16,"60":8}
groups=[]
for s,e,t in segs:
    ws=t.split(); L=[WT.get(w,len(w)+1) for w in ws]; tot=sum(L); c=s; tm=[]
    for w,l in zip(ws,L):
        d=(e-s)*l/tot; tm.append((w,c,c+d)); c+=d
    for i in range(0,len(tm),3):
        ch=tm[i:i+3]; groups.append((ch[0][1],ch[-1][2],ch))
# (archivo, inicio, duración, zoom de, zoom a)
clips=[("k1",8.75,2.95,1.0,1.14),("k2",14.65,1.45,1.15,1.0),("k3",16.1,1.4,1.0,1.1),("k4",19.2,2.2,1.0,1.15),("k5",26.0,1.8,1.12,1.0),
("k6",27.8,2.7,1.0,1.18),("k7",36.6,2.4,1.12,1.0),("k8",39.0,1.6,1.0,1.12),("k9",45.85,1.25,1.12,1.0)]
cuts=[2.86,6.34,8.75,11.7,14.65,16.1,17.5,19.2,21.4,24.25,26.0,27.8,30.5,32.3,34.7,36.6,39.0,40.6,42.7,43.9,45.85,47.1,50.2]
INK="#071a22"; SAL="#f2efe6"; GO="#ffc629"; RD="#e8432e"; OR="#ff7a1a"; AG="#2fa6c9"; AG2="#1b6f8f"; TI="#5a3d24"; VD="#38c172"
F='font-family="Bung" text-anchor="middle"'
def tx(x,y,s,t,fill=INK,ex=""): return f'<text x="{x}" y="{y}" {F} font-size="{s}" fill="{fill}" {ex}>{t}</text>'
def svg(i,b,st=""): return f'<svg id="{i}" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0;{st}">{b}</svg>'
SECST="overflow:visible;transform:translateY(170px) scale(.8);transform-origin:540px 0"
BGFULL='<rect width="1080" height="1920" fill="#03141b"/>'
SC=[]; J=["const tl=gsap.timeline({paused:true});"]; A=J.append
def scene(i,s,e,body,z=5): SC.append(f'<div id="{i}" class="clip sc" style="z-index:{z};background:{"#03141b" if i in ("s1","s22") else "transparent"}" data-start="{s:.2f}" data-duration="{e-s:.2f}">{body}</div>\n')
def T(i,top,inner,cls=""): return f'<div id="{i}" class="t {cls}" style="top:{top}px">{inner}</div>'
def pop(sel,t,y=40): A(f'tl.fromTo("{sel}",{{opacity:0,scale:.7,y:{y}}},{{opacity:1,scale:1,y:0,duration:.26,ease:"back.out(1.9)"}},{t:.2f});')
def slam(sel,t): A(f'tl.fromTo("{sel}",{{opacity:0,scale:2.6}},{{opacity:1,scale:1,duration:.16,ease:"power4.in"}},{t:.2f});')
def ft(sel,a,b,d,t,ease="power2.out"): A(f'tl.fromTo("{sel}",{{{a}}},{{{b},duration:{d},ease:"{ease}"}},{t:.2f});')
def shake(t,n,a):
    for k in range(n): A(f'tl.to("#cam",{{x:{a*math.sin(k*2.3):.1f},y:{a*math.cos(k*1.7):.1f},duration:.06}},{t+k*.06:.2f});')
    A(f'tl.to("#cam",{{x:0,y:0,duration:.1}},{t+n*.06:.2f});')
def cnt(i,a,b,d,t,suf="",ease="power2.out"):
    A(f'const o_{i}={{v:{a}}};tl.to(o_{i},{{v:{b},duration:{d},ease:"{ease}",onUpdate:()=>{{document.getElementById("{i}").textContent=Math.round(o_{i}.v)+"{suf}"}}}},{t:.2f});')
BG='<defs><linearGradient id="gb{0}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b3346"/><stop offset="1" stop-color="#03141b"/></linearGradient></defs><rect x="-400" y="-400" width="1880" height="2800" fill="url(#gb{0})"/>'

# ---------- corte transversal: lago, plataforma, cúpula de sal y mina (gancho y final)
def derrick(p,x=430,base=700):
    lat="".join(f'<path d="M{x-62+k*9} {base-30-k*36} H{x+62-k*9}" stroke="{INK}" stroke-width="5"/>' for k in range(5))
    return (f'<g id="{p}der"><rect x="{x-120}" y="{base-34}" width="240" height="40" rx="6" fill="#8d97a0" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M{x-70} {base-34} L{x-12} {base-250} H{x+12} L{x+70} {base-34} Z" fill="none" stroke="{OR}" stroke-width="13" stroke-linejoin="round"/>{lat}'
            f'<path d="M{x-70} {base-34} L{x+46} {base-120} M{x+70} {base-34} L{x-46} {base-120}" stroke="{OR}" stroke-width="6"/>'
            f'<rect x="{x-22}" y="{base-270}" width="44" height="26" fill="{GO}" stroke="{INK}" stroke-width="5"/></g>')
def section(p,storm):
    b=BG.format(p)
    b+=f'<path d="M0 690 Q120 676 150 700 L150 1280 H0 Z" fill="{TI}"/><path d="M930 700 Q960 676 1080 688 V1280 H930 Z" fill="{TI}"/>'
    b+=f'<rect x="0" y="780" width="1080" height="500" fill="{TI}"/>'+"".join(f'<path d="M0 {820+k*48} Q270 {808+k*48} 540 {826+k*48} T1080 {816+k*48}" stroke="#4a311c" stroke-width="5" fill="none"/>' for k in range(9))
    b+=f'<path d="M150 700 H930 V780 Q540 800 150 780 Z" fill="{AG}"/><path d="M150 700 H930" stroke="#bfefff" stroke-width="6"/>'
    b+=f'<path d="M230 1290 Q240 930 600 900 Q960 930 970 1290 Z" fill="{SAL}" stroke="#cfc7b2" stroke-width="8"/>'
    for r,(y,xs) in enumerate(((1010,(330,420,510,600,690,780)),(1110,(300,390,480,570,660,750,840)),(1205,(270,360,450,540,630,720,810,900)))):
        for x in xs: b+=f'<rect x="{x}" y="{y}" width="62" height="56" rx="4" fill="#20160f"/>'
        b+=f'<rect x="{xs[0]}" y="{y+40}" width="{xs[-1]-xs[0]+62}" height="16" fill="#20160f"/>'
    b+=f'<rect id="{p}pipe" x="421" y="690" width="18" height="{1010-690+8}" fill="#cfd6db" stroke="{INK}" stroke-width="4"/>'
    if storm:
        b+=f'<path id="{p}fun" d="M300 702 Q430 706 440 830 Q450 706 600 702 Z" fill="#0b3346"/>'
        b+=f'<g id="{p}sw">'+"".join(f'<ellipse cx="430" cy="716" rx="{150-k*30}" ry="{24-k*4}" fill="none" stroke="#e8fbff" stroke-width="6" stroke-dasharray="40 26" opacity="{.9-k*.12}"/>' for k in range(5))+'</g>'
        b+=f'<path id="{p}str" d="M410 760 Q400 880 430 1010 L455 1010 Q470 880 452 760 Z" fill="#7fd6f0"/><path id="{p}str2" d="M428 770 V1010" stroke="#e8fbff" stroke-width="7" stroke-dasharray="30 24"/>'
        b+="".join(f'<circle class="{p}sp" cx="{350+k*35}" cy="1040" r="{10+(k%3)*5}" fill="#bfefff"/>' for k in range(5))
    b+=f'<g id="{p}dw">{derrick(p)}</g>'
    return b
scene("s1",0,2.86,svg("s1v",section("a",True),SECST)+T("h1",110,'<b class="b2">UN TALADRO</b><b class="b4">HIZO DESAPARECER</b><b class="b1 y">UN LAGO</b>'))
A('tl.to("#asw",{rotation:360,svgOrigin:"430 716",duration:2.9,ease:"none"},0);')
A('tl.fromTo("#astr2",{attr:{"stroke-dashoffset":0}},{attr:{"stroke-dashoffset":-200},duration:2.9,ease:"none"},0);')
A('tl.fromTo("#adw",{rotation:-6,svgOrigin:"430 700"},{rotation:-16,svgOrigin:"430 700",duration:2.86,ease:"sine.in"},0);')
A('tl.fromTo(".asp",{y:0,opacity:1},{y:-40,opacity:.2,duration:.5,repeat:5,stagger:.08,ease:"power1.out"},0);')
ft("#h1","scale:1.06","scale:1",.5,0); shake(0.05,12,9)
# ---------- 2 broca con medida 36 cm
bit=(f'<g id="bit"><rect x="490" y="420" width="100" height="250" fill="#b8c2c9" stroke="{INK}" stroke-width="8"/>'
     +"".join(f'<path class="thr" d="M490 {440+k*40} L590 {460+k*40}" stroke="{INK}" stroke-width="6"/>' for k in range(6))
     +f'<path d="M430 670 H650 L690 760 Q540 830 390 760 Z" fill="#8e99a1" stroke="{INK}" stroke-width="8"/>'
     +"".join(f'<g transform="translate({x},880)"><g class="cone"><circle r="66" fill="{GO}" stroke="{INK}" stroke-width="8"/>'+"".join(f'<path d="M-12 -66 l12 -24 l12 24" transform="rotate({a})" fill="{OR}" stroke="{INK}" stroke-width="5"/>' for a in range(0,360,40))+f'<circle r="20" fill="{INK}"/></g></g>' for x in (400,540,680))+'</g>')
dim=f'<g id="dim"><path d="M330 1060 H750" stroke="{GO}" stroke-width="10"/><path d="M330 1030 V1090 M750 1030 V1090" stroke="{GO}" stroke-width="10"/><path d="M330 1060 l40 -26 v52 Z M750 1060 l-40 -26 v52 Z" fill="{GO}"/></g>'
scene("s2",2.86,6.34,svg("s2v",f'<rect width="1080" height="1920" fill="#16262e"/>'+"".join(f'<path d="M{x} 0 V1920" stroke="#1e333d" stroke-width="3"/>' for x in range(0,1080,60))+"".join(f'<path d="M0 {y} H1080" stroke="#1e333d" stroke-width="3"/>' for y in range(0,1920,60))+bit+dim)+T("t2",160,'<b class="b3">UN AGUJERO DE</b>')+T("t2b",1110,'<b class="num y"><i id="n2">0</i> CM</b>'))
pop("#t2",3.45); ft("#bit","y:-700","y:0",.55,2.9,"back.out(1.2)")
A('tl.to(".cone",{rotation:720,duration:3.4,ease:"none"},2.9);')
ft("#dim",'scaleX:0,svgOrigin:"540 1060"','scaleX:1,svgOrigin:"540 1060"',.5,4.3,"power3.out"); pop("#t2b",4.35); cnt("n2",0,36,1.0,4.4)
# ---------- 3 mapa de Luisiana
boot="M250 560 H720 L712 640 L690 720 L672 800 L700 860 L800 880 L880 920 L930 990 L900 1030 L840 1010 L800 1060 L720 1040 L650 1080 L590 1050 L520 1080 L450 1050 L380 1075 L300 1050 L250 1040 Z"
b=f'<rect width="1080" height="1920" fill="#0f3d52"/>'+"".join(f'<path d="M0 {y} Q270 {y-14} 540 {y} T1080 {y}" stroke="#145068" stroke-width="5" fill="none"/>' for y in range(1100,1300,40))
b+=f'<path d="M0 520 H1080 V560 H0 Z" fill="#2c5a46"/><g id="lu"><path d="{boot}" fill="#3e8f63" stroke="{SAL}" stroke-width="10" stroke-linejoin="round"/></g>'
b+=f'<path d="M690 560 Q660 700 690 860 Q720 960 820 1000" stroke="{AG}" stroke-width="10" fill="none" opacity=".8"/>'
b+=tx(500,780,64,"LUISIANA",SAL)+tx(560,1200,38,"GOLFO DE MÉXICO","#7fc4dc")
b+=f'<g id="pin"><path d="M470 1010 q-46 -60 -46 -96 a46 46 0 0 1 92 0 q0 36 -46 96 Z" fill="{RD}" stroke="{INK}" stroke-width="7"/><circle cx="470" cy="914" r="16" fill="{SAL}"/></g>'
b+=f'<g id="plb"><rect x="250" y="1100" width="440" height="70" rx="10" fill="{GO}" stroke="{INK}" stroke-width="6"/>{tx(470,1150,38,"LAGO PEIGNEUR")}</g>'
scene("s3",6.34,8.75,svg("s3v",b)+T("t3",200,'<b class="b2 y">LUISIANA</b>')+T("t3b",370,'<em class="pill">ESTADOS UNIDOS</em>'))
ft("#lu",'scale:.6,opacity:0,svgOrigin:"590 820"','scale:1,opacity:1,svgOrigin:"590 820"',.5,6.36,"back.out(1.4)"); pop("#t3",6.9); pop("#t3b",7.5)
ft("#pin","y:-500,opacity:0","y:0,opacity:1",.45,7.6,"bounce.out"); ft("#plb","scaleY:0,opacity:0",'scaleY:1,opacity:1',.25,8.05,"back.out(2)")
# ---------- 4 fecha sobre el lago: pantalla LCD
lcd=f'<div class="lcd"><span>20</span><span>NOV</span><span class="g"><i id="n4">1900</i></span></div>'
scene("s4",8.75,11.7,T("t4",540,lcd))
pop("#t4",8.95); cnt("n4",1900,1980,1.3,9.6)
# ---------- 5 regla de profundidad 3 m con silueta
b=f'<rect width="1080" height="1920" fill="#0a2a37"/><rect x="0" y="0" width="1080" height="700" fill="#174a5e"/>'
b+=f'<rect id="wat" x="0" y="700" width="1080" height="380" fill="{AG}"/><path d="M0 700 H1080" stroke="#bfefff" stroke-width="8"/><rect x="0" y="1060" width="1080" height="260" fill="{TI}"/>'
b+=f'<g id="per"><circle cx="420" cy="878" r="26" fill="{INK}"/><path d="M386 910 H454 L462 1000 H442 L436 1060 H404 L398 1000 H378 Z" fill="{INK}"/></g>'
b+=f'<rect x="640" y="620" width="40" height="440" fill="{SAL}" stroke="{INK}" stroke-width="6"/>'+"".join(f'<path d="M640 {1060-k*120} H700" stroke="{RD}" stroke-width="8"/>{tx(745,1074-k*120,44,f"{k}M",SAL)}' for k in range(4))
b+=f'<g id="arr"><path d="M560 710 V1050" stroke="{GO}" stroke-width="10"/><path d="M560 704 l-22 36 h44 Z M560 1056 l-22 -36 h44 Z" fill="{GO}"/></g>'
scene("s5",11.7,14.65,svg("s5v",b)+T("t5",170,'<em>LAGO</em><b class="b2 y">PEIGNEUR</b>')+T("t5b",400,'<em class="pill">3 METROS DE HONDO</em>'))
pop("#t5",11.98); ft("#wat",'scaleY:0,svgOrigin:"540 1060"','scaleY:1,svgOrigin:"540 1060"',.7,12.0,"power2.out"); pop("#t5b",13.1); ft("#arr","opacity:0","opacity:1",.3,13.1)
A('tl.fromTo("#per",{y:0},{y:-8,duration:.6,yoyo:true,repeat:3,ease:"sine.inOut"},12.2);')
# ---------- 6 petróleo (sobre clips)
drop=f'<svg width="200" height="250" viewBox="0 0 200 250" style="display:block;margin:0 auto"><path id="dr6" d="M100 10 Q190 140 170 180 A72 72 0 0 1 30 180 Q10 140 100 10 Z" fill="#111" stroke="{GO}" stroke-width="10"/><path d="M70 170 Q72 200 100 208" stroke="#555" stroke-width="12" fill="none" stroke-linecap="round"/></svg>'
scene("s6",14.65,17.5,T("t6",230,drop+'<b class="b3">BUSCABA</b><b class="b2 y">PETRÓLEO</b>'))
pop("#t6",15.6)
# ---------- 7 cinta de peligro: el problema
tape=lambda i,y,r:f'<g id="{i}"><g transform="rotate({r} 540 {y})"><rect x="-200" y="{y-70}" width="1480" height="140" fill="{GO}" stroke="{INK}" stroke-width="8"/>'+"".join(f'<path d="M{x} {y-70} l60 0 l-80 140 l-60 0 Z" fill="{INK}"/>' for x in range(-180,1300,120))+'</g></g>'
b=f'<rect width="1080" height="1920" fill="#4d0d0d"/>'+tape("tp1",700,-8)+tape("tp2",1170,7)
scene("s7",17.5,19.2,svg("s7v",b)+T("t7",850,'<b class="b3 cr">PERO HABÍA</b><b class="b2 y">UN PROBLEMA</b>'))
ft("#tp1","x:-1500","x:0",.25,17.52,"power3.out"); ft("#tp2","x:1500","x:0",.25,17.6,"power3.out"); slam("#t7",17.8); shake(17.86,7,14)
# ---------- 8 mina de sal (sobre clip) y 9 galerías con 55 cascos
scene("s8",19.2,21.4,T("t8",230,'<em>DEBAJO HABÍA UNA</em><b class="b2 y">MINA DE SAL</b><b class="b3">GIGANTE</b>'))
pop("#t8",19.45)
helm=lambda x,y,s=1,cl="hm":f'<g transform="translate({x},{y}) scale({s})"><g class="{cl}"><path d="M-30 6 Q-30 -30 0 -30 Q30 -30 30 6 Z" fill="{GO}" stroke="{INK}" stroke-width="5"/><rect x="-38" y="4" width="76" height="10" rx="5" fill="{GO}" stroke="{INK}" stroke-width="4"/><circle cx="0" cy="-12" r="8" fill="#fff6c2" stroke="{INK}" stroke-width="3"/></g></g>'
b=f'<rect width="1080" height="1920" fill="{SAL}"/>'+"".join(f'<path d="M0 {y} Q540 {y+30} 1080 {y}" stroke="#ddd5c2" stroke-width="6" fill="none"/>' for y in range(40,1920,70))
b+=f'<rect x="70" y="560" width="940" height="720" fill="#2a1d14" rx="8"/>'+"".join(f'<rect x="{110+c*180}" y="{600+r*240}" width="90" height="150" fill="{SAL}"/>' for r in range(3) for c in range(5))
b+="".join(helm(140+c*88,640+r*130,.95) for r in range(5) for c in range(11))
scene("s9",21.4,24.25,svg("s9v",b)+T("t9",170,'<b class="num y n9"><i id="n9">0</i></b><em class="dk">MINEROS ADENTRO</em>'))
pop("#t9",21.45); cnt("n9",0,55,1.6,21.6); A('tl.fromTo(".hm",{scale:0,transformOrigin:"50% 50%"},{scale:1,transformOrigin:"50% 50%",duration:.18,stagger:.028,ease:"back.out(2.4)"},21.55);')
# ---------- 10 el taladro perfora el techo de la mina
b=f'<rect width="1080" height="1920" fill="{TI}"/>'+"".join(f'<path d="M0 {y} Q540 {y-20} 1080 {y}" stroke="#4a311c" stroke-width="6" fill="none"/>' for y in range(60,900,60))
b+=f'<rect x="0" y="900" width="1080" height="420" fill="#1a120c"/><path d="M0 900 H1080" stroke="{SAL}" stroke-width="18"/>'+"".join(f'<rect x="{x}" y="900" width="70" height="420" fill="{SAL}" opacity=".9"/>' for x in (60,950))
b+=f'<g id="cr" opacity="0"><path d="M540 900 L470 980 L500 1010 L440 1090 M540 900 L610 970 L590 1020 L660 1080 M540 900 L540 1000" stroke="{GO}" stroke-width="8" fill="none"/></g>'
b+=f'<g id="db"><rect x="525" y="-200" width="30" height="900" fill="#cfd6db" stroke="{INK}" stroke-width="5"/><path d="M500 700 H580 L600 760 L540 820 L480 760 Z" fill="#8e99a1" stroke="{INK}" stroke-width="6"/></g>'
b+="".join(f'<rect class="ch" x="{520+(k%4-2)*30}" y="910" width="{24+k%3*10}" height="{20+k%2*12}" fill="{SAL}"/>' for k in range(9))
b+=f'<g id="jet" opacity="0"><path d="M520 900 Q500 1100 470 1320 H620 Q580 1100 560 900 Z" fill="#7fd6f0"/></g>'
scene("s10",24.25,26.0,svg("s10v",b)+T("t10",190,'<b class="b2 cr">¡LA PERFORÓ!</b>'))
ft("#db","y:-260","y:110",.5,24.3,"power2.in"); A('tl.to("#cr",{opacity:1,duration:.05},24.8);'); slam("#t10",24.62); shake(24.8,12,26)
A('tl.fromTo(".ch",{y:0},{y:420,x:(i)=>(i-4)*45,rotation:(i)=>i*60,duration:.7,ease:"power2.in"},24.82);')
ft("#jet",'opacity:0,scaleY:0,svgOrigin:"540 900"','opacity:1,scaleY:1,svgOrigin:"540 900"',.4,25.2,"power2.out")
# ---------- 11 cae el lago (sobre clips de agua)
scene("s11",26.0,30.5,T("t11",230,'<em>EL LAGO EMPEZÓ A</em><b class="b2 y">CAER</b><em>DENTRO DE LA MINA</em>')+T("t11b",230,'<b class="b2">REMOLINO</b><b class="b2 y">ENORME</b>'))
pop("#t11",26.3); A('tl.to("#t11",{opacity:0,duration:.15},27.75);tl.set("#t11b",{opacity:0},26.0);'); slam("#t11b",28.7)
# ---------- 12 la plataforma se hunde en el embudo
b=BG.format("c")+f'<path id="fun2" d="M0 760 H330 Q480 790 520 1240 Q560 790 750 760 H1080 V1320 H0 Z" fill="{AG}"/><path d="M0 760 H330 Q480 790 520 1240 Q560 790 750 760 H1080" stroke="#bfefff" stroke-width="8" fill="none"/>'
b+="".join(f'<path class="fw" d="M{360+k*20} {800+k*60} Q520 {840+k*60} {690-k*20} {800+k*60}" stroke="#e8fbff" stroke-width="6" fill="none" stroke-dasharray="40 30"/>' for k in range(6))
b+=f'<g id="sink"><g id="tilt">{derrick("p",540,760)}</g></g>'
scene("s12",30.5,32.3,svg("s12v",b)+T("t12",180,'<em>SE TRAGÓ</em><b class="b2 y">LA PLATAFORMA</b>'))
pop("#t12",30.75); ft("#tilt",'rotation:0,svgOrigin:"540 760"','rotation:-35,svgOrigin:"540 760"',1.6,30.6,"power1.in"); ft("#sink","x:0,y:0","x:-20,y:560",1.6,30.7,"power2.in")
A('tl.fromTo(".fw",{attr:{"stroke-dashoffset":0}},{attr:{"stroke-dashoffset":-140},duration:1.8,ease:"none"},30.5);'); shake(30.8,22,16)
# ---------- 13 vista cenital del remolino con barcazas e isla
arms="".join(f'<path d="'+"M"+" L".join(f"{540+r*math.cos(math.radians(a+k*72)):.0f} {900+r*math.sin(math.radians(a+k*72)):.0f}" for r,a in ((20+i*21,i*16) for i in range(26)))+f'" stroke="#bfefff" stroke-width="{12-k}" fill="none" opacity=".8"/>' for k in range(5))
barge=lambda k:f'<g class="bg{k%2}" id="bz{k}"><rect x="-55" y="-24" width="110" height="48" rx="8" fill="#8a5a32" stroke="{INK}" stroke-width="6"/><path d="M-40 -8 H40 M-40 8 H40" stroke="#5e3c1f" stroke-width="6"/></g>'
b=f'<rect width="1080" height="1920" fill="#14495e"/><circle cx="540" cy="900" r="560" fill="{AG2}"/><circle cx="540" cy="900" r="90" fill="#04131a"/><g id="arm">{arms}</g>'
b+=f'<g id="orb">'+"".join(f'<g transform="rotate({k*32.7} 540 900)"><g transform="translate(540,{900-430+(k%3)*60})">{barge(k)}</g></g>' for k in range(11))+'</g>'
b+=f'<g id="isl"><path d="M780 1180 Q880 1120 980 1170 Q1040 1260 960 1320 Q860 1350 790 1300 Q740 1240 780 1180 Z" fill="#4e9a52" stroke="{INK}" stroke-width="7"/>'+"".join(f'<circle cx="{x}" cy="{y}" r="22" fill="#2f6b34"/>' for x,y in ((830,1210),(890,1190),(940,1240),(860,1270)))+'</g>'
scene("s13",32.3,34.7,svg("s13v",b)+T("t13",170,'<b class="num y n9"><i id="n13">0</i></b><em>BARCAZAS</em>')+T("t13b",1130,'<em class="pill">Y PARTE DE UNA ISLA</em>'))
A('tl.to("#arm",{rotation:300,svgOrigin:"540 900",duration:2.4,ease:"none"},32.3);tl.to("#orb",{rotation:200,scale:.25,svgOrigin:"540 900",duration:2.4,ease:"power1.in"},32.3);')
pop("#t13",32.35); cnt("n13",0,11,1.0,32.4); pop("#t13b",33.6); ft("#isl","x:0,y:0,scale:1","x:-260,y:-260,scale:.3",1.0,33.7,"power2.in"); shake(32.4,12,10)
# ---------- 14 el canal corre al revés
chev=lambda:"".join(f'<path d="M{x} 840 l60 60 l-60 60" stroke="{SAL}" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for x in range(-300,1400,170))
b=f'<rect width="1080" height="1920" fill="#2c5a46"/>'+"".join(f'<circle cx="{(k*137)%1080}" cy="{560+(k*263)%180}" r="{26+k%3*10}" fill="#244c3b"/>' for k in range(14))+"".join(f'<circle cx="{(k*151)%1080}" cy="{1080+(k*211)%180}" r="{26+k%3*10}" fill="#244c3b"/>' for k in range(14))
b+=f'<rect x="0" y="760" width="1080" height="280" fill="{AG}"/><path d="M0 760 H1080 M0 1040 H1080" stroke="#bfefff" stroke-width="8"/><g id="flip"><g id="chv">{chev()}</g></g>'
b+=f'<g id="xx" opacity="0"><path d="M440 840 l200 120 M640 840 l-200 120" stroke="{RD}" stroke-width="30" stroke-linecap="round"/></g>'
scene("s14",34.7,36.6,svg("s14v",b)+T("t14",200,'<em>UN CANAL CORRIÓ</em><b class="b1 y">AL REVÉS</b>'))
A('tl.fromTo("#chv",{x:0},{x:170,duration:.5,ease:"none",repeat:1},34.72);tl.to("#xx",{opacity:1,duration:.05},35.25);tl.to("#xx",{opacity:0,duration:.05},35.55);')
A('tl.set("#flip",{scaleX:-1,svgOrigin:"540 900"},35.6);tl.fromTo("#chv",{x:0},{x:170,duration:.33,ease:"none",repeat:2,immediateRender:false},35.6);')
pop("#t14",35.0); shake(35.6,6,12)
# ---------- 15 cascada (clip) y 16 géiser (clip) + 17 regla de 120 m
scene("s15",36.6,39.0,T("t15",200,'<em>LA CASCADA</em><b class="b2 y">MÁS ALTA</b><em>DE LUISIANA</em>'))
pop("#t15",36.75)
jet=lambda i,x,w:f'<g id="{i}"><path d="M{x-w} 1260 Q{x-w*.4} 900 {x-w*.15} 560 Q{x} 520 {x+w*.15} 560 Q{x+w*.4} 900 {x+w} 1260 Z" fill="#9fe2f5" opacity=".92"/><path d="M{x} 1260 V600" stroke="#fff" stroke-width="10" stroke-dasharray="50 40" class="jd"/></g>'
b=f'<rect width="1080" height="1920" fill="#0a2230"/><rect x="0" y="1260" width="1080" height="200" fill="{TI}"/>'+jet("j1",300,70)+jet("j2",520,90)+jet("j3",720,60)
b+=f'<rect x="900" y="540" width="26" height="720" fill="{SAL}"/>'+"".join(f'<path d="M900 {1260-k*144} H950" stroke="{GO}" stroke-width="8"/>' for k in range(6))
scene("s17",40.6,42.7,svg("s17v",b)+T("t17",150,'<em>CHORROS DE AGUA DE</em><b class="num y n9"><i id="n17">0</i> M</b>'))
for i,t in (("j1",40.62),("j2",40.75),("j3",40.9)): ft("#"+i,'scaleY:0,svgOrigin:"500 1260"','scaleY:1,svgOrigin:"500 1260"',.5,t,"power3.out")
A('tl.fromTo(".jd",{attr:{"stroke-dashoffset":0}},{attr:{"stroke-dashoffset":360},duration:2.1,ease:"none"},40.6);'); pop("#t17",40.65); cnt("n17",0,120,1.1,40.9); shake(40.7,8,12)
scene("s16",39.0,40.6,T("t16",230,'<em>DE LA MINA</em><b class="b2 y">SALIERON</b><b class="b3">CHORROS</b>')); pop("#t16",39.3)
# ---------- 18 ¿y los mineros? casco con linterna
b=f'<rect width="1080" height="1920" fill="#06090b"/><g id="beam"><path d="M540 860 L140 1500 H940 Z" fill="url(#lb)"/></g><defs><linearGradient id="lb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6c2" stop-opacity=".75"/><stop offset="1" stop-color="#fff6c2" stop-opacity="0"/></linearGradient></defs>'+helm(540,860,4.2,"bh")
scene("s18",42.7,43.9,svg("s18v",b)+T("t18",200,'<b class="b2">¿Y LOS</b><b class="b2 y">MINEROS?</b>'))
pop("#t18",42.95); ft("#beam",'rotation:-25,svgOrigin:"540 860"','rotation:25,svgOrigin:"540 860"',1.2,42.7,"sine.inOut")
# ---------- 19 salen los 55
b=f'<rect width="1080" height="1920" fill="#1a120c"/><circle cx="540" cy="600" r="170" fill="#fff6c2"/><circle cx="540" cy="600" r="240" fill="#fff6c2" opacity=".25"/><path d="M300 1320 L470 640 H610 L780 1320 Z" fill="#2a1d14"/>'
b+="".join(f'<g class="ex">{helm(540,1300,1.1,"hx")}</g>' for k in range(12))
scene("s19",43.9,45.85,svg("s19v",b)+T("t19",900,'<em class="gr">SALIERON LOS</em><b class="num gr"><i id="n19">0</i></b>'))
A('tl.fromTo(".ex",{y:0,scale:1,opacity:1},{y:-680,scale:.35,svgOrigin:"540 1300",opacity:.2,duration:1.1,stagger:.08,ease:"power1.in"},43.92);')
pop("#t19",44.1); cnt("n19",0,55,1.0,44.2)
# ---------- 20 nadie murió (clip)
scene("s20",45.85,47.1,T("t20",620,'<b class="b1 gr2">NADIE</b><b class="b1 gr2">MURIÓ</b>')); slam("#t20",46.02)
# ---------- 21 profundidad 3 m -> 60 m
b=f'<rect width="1080" height="1920" fill="#0a2a37"/><rect x="380" y="520" width="320" height="760" fill="#13394a" stroke="{SAL}" stroke-width="8"/><rect id="col" x="384" y="524" width="312" height="752" fill="{AG}"/>'
b+=f'<rect id="c3" x="384" y="524" width="312" height="38" fill="#bfefff"/>'+"".join(f'<path d="M700 {524+k*75} H740" stroke="{SAL}" stroke-width="6"/>' for k in range(11))
b+=tx(220,560,50,"ANTES",SAL)+tx(220,620,70,"3 M",GO)+f'<path d="M300 545 H370" stroke="{GO}" stroke-width="8"/>'
scene("s21",47.1,50.2,svg("s21v",b)+T("t21",150,'<em>EL LAGO QUEDÓ CON</em><b class="num y"><i id="n21">3</i> M</b>')+T("t21b",462,'<em class="pill">DE PROFUNDIDAD</em>'))
ft("#col",'scaleY:.05,svgOrigin:"540 524"','scaleY:1,svgOrigin:"540 524"',1.4,48.3,"power2.inOut"); pop("#t21",47.4); cnt("n21",3,60,1.4,48.3); pop("#t21b",48.6)
# ---------- 22 final: vuelve el corte transversal (bucle)
scene("s22",50.2,DUR,svg("s22v",section("f",False),SECST)+T("t22",130,'<b class="b2">Y TODO</b><b class="b3 y">EMPEZÓ CUANDO…</b>'))
pop("#t22",50.45); ft("#fpipe",'scaleY:.05,svgOrigin:"430 690"','scaleY:1,svgOrigin:"430 690"',2.2,50.3,"power1.in")
A('tl.fromTo("#fdw",{rotation:0,svgOrigin:"430 700"},{rotation:-6,svgOrigin:"430 700",duration:.3,ease:"sine.inOut"},52.3);'); shake(52.3,5,8)

CSS=f'''@font-face{{font-family:"Bung";src:url(assets/bungee.woff2)}}@font-face{{font-family:"Rub";src:url(assets/rubik.woff2);font-weight:900}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#03141b}}
#root{{position:relative;width:1080px;height:1920px;background:#03141b;font-family:"Rub",sans-serif;overflow:hidden}}
#cam{{position:absolute;inset:0;z-index:1}}.bg{{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:2}}
.sc{{position:absolute;inset:0;z-index:5}}.shade{{position:absolute;inset:0;z-index:4;background:linear-gradient(180deg,rgba(3,20,27,.72) 0%,rgba(3,20,27,.25) 38%,rgba(3,20,27,.15) 58%,rgba(3,20,27,.62) 100%)}}
.t{{position:absolute;left:20px;right:20px;text-align:center}}.t b{{display:block;font-family:"Bung";font-weight:400;font-size:100px;line-height:1.08;color:#fff;-webkit-text-stroke:16px {INK};paint-order:stroke fill;white-space:nowrap}}
.t .b1{{font-size:150px}}.t .b2{{font-size:112px}}.t .b3{{font-size:84px}}.t .b4{{font-size:76px}}.t .y{{color:{GO}}}.t .cr{{color:{SAL}}}.t .num{{font-size:210px}}.t .n9{{font-size:230px}}.t i{{font-style:normal}}
.t .gr{{color:{VD}}}.t .gr2{{color:{VD};font-size:170px}}
.t em{{display:block;font-style:normal;font-family:"Bung";font-size:62px;line-height:1.2;color:#fff;-webkit-text-stroke:13px {INK};paint-order:stroke fill}}.t em.gr{{color:{VD}}}.t em.dk{{color:{INK};-webkit-text-stroke:0}}
.t em.pill{{display:inline-block;font-size:48px;background:{GO};color:{INK};-webkit-text-stroke:0;padding:8px 34px;border:6px solid {INK};border-radius:999px}}
.lcd{{display:inline-flex;flex-direction:column;gap:6px;padding:30px 70px;background:#0b1a10;border:12px solid #3a3a3a;border-radius:30px;box-shadow:0 30px 60px rgba(0,0,0,.6),inset 0 0 40px rgba(60,255,120,.15)}}
.lcd span{{display:block;font-family:"Bung";font-size:120px;line-height:1.05;color:#7dff9b;text-shadow:0 0 24px rgba(80,255,130,.7)}}.lcd span.g{{font-size:170px;color:{GO};text-shadow:0 0 24px rgba(255,200,40,.6)}}.lcd i{{font-style:normal}}
.cap{{position:absolute;left:40px;right:40px;top:1340px;z-index:9;display:flex;flex-wrap:wrap;justify-content:center;gap:4px 0}}
.cap span{{display:inline-block;padding:0 13px;font-weight:900;line-height:1.08;color:#fff;text-transform:uppercase;-webkit-text-stroke:14px #03141b;paint-order:stroke fill}}.cap span.k{{color:{GO}}}
.flash{{position:absolute;inset:0;z-index:10;background:#e8fbff;opacity:0}}'''
P=[f'<!doctype html><html lang="es"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/><script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>{CSS}</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">\n<audio id="voz" class="clip" src="assets/voz.mp3" data-start="0" data-duration="{VOZ}" data-volume="1"></audio><audio id="sfx" class="clip" src="assets/sfx.wav" data-start="0" data-duration="{DUR}" data-volume="0.45"></audio>\n<div id="cam">\n']
for i,(f,s,d,a,z) in enumerate(clips):
    P.append(f'<video id="bg{i}" class="clip bg" src="assets/{f}.mp4" data-start="{s}" data-duration="{d}" data-media-start="0" muted playsinline></video>\n')
    A(f'tl.fromTo("#bg{i}",{{scale:{a}}},{{scale:{z},duration:{d},ease:"none"}},{s});')
P.append(f'<div id="shade" class="clip shade" data-start="0" data-duration="{DUR}"></div>\n'+"".join(SC)+'</div>\n')
for k,t in enumerate(cuts):
    P.append(f'<div id="fl{k}" class="clip flash" data-start="{t-.05:.2f}" data-duration=".45"></div>\n')
    A(f'tl.fromTo("#fl{k}",{{opacity:0}},{{opacity:.45,duration:.05}},{t-.04:.2f});tl.to("#fl{k}",{{opacity:0,duration:.22}},{t+.02:.2f});')
for i,(gs,ge,ch) in enumerate(groups):
    nx=groups[i+1][0] if i+1<len(groups) else DUR
    gd=min(ge+.15,nx)-gs
    n=sum(len(w) for w,_,_ in ch); fs=104 if n<=12 else(92 if n<=17 else 78)
    P.append(f'<div id="g{i}" class="clip cap" style="font-size:{fs}px" data-start="{gs:.2f}" data-duration="{gd:.2f}">'+"".join(f'<span id="g{i}w{j}" class="{"k" if w in KEY else ""}">{html.escape(w)}</span>' for j,(w,a,b) in enumerate(ch))+'</div>\n')
    if i:
        for j,(w,a,b) in enumerate(ch): A(f'tl.fromTo("#g{i}w{j}",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.15,ease:"back.out(2.6)"}},{a:.2f});')
A('window.__timelines=window.__timelines||{};window.__timelines["main"]=tl;')
P.append("</div><script>\n"+"\n".join(J)+"\n</script></body></html>")
open("/home/claude/short/index.html","w").write("".join(P)); print(len(groups),DUR)
