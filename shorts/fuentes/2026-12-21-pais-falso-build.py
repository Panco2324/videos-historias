import html, math, random
random.seed(21)
VOZ=53.70; DUR=54.3
segs=[(0.0,1.21,"Inventó un país."),(1.66,2.33,"Y lo vendió."),(2.8,6.13,"Con bandera, billetes y hasta una guía para viajeros."),
(6.66,8.86,"Londres, 1821."),(9.54,10.58,"Gregor MacGregor,"),(10.81,12.1,"un exmilitar escocés,"),(12.32,14.47,"se presenta como príncipe de Poyais,"),
(14.75,17.29,"un paraíso en la costa de la actual Honduras."),(17.85,18.75,"Vende tierras."),(19.16,21.35,"Emite bonos por 200.000 libras."),
(21.78,24.49,"Y unas 250 personas lo dejan todo,"),(24.81,26.91,"cambian su dinero por billetes de Poyais"),(27.13,28.39,"y cruzan el Atlántico."),
(28.99,30.05,"Pero había un problema."),(30.54,31.96,"Poyais no existía."),(32.51,33.63,"Buscaron la capital."),(34.04,35.44,"Solo encontraron selva."),
(35.92,37.07,"Llegaron las fiebres."),(37.41,38.46,"La mayoría murió."),(38.84,40.59,"Volvieron apenas unos 50."),(41.15,41.8,"¿Y MacGregor?"),
(42.26,43.13,"Se fue a París,"),(43.38,45.11,"a vender el mismo país otra vez."),(45.57,46.84,"Lo juzgaron por fraude."),(47.24,47.96,"¡Absuelto!"),
(48.48,49.53,"Murió en Caracas,"),(49.8,51.69,"y lo enterraron con honores militares."),(52.21,53.46,"¿Genio o criminal?")]
KEY=set("Inventó país. vendió. bandera, billetes guía Londres, 1821. MacGregor, príncipe Poyais, paraíso Honduras. tierras. bonos 200.000 250 todo, Poyais Atlántico. problema. existía. capital. selva. fiebres. murió. 50. MacGregor? París, otra vez. fraude. ¡Absuelto! Caracas, honores ¿Genio criminal?".split())
WT={"1821.":13,"200.000":9,"250":20}
groups=[]
for s,e,t in segs:
    ws=t.split(); L=[WT.get(w,len(w)+1) for w in ws]; tot=sum(L); c=s; tm=[]
    for w,l in zip(ws,L):
        d=(e-s)*l/tot; tm.append((w,c,c+d)); c+=d
    for i in range(0,len(tm),3):
        ch=tm[i:i+3]; groups.append((ch[0][1],ch[-1][2],ch))
clips=[("c01",6.6,2.9,1.0,1.14),("c02",14.65,3.1,1.12,1.0),("c03",17.75,4.0,1.0,1.15),("c04",27.05,1.9,1.15,1.0),("c05",32.45,1.6,1.0,1.08),
("c06",34.05,1.85,1.18,1.0),("c07",35.9,1.5,1.0,1.12),("c08",37.4,1.42,1.12,1.0),("c09",38.82,2.3,1.0,1.15),("c10",45.5,1.72,1.0,1.12)]
cuts=[2.75,6.6,9.5,12.3,14.65,17.75,19.12,21.72,24.75,27.05,28.95,32.45,34.05,35.9,37.4,38.82,41.12,42.24,45.5,47.22,48.42,49.78,52.16]
INK="#0a1f22"; CR="#f7ecd0"; GO="#ffc629"; VE="#e8432e"; GR="#1f8a5f"
F='font-family="Alfa" text-anchor="middle"'
def tx(x,y,s,t,fill=INK,ex=""): return f'<text x="{x}" y="{y}" {F} font-size="{s}" fill="{fill}" {ex}>{t}</text>'
def svg(i,b): return f'<svg id="{i}" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">{b}</svg>'
def rays(cx,cy,c1,c2,n=20,i="ry"):
    return f'<rect width="1080" height="1920" fill="{c1}"/><g id="{i}">'+"".join(f'<path d="M{cx} {cy} L{cx+1900*math.cos(2*math.pi*k/n):.0f} {cy+1900*math.sin(2*math.pi*k/n):.0f} L{cx+1900*math.cos(2*math.pi*(k+.5)/n):.0f} {cy+1900*math.sin(2*math.pi*(k+.5)/n):.0f} Z" fill="{c2}"/>' for k in range(n))+'</g>'
SC=[]; J=["const tl=gsap.timeline({paused:true});"]; A=J.append
def scene(i,s,e,body,z=5): SC.append(f'<div id="{i}" class="clip sc" style="z-index:{z}" data-start="{s:.2f}" data-duration="{e-s:.2f}">{body}</div>\n')
def T(i,top,inner,cls=""): return f'<div id="{i}" class="t {cls}" style="top:{top}px">{inner}</div>'
def pop(sel,t,y=40): A(f'tl.fromTo("{sel}",{{opacity:0,scale:.7,y:{y}}},{{opacity:1,scale:1,y:0,duration:.26,ease:"back.out(1.9)"}},{t:.2f});')
def slam(sel,t,rot=0,o="540 900",s=True):
    org=f',svgOrigin:"{o}"' if s else ''
    A(f'tl.fromTo("{sel}",{{opacity:0,scale:2.8{org}}},{{opacity:1,scale:1{org},duration:.16,ease:"power4.in"}},{t:.2f});')
def ft(sel,a,b,d,t,ease="power2.out"): A(f'tl.fromTo("{sel}",{{{a}}},{{{b},duration:{d},ease:"{ease}"}},{t:.2f});')
def shake(t,n,a):
    for k in range(n): A(f'tl.to("#cam",{{x:{a*math.sin(k*2.3):.1f},y:{a*math.cos(k*1.7):.1f},duration:.06}},{t+k*.06:.2f});')
    A(f'tl.to("#cam",{{x:0,y:0,duration:.1}},{t+n*.06:.2f});')
def cnt(i,a,b,d,t,suf="",ease="power2.out"):
    A(f'const o_{i}={{v:{a}}};tl.to(o_{i},{{v:{b},duration:{d},ease:"{ease}",onUpdate:()=>{{document.getElementById("{i}").textContent=Math.round(o_{i}.v).toString().replace(/\\B(?=(\\d{{3}})+$)/g,".")+"{suf}"}}}},{t:.2f});')

# --- piezas propias
def flag(x,y,s=1): # bandera de Poyais: cruz verde sobre blanco
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 0 V190" stroke="{INK}" stroke-width="11"/><path d="M4 4 Q50 -20 96 4 T188 4 V104 Q142 128 96 104 T4 104 Z" fill="#fff" stroke="{INK}" stroke-width="6"/><path d="M80 -3 L108 9 V110 L80 99 Z M4 44 Q50 20 96 44 T188 44 V68 Q142 92 96 68 T4 68 Z" fill="{GR}"/></g>'
def cathedral(x,y,s=1,w="#fbe3b5",r="#d9653b"):
    return f'<g transform="translate({x},{y}) scale({s})" stroke="{INK}" stroke-width="6"><path d="M-120 0 V-120 H120 V0 Z" fill="{w}"/><path d="M-120 0 V-190 H-62 V0 Z M62 0 V-190 H120 V0 Z" fill="{w}"/><path d="M-128 -190 L-91 -270 L-54 -190 Z M54 -190 L91 -270 L128 -190 Z" fill="{r}"/><path d="M-60 -120 Q-60 -215 0 -215 Q60 -215 60 -120 Z" fill="{r}"/><path d="M0 -215 V-262 M-15 -244 H15"/><path d="M-26 0 V-54 Q0 -90 26 -54 V0 Z" fill="#6b3a1e"/><circle cx="-91" cy="-140" r="13" fill="{INK}"/><circle cx="91" cy="-140" r="13" fill="{INK}"/></g>'
def land(p):  # trozo de país colgado de hilos
    return f'''<g id="{p}ld"><path d="M170 900 Q250 850 400 862 Q560 830 700 856 Q860 850 915 905 L860 985 L800 1010 L760 1090 L690 1060 L620 1165 L540 1100 L470 1140 L400 1050 L330 1065 L270 985 L210 965 Z" fill="#7b4a26" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>
<path d="M210 965 L270 985 L330 1065 L400 1050 L470 1140 L480 1010 L360 960 Z" fill="#5d3517"/>
<path d="M170 900 Q250 850 400 862 Q560 830 700 856 Q860 850 915 905 Q800 955 640 946 Q480 975 330 945 Q230 945 170 900 Z" fill="#35b26f" stroke="{INK}" stroke-width="8"/>
<path d="M200 890 L300 700 L352 780 L400 720 L470 876 Z" fill="#8fa9b8" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/><path d="M300 700 L272 754 L300 744 L322 762 L330 748 Z M400 720 L382 744 L404 756 L416 757 Z" fill="#fff"/>
<path d="M560 915 Q640 890 720 925 Q760 940 800 925" fill="none" stroke="#4fc3e8" stroke-width="18" stroke-linecap="round"/>{cathedral(620,895,.72)}{flag(770,712,.86)}</g>'''
def strings(p,top=470):
    xs=((215,898,300),(400,722,440),(620,700,620),(776,716,740),(890,898,830))
    o="".join(f'<path class="{p}st" d="M{x} {y} L{hx} {top}" stroke="{CR}" stroke-width="5"/>' for x,y,hx in xs)
    return f'<g id="{p}bar">{o}<g stroke="{INK}" stroke-width="7"><rect x="250" y="{top-22}" width="640" height="38" rx="14" fill="#b9793a"/><rect x="540" y="{top-85}" width="40" height="150" rx="14" fill="#9a5f28"/></g></g>'
BG1='<defs><radialGradient id="g{0}" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#1d8c8c"/><stop offset="1" stop-color="#06282d"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#g{0})"/>'

# 1 GANCHO
scene("s1",0,2.75,svg("s1v",BG1.format("a")+f'<g id="aall">{strings("a",515)}{land("a")}</g><g id="ven"><g transform="rotate(-9 540 960)"><path d="M-40 880 H1120 V1050 H-40 Z" fill="{VE}" stroke="{CR}" stroke-width="10"/>{tx(540,1010,140,"¡VENDIDO!","#fff")}</g></g>')+T("h1",170,'<b class="b1">INVENTÓ</b><b class="b1 y">UN PAÍS</b>'))
ft("#aall",'rotation:-3,svgOrigin:"560 400"','rotation:3,svgOrigin:"560 400"',.9,0,"sine.inOut"); A('tl.to("#aall",{rotation:-2,svgOrigin:"560 400",duration:.9,ease:"sine.inOut"},.9);')
ft("#h1","scale:1.08","scale:1",.4,0); slam("#ven",1.62,0,"540 960"); shake(1.78,7,18)
# 2 bandera, billete, guía
bill=f'<g id="bi"><g transform="rotate(-5 540 900)"><rect x="120" y="690" width="840" height="420" rx="14" fill="#dff0d6" stroke="{INK}" stroke-width="8"/><rect x="150" y="720" width="780" height="360" fill="none" stroke="{GR}" stroke-width="6"/><rect x="164" y="734" width="752" height="332" fill="none" stroke="{GR}" stroke-width="2"/>'+"".join(f'<ellipse cx="540" cy="910" rx="{250-k*16}" ry="{130-k*8}" fill="none" stroke="{GR}" stroke-width="2" opacity=".55" transform="rotate({k*7} 540 910)"/>' for k in range(9))+tx(540,800,50,"BANK OF POYAIS",GR)+tx(540,950,104,"1 DOLLAR",INK)+tx(215,810,66,"1",GR)+tx(865,810,66,"1",GR)+tx(215,1050,66,"1",GR)+tx(865,1050,66,"1",GR)+'</g></g>'
book=f'<g id="bo"><g id="bo2"><path d="M320 640 H790 Q810 640 810 660 V1190 H340 Q310 1190 310 1160 V655 Q310 640 320 640 Z" fill="#8c2f22" stroke="{INK}" stroke-width="9"/><path d="M340 1190 Q316 1180 330 1156 H810 V1190 Z" fill="{CR}" stroke="{INK}" stroke-width="6"/><path d="M355 640 V1156" stroke="{INK}" stroke-width="5"/><rect x="395" y="690" width="375" height="420" fill="none" stroke="{GO}" stroke-width="6"/>'+tx(582,770,37,"SKETCH OF THE",GO)+tx(582,840,58,"MOSQUITO",GO)+tx(582,905,58,"SHORE",GO)+f'<path d="M470 1050 L530 960 L565 1010 L610 945 L695 1050 Z" fill="{GO}"/></g></g>'
scene("s2",2.75,6.6,svg("s2v",rays(540,900,"#e9a52b","#f4bb4a",22,"ry2")+f'<g id="fg">{flag(230,640,3.1)}</g>'+bill+book)+T("t2a",210,'<b class="b1">BANDERA</b>')+T("t2b",210,'<b class="b1">BILLETES</b>')+T("t2c",210,'<b class="b2">Y HASTA UNA</b><b class="b1 y">GUÍA</b>'))
ft("#ry2",'rotation:0,svgOrigin:"540 900"','rotation:30,svgOrigin:"540 900"',3.85,2.75,"none")
A('tl.set(["#t2b","#t2c","#bi","#bo"],{opacity:0},2.75);')
pop("#t2a",2.8); ft("#fg","x:-900","x:0",.35,2.76,"back.out(1.3)"); A('tl.to("#fg",{y:-1300,duration:.25,ease:"power2.in"},3.55);tl.to("#t2a",{opacity:0,duration:.1},3.6);')
pop("#t2b",3.68); ft("#bi",'opacity:1,x:1100','opacity:1,x:0',.35,3.66,"back.out(1.3)"); A('tl.to("#bi",{x:-1200,duration:.25,ease:"power2.in"},4.4);tl.to("#t2b",{opacity:0,duration:.1},4.42);')
pop("#t2c",4.55); ft("#bo",'opacity:1,y:1200','opacity:1,y:0',.4,4.5,"back.out(1.4)"); ft("#bo2",'rotation:7,svgOrigin:"560 900"','rotation:-5,svgOrigin:"560 900"',2.0,4.5,"sine.inOut")
# 3 Londres: skyline + ruedas de año
sky=f'<path d="M0 1210 V1010 H70 V950 H100 V1010 H190 V900 H215 V850 H240 V900 H290 V1000 H380 V930 H420 V880 Q420 760 540 750 Q660 760 660 880 V930 H700 V1000 H780 V840 L805 770 L830 840 V980 H900 V930 H930 V980 H1010 V1020 H1080 V1920 H0 Z" fill="#061113"/><path d="M540 750 V680 M522 705 H558" stroke="#061113" stroke-width="10"/>'+"".join(f'<rect x="{x}" y="{y}" width="20" height="28" fill="{GO}" class="wn"/>' for x,y in ((30,1050),(130,1060),(240,960),(330,1040),(470,960),(530,960),(590,960),(730,1040),(800,900),(870,1030),(960,1030),(1030,1070),(200,1130),(420,1120),(640,1130)))
smk="".join(f'<circle class="sm" cx="{x}" cy="{y}" r="{r}" fill="#cfd8d6" opacity=".3"/>' for x,y,r in ((85,920,26),(228,820,30),(915,900,26),(105,860,38),(255,755,42),(935,840,36)))
wh="".join(f'<svg x="{190+k*180}" y="500" width="160" height="210" viewBox="0 0 160 210"><rect width="160" height="210" rx="18" fill="{CR}"/><g id="w{k}">{"".join(tx(80,165+j*210,150,str(j)) for j in range(10))}</g><path d="M0 105 H160" stroke="{INK}" stroke-width="3" opacity=".35"/></svg>' for k in range(4))
scene("s3",6.6,9.5,svg("s3v",smk+sky+wh)+T("t3",250,'<b class="b1 y">LONDRES</b>'))
pop("#t3",6.65)
for k,d in enumerate((1,8,2,1)): ft(f"#w{k}",f"y:{-210*((d+6)%10)}",f"y:{-210*d}",.9+.12*k,7.05,"back.out(1.2)")
A('tl.fromTo(".sm",{y:40,opacity:.05},{y:-110,opacity:.4,duration:2.8,ease:"none",stagger:.1},6.6);'); A('tl.fromTo(".wn",{opacity:.1},{opacity:1,duration:.1,stagger:.09},6.8);')
# 4 naipe
def half(): return f'<g><path d="M540 905 L345 905 Q350 780 450 755 L630 755 Q730 780 735 905 Z" fill="#b3261e" stroke="{INK}" stroke-width="7"/><path d="M520 760 L540 900 L560 760 Z" fill="{CR}"/><path d="M345 800 q-14 -40 30 -52 l70 10 l-16 46 Z M735 800 q14 -40 -30 -52 l-70 10 l16 46 Z" fill="{GO}" stroke="{INK}" stroke-width="6"/>'+"".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{GO}"/>' for x in (490,590) for y in (800,840,880))+f'<circle cx="540" cy="690" r="62" fill="#d9b08c" stroke="{INK}" stroke-width="7"/><path d="M400 668 Q420 560 540 556 Q660 560 680 668 Q610 632 540 634 Q470 632 400 668 Z" fill="#14272b" stroke="{INK}" stroke-width="6"/><circle cx="540" cy="596" r="16" fill="{GO}"/></g>'
def card(i,l="M"): return f'<g id="{i}"><rect x="270" y="520" width="540" height="770" rx="36" fill="{CR}" stroke="{INK}" stroke-width="9"/><rect x="315" y="548" width="450" height="714" rx="10" fill="none" stroke="{VE}" stroke-width="4"/>{half()}<g transform="rotate(180 540 905)">{half()}</g>{tx(306,600,48,l,VE)}<g transform="rotate(180 540 905)">{tx(306,600,48,l,VE)}</g></g>'
scene("s4",9.5,12.3,svg("s4v",f'<rect width="1080" height="1920" fill="#0f5a43"/>'+"".join(f'<path d="M{x} {y} l34 46 l-34 46 l-34 -46 Z" fill="#0c4b38"/>' for y in range(0,1920,130) for x in range(40+(y//130%2)*70,1100,140))+card("cd"))+T("t4",165,'<b class="b3">GREGOR</b><b class="b2 y">MACGREGOR</b>')+T("t4b",400,'<em class="pill">EXMILITAR ESCOCÉS</em>'))
ft("#cd",'scaleX:0,rotation:-25,svgOrigin:"540 905"','scaleX:1,rotation:3,svgOrigin:"540 905"',.5,9.52,"back.out(1.5)"); A('tl.to("#cd",{rotation:-3,scale:1.05,svgOrigin:"540 905",duration:2.1,ease:"sine.inOut"},10.05);'); pop("#t4",9.6); pop("#t4b",10.85)
# 5 trono
thr=f'<g id="thr"><path d="M330 1240 V720 Q330 570 540 520 Q750 570 750 720 V1240 Z" fill="{GO}" stroke="{INK}" stroke-width="9"/><path d="M385 1010 V740 Q390 640 540 600 Q690 640 695 740 V1010 Z" fill="#8e1f3a" stroke="{INK}" stroke-width="6"/>'+"".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{GO}"/>' for x,y in ((460,740),(620,740),(540,690),(460,860),(620,860),(540,800),(540,920)))+f'<rect x="350" y="1000" width="380" height="85" rx="20" fill="#b32c4d" stroke="{INK}" stroke-width="7"/><path d="M270 900 H370 V950 H345 V1240 H295 V950 H270 Z M710 900 H810 V950 H785 V1240 H735 V950 H710 Z" fill="#e0a418" stroke="{INK}" stroke-width="8"/><circle cx="540" cy="512" r="32" fill="{VE}" stroke="{INK}" stroke-width="7"/></g>'
scene("s5",12.3,14.65,svg("s5v",rays(540,860,"#4c1236","#631a47",18,"ry5")+thr)+T("t5",180,'<em>SE PRESENTA COMO</em><b class="b1 y">PRÍNCIPE</b>'))
ft("#ry5",'rotation:0,svgOrigin:"540 860"','rotation:-24,svgOrigin:"540 860"',2.35,12.3,"none"); ft("#thr","y:900","y:0",.45,12.32,"back.out(1.2)"); A('tl.to("#thr",{scale:1.08,svgOrigin:"540 1200",duration:1.8,ease:"none"},12.8);'); pop("#t5",12.5)
# 6 teatro
def cur(p): return f'<g id="{p}l"><path d="M60 560 H545 V1215 H60 Z" fill="#a3182b"/>'+"".join(f'<path d="M{90+k*78} 560 V1215" stroke="#6f0d1b" stroke-width="22"/>' for k in range(6))+f'</g><g id="{p}r"><path d="M535 560 H1020 V1215 H535 Z" fill="#a3182b"/>'+"".join(f'<path d="M{570+k*78} 560 V1215" stroke="#6f0d1b" stroke-width="22"/>' for k in range(6))+'</g>'
def drop(i,label=None):
    return f'<g id="{i}"><rect x="80" y="580" width="920" height="630" fill="#8fdcf0"/><circle cx="800" cy="710" r="70" fill="{GO}"/><path d="M80 960 L250 790 L380 900 L520 760 L700 930 L850 850 L1000 940 V1210 H80 Z" fill="#6bbf8a"/><path d="M80 1040 H1000 V1210 H80 Z" fill="#e8c77c"/><path d="M80 1120 Q300 1085 540 1120 T1000 1110 V1210 H80 Z" fill="#35a7c8"/>{cathedral(430,1070,.95)}'+"".join(f'<path d="M{x} 1070 v-70 l38 -36 l38 36 v70 Z" fill="{c}" stroke="{INK}" stroke-width="5"/>' for x,c in ((590,"#fff"),(680,"#f3b6a0"),(770,"#fff"),(170,"#f3b6a0"),(240,"#fff")))+flag(880,900,.8)+'</g>'
frame=f'<path d="M40 520 H1040 V1235 H1000 V600 Q540 660 80 600 V1235 H40 Z" fill="{GO}" stroke="{INK}" stroke-width="8"/><path d="M80 604 Q160 690 240 624 Q320 700 400 634 Q470 706 540 638 Q610 706 680 634 Q760 700 840 624 Q920 690 1000 604 L1000 560 H80 Z" fill="#c21f35" stroke="{INK}" stroke-width="6"/><rect x="20" y="1205" width="1040" height="50" fill="#7a4a22" stroke="{INK}" stroke-width="8"/>'
scene("s6",14.65,17.75,svg("s6v",drop("dr6")+cur("cu")+frame)+T("t6",190,'<b class="b2 y">UN PARAÍSO</b>')+T("t6b",350,'<em class="pill">COSTA DE LA ACTUAL HONDURAS</em>'))
A('tl.to("#cul",{scaleX:.12,svgOrigin:"60 900",duration:.8,ease:"power2.inOut"},14.75);tl.to("#cur",{scaleX:.12,svgOrigin:"1020 900",duration:.8,ease:"power2.inOut"},14.75);'); pop("#t6",14.8); pop("#t6b",15.95)
ft("#s6v","scale:1","scale:1.07",3.1,14.65,"none")
# 7 parcelas
par=[]
for r in range(5):
    for c in range(7): par.append((95+c*128,590+r*124))
b=f'<g transform="rotate(-4 540 900)"><rect x="75" y="570" width="930" height="655" fill="{CR}" stroke="{INK}" stroke-width="9"/>'+"".join(f'<g class="pc"><rect x="{x}" y="{y}" width="118" height="114" fill="{["#35b26f","#f4bb4a","#4fb3bf","#e8785a"][(k*5+k//7)%4]}" stroke="{INK}" stroke-width="4"/>{tx(x+59,y+76,54,"£")}</g>' for k,(x,y) in enumerate(par))+'</g>'
scene("s7",17.75,19.12,svg("s7v",b)+T("t7",185,'<b class="b1">VENDE</b><b class="b1 y">TIERRAS</b>')); pop("#t7",17.85)
A('tl.fromTo(".pc",{opacity:0,y:-60},{opacity:1,y:0,duration:.16,stagger:.024,ease:"power2.out"},17.85);')
# 8 bonos
b=""
for k in range(6):
    b+=f'<g class="bn"><g transform="translate({-60+k*24},{70-k*26}) rotate({(-5,4,-3,6,-2,1)[k]} 540 900)"><rect x="200" y="660" width="680" height="470" fill="{CR}" stroke="{INK}" stroke-width="7"/><rect x="225" y="685" width="630" height="420" fill="none" stroke="#7a4a9a" stroke-width="7" stroke-dasharray="16 8"/>{tx(540,790,72,"BONO","#7a4a9a")}{tx(540,880,54,"POYAIS")}<path d="M300 930 H780 M300 970 H780 M300 1010 H600" stroke="#b9a88a" stroke-width="7"/><circle cx="750" cy="1030" r="46" fill="{VE}" stroke="{INK}" stroke-width="5"/></g></g>'
scene("s8",19.12,21.72,svg("s8v",b)+T("t8",190,'<em>EMITE BONOS POR</em><b class="num y n8">£<i id="n8">0</i></b>'))
A('tl.fromTo(".bn",{y:-1300},{y:0,duration:.3,stagger:.2,ease:"power2.out"},19.15);'); pop("#t8",19.2); cnt("n8",0,200000,1.5,19.4)
# 9 casa que se cierra
b=f'<rect width="1080" height="1920" fill="#26394f"/><rect y="1180" width="1080" height="740" fill="#17263a"/><g stroke="{INK}" stroke-width="9"><rect x="230" y="760" width="620" height="440" fill="#c9b59a"/><path d="M180 770 L540 560 L900 770 Z" fill="#5a4a44"/><rect x="700" y="570" width="70" height="120" fill="#8a5c44"/><rect id="wa" x="280" y="840" width="120" height="130" fill="{GO}"/><rect id="wb" x="680" y="840" width="120" height="130" fill="{GO}"/><rect x="460" y="920" width="160" height="280" fill="{GO}"/><g id="door"><rect x="460" y="920" width="160" height="280" fill="#7a2a20"/><circle cx="595" cy="1065" r="11" fill="{GO}"/></g></g><path d="M340 840 V970 M280 905 H400 M740 840 V970 M680 905 H800" stroke="{INK}" stroke-width="6"/><g id="key"><circle cx="560" cy="1130" r="34" fill="none" stroke="{GO}" stroke-width="16"/><path d="M590 1130 H700 M665 1130 v30 M690 1130 v26" stroke="{GO}" stroke-width="16"/></g>'
scene("s9",21.72,24.75,svg("s9v",b)+T("t9",170,'<b class="num y"><i id="n9">0</i></b><em>PERSONAS</em>')+T("t9b",492,'<em class="pill red">LO DEJAN TODO</em>'))
pop("#t9",21.8); cnt("n9",0,250,1.1,21.85); ft("#door",'scaleX:.1,svgOrigin:"460 1060"','scaleX:1,svgOrigin:"460 1060"',.5,22.9,"power3.in"); A('tl.to("#wa",{attr:{fill:"#16202b"},duration:.05},23.45);tl.to("#wb",{attr:{fill:"#16202b"},duration:.05},23.65);'); pop("#t9b",23.55)
ft("#key",'opacity:0,x:150,y:-260','opacity:1,x:150,y:110',.5,23.5,"bounce.out"); ft("#s9v","scale:1.0","scale:1.08",3.0,21.72,"none")
# 10 balanza
def pan(i,x,inner): return f'<g id="{i}"><path d="M{x} 700 L{x-130} 930 M{x} 700 L{x+130} 930" stroke="{CR}" stroke-width="5"/>{inner}<path d="M{x-160} 930 H{x+160} Q{x+130} 1010 {x} 1010 Q{x-130} 1010 {x-160} 930 Z" fill="{GO}" stroke="{INK}" stroke-width="7"/></g>'
co="".join(f'<g><ellipse cx="{x}" cy="{y}" rx="52" ry="20" fill="#ffd95a" stroke="{INK}" stroke-width="5"/></g>' for x,y in ((190,915),(300,915),(245,890),(190,870),(300,870),(245,845)))+tx(245,825,84,"£",GO)
no="".join(f'<g transform="rotate({r} 835 880)"><rect x="745" y="{y}" width="180" height="82" fill="#dff0d6" stroke="{INK}" stroke-width="5"/>{tx(835,y+57,44,"1 $",GR)}</g>' for r,y in ((-8,850),(6,820),(-3,785)))
b=rays(540,900,"#0d4a4f","#115a60",16,"ry10")+f'<rect x="520" y="640" width="40" height="560" fill="#b9793a" stroke="{INK}" stroke-width="7"/><path d="M380 1240 Q540 1150 700 1240 Z" fill="#b9793a" stroke="{INK}" stroke-width="7"/><g id="beam"><rect x="235" y="684" width="610" height="26" rx="13" fill="#d99a4e" stroke="{INK}" stroke-width="7"/></g><circle cx="540" cy="697" r="30" fill="{VE}" stroke="{INK}" stroke-width="7"/>'+pan("pa",245,co)+pan("pb",835,no)
scene("s10",24.75,27.05,svg("s10v",b)+T("t10",190,'<b class="b3">DINERO REAL</b><b class="b3 y">POR PAPEL</b>')); pop("#t10",24.85)
ft("#beam",'rotation:9,svgOrigin:"540 697"','rotation:-14,svgOrigin:"540 697"',1.5,25.0,"back.inOut(1.5)"); ft("#pa","y:-46","y:74",1.5,25.0,"back.inOut(1.5)"); ft("#pb","y:46","y:-74",1.5,25.0,"back.inOut(1.5)")
# 11 Atlántico
b=f'<path id="arc" pathLength="1" d="M930 640 Q520 520 170 1130" fill="none" stroke="{VE}" stroke-width="26" stroke-linecap="round"/><g id="tip"><path d="M100 1080 L160 1210 L262 1118 Z" fill="{VE}" stroke="{CR}" stroke-width="6"/></g>'+f'<g id="lo"><rect x="700" y="540" width="350" height="84" rx="8" fill="{GO}" stroke="{INK}" stroke-width="7"/>{tx(875,597,39,"GRAN BRETAÑA")}</g>'
scene("s11",27.05,28.95,svg("s11v",b)+T("t11",220,'<b class="b2">CRUZAN EL</b><b class="b2 y">ATLÁNTICO</b>')+T("t11b",1130,'<em class="pill">EN 2 BARCOS</em>')); pop("#t11",27.15); pop("#t11b",27.9); pop("#lo",27.1)
ft("#arc",'attr:{"stroke-dasharray":"1 1","stroke-dashoffset":1}','attr:{"stroke-dashoffset":0}',.8,27.2,"power1.inOut"); ft("#tip",'opacity:0,scale:.2,svgOrigin:"170 1130"','opacity:1,scale:1,svgOrigin:"170 1130"',.2,27.95)
# 12-13 los hilos se rompen y el país cae
scene("s12",28.95,32.45,svg("s12v",BG1.format("c").replace("#1d8c8c","#7a1a1a").replace("#06282d","#1a0506")+f'{strings("c",515)}<g id="cfall">{land("c")}</g><g id="dust">'+"".join(f'<circle class="ds" cx="{150+k*78}" cy="{1180+(k%3)*24}" r="{48+(k*17)%40}" fill="#c9a883" opacity="0"/>' for k in range(11))+'</g>')+T("t12",190,'<b class="b3">PERO HABÍA</b><b class="b3 y">UN PROBLEMA</b>')+T("t13",420,'<b class="b1 y">POYAIS</b><b class="b1">NO EXISTÍA</b>'))
A('tl.set("#t13",{opacity:0},28.95);'); pop("#t12",29.02)
A('tl.to("#cld",{rotation:5,svgOrigin:"560 520",duration:.3,yoyo:true,repeat:3,ease:"sine.inOut"},29.0);')
for k,(n,t) in enumerate(((1,29.35),(4,29.75),(2,30.1),(5,30.35),(3,30.5))): A(f'tl.to("#cbar .cst:nth-of-type({n})",{{opacity:0,duration:.05}},{t});')
A('tl.to("#cld",{rotation:-40,svgOrigin:"560 520",duration:.9,ease:"power2.in"},30.2);tl.fromTo("#cfall",{y:0},{y:1500,duration:.55,ease:"power2.in"},30.5);tl.to("#t12",{opacity:0,duration:.1},30.45);tl.fromTo("#cbar",{y:0},{y:-900,duration:.5,ease:"power2.in"},30.55);')
slam("#t13",30.62,s=False); A('tl.fromTo(".ds",{opacity:0,scale:.3,transformOrigin:"50% 50%"},{opacity:.4,scale:2.2,y:-110,duration:.5,stagger:.02},30.95);tl.to(".ds",{opacity:0,duration:.7},31.5);'); shake(30.78,14,30)
# 14 telón pintado
scene("s14",32.45,34.05,svg("s14v",'<g id="e14"><g id="d14">'+drop("dr14")+f'<rect x="80" y="580" width="920" height="630" fill="none" stroke="#8a5a32" stroke-width="26"/></g></g>')+T("t14",190,'<b class="b3">BUSCARON</b><b class="b2 y">LA CAPITAL</b>')+T("t14b",430,'<em class="pill">«ST. JOSEPH»</em>'))
pop("#t14",32.52); pop("#t14b",32.8); ft("#d14",'rotation:-2,svgOrigin:"540 580"','rotation:2,svgOrigin:"540 580"',1.0,32.45,"sine.inOut"); A('tl.to("#d14",{rotation:22,svgOrigin:"540 580",duration:.5,ease:"power2.in"},33.52);tl.fromTo("#e14",{y:0},{y:1500,duration:.5,ease:"power2.in"},33.55);tl.to("#t14b",{opacity:0,duration:.1},33.6);')
# 15 lianas
lia=((-20,560,"M-20 380 Q180 520 60 760 Q-20 980 180 1240"),(0,0,"M1100 420 Q900 560 1010 800 Q1100 1000 900 1240"),(0,0,"M200 -20 Q120 200 260 420 Q330 520 230 640"),(0,0,"M860 -20 Q960 160 820 380 Q760 520 880 660"),(0,0,"M-20 1000 Q300 900 520 1080 Q760 1240 1100 1080"))
b="".join(f'<path class="li" pathLength="1" d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>' for (_,_,d),c,w in zip(lia,("#2f6b3a","#3f8447","#2a5c34","#356f3e","#477f3c"),(34,30,24,26,30)))
scene("s15",34.05,35.9,svg("s15v",b)+T("t15",560,'<b class="b1">SOLO</b><b class="num y">SELVA</b>')); slam("#t15",34.1,s=False); shake(34.24,8,14)
A('tl.fromTo(".li",{attr:{"stroke-dasharray":"1 1","stroke-dashoffset":1}},{attr:{"stroke-dashoffset":0},duration:1.0,stagger:.08,ease:"power1.out"},34.1);')
# 16 mosquitos
mos=lambda i,x,y,s:f'<g transform="translate({x},{y}) scale({s})"><g id="{i}"><g class="wg"><path d="M0 -10 Q-110 -150 -150 -60 Q-110 0 0 0 Z M0 -10 Q90 -160 150 -80 Q110 0 0 0 Z" fill="#dff4f2" opacity=".75" stroke="{INK}" stroke-width="4"/></g><path d="M-20 0 Q-110 30 -150 90 Q-90 70 -10 26 Z" fill="{VE}" stroke="{INK}" stroke-width="5"/><ellipse cx="10" cy="6" rx="42" ry="30" fill="#2a2f2f" stroke="{INK}" stroke-width="5"/><circle cx="62" cy="14" r="22" fill="#2a2f2f"/><path d="M78 24 L140 78 M10 30 L40 100 L30 140 M-10 30 L-10 100 L-40 140 M30 28 L80 90 L78 130" stroke="{INK}" stroke-width="7" fill="none"/><circle cx="68" cy="9" r="6" fill="#fff"/></g></g>'
P16=((540,860,1.7),(210,700,.9),(860,680,1.0),(200,1100,.8),(890,1090,.9))
scene("s16",35.9,37.4,svg("s16v","".join(mos(f"mo{k}",*p) for k,p in enumerate(P16)))+T("t16",220,'<em>LLEGARON LAS</em><b class="b1 rd">FIEBRES</b>')); pop("#t16",35.98)
for k in range(5): ft(f"#mo{k}",f"x:{[900,-900,900,-900,900][k]},y:{-300+k*90}","x:0,y:0",.55,35.92+k*.09,"back.out(1.2)"); A(f'tl.to("#mo{k}",{{x:{30 if k%2 else -30},y:{-24+k*9},duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{36.6+k*.02:.2f});')
A('tl.fromTo(".wg",{scaleY:1,transformOrigin:"50% 100%"},{scaleY:.35,transformOrigin:"50% 100%",duration:.05,yoyo:true,repeat:27,ease:"none"},35.92);')
# 17 velas que se apagan
b=""
for k in range(7):
    x=120+k*140; y=1010-(k%2)*50
    b+=f'<rect x="{x-32}" y="{y}" width="64" height="{1230-y}" fill="{CR}" stroke="{INK}" stroke-width="6"/><path d="M{x} {y} V{y-26}" stroke="{INK}" stroke-width="7"/><g class="fl" id="fm{k}"><path d="M{x} {y-150} Q{x+48} {y-70} {x+28} {y-34} Q{x} {y-10} {x-28} {y-34} Q{x-48} {y-70} {x} {y-150} Z" fill="#ff9b2e"/><path d="M{x} {y-100} Q{x+22} {y-55} {x} {y-26} Q{x-22} {y-55} {x} {y-100} Z" fill="#fff2b0"/></g><path id="sk{k}" d="M{x} {y-30} q-30 -50 0 -90 t0 -90" fill="none" stroke="#c5cfcd" stroke-width="9" opacity="0" stroke-linecap="round"/>'
scene("s17",37.4,38.82,svg("s17v",'<rect width="1080" height="1920" fill="#050b0c" opacity=".45"/>'+b)+T("t17",250,'<b class="b2">LA MAYORÍA</b><b class="b1 rd">MURIÓ</b>')); pop("#t17",37.45)
for j,k in enumerate((1,4,0,6,3)): A(f'tl.to("#fm{k}",{{opacity:0,duration:.06}},{37.62+j*.17:.2f});tl.fromTo("#sk{k}",{{opacity:.8,y:20}},{{opacity:0,y:-70,duration:.7,immediateRender:false}},{37.66+j*.17:.2f});')
# 18 volvieron 50
scene("s18",38.82,41.12,svg("s18v",f'<g id="rg"><circle cx="540" cy="880" r="290" fill="{INK}" opacity=".88"/><circle cx="540" cy="880" r="290" fill="none" stroke="#33565a" stroke-width="40"/><circle id="rgc" pathLength="1" cx="540" cy="880" r="290" fill="none" stroke="{GO}" stroke-width="40" transform="rotate(-90 540 880)"/></g>')+T("t18",240,'<b class="b2">VOLVIERON</b>')+T("t18b",750,'<b class="num y"><i id="n18">250</i></b>')+T("t18c",460,'<em>UNOS</em>'))
pop("#t18",38.88); pop("#t18c",39.3); cnt("n18",250,50,1.2,39.0); ft("#rgc",'attr:{"stroke-dasharray":"1 1","stroke-dashoffset":0}','attr:{"stroke-dashoffset":0.8}',1.2,39.0)
# 19 ¿y MacGregor?
scene("s19",41.12,42.24,svg("s19v",f'<rect width="1080" height="1920" fill="#101c3a"/><path d="M540 -50 L60 1500 H1020 Z" fill="#fff2b0" opacity=".18"/>'+card("cd2","?"))+T("t19",190,'<b class="b2">¿Y</b><b class="b2 y">MACGREGOR?</b>')); pop("#t19",41.15)
ft("#cd2",'y:-1200','y:0',.5,41.13,"back.out(1.2)")
# 20 París
b=f'<path d="M0 0 H360 V1920 H0 Z" fill="#23408f"/><path d="M360 0 H720 V1920 H360 Z" fill="#efe9da"/><path d="M720 0 H1080 V1920 H720 Z" fill="#c62f39"/><rect width="1080" height="1920" fill="#06191c" opacity=".35"/><g id="pall"><g id="pal2">{strings("p",515)}{land("p")}</g></g><g id="ot"><g transform="rotate(7 540 1000)"><path d="M-40 930 H1120 V1090 H-40 Z" fill="{GO}" stroke="{INK}" stroke-width="10"/>{tx(540,1052,120,"¡OTRA VEZ!")}</g></g>'
scene("s20",42.24,45.5,svg("s20v",b)+T("t20",180,'<b class="b1">PARÍS</b>')+T("t20b",350,'<em class="y">EL MISMO PAÍS</em>'))
pop("#t20",42.3); pop("#t20b",43.75); ft("#pall","y:-1300","y:0",.8,42.75,"back.out(1.1)"); A('tl.fromTo("#pal2",{rotation:-2,svgOrigin:"560 400"},{rotation:3,svgOrigin:"560 400",duration:.9,yoyo:true,repeat:1,ease:"sine.inOut"},43.6);'); slam("#ot",44.5,0,"540 1000"); shake(44.66,7,14)
# 21 juicio
scene("s21",45.5,47.22,T("t21",230,'<b class="b2">JUZGADO</b><b class="b2 rd">POR FRAUDE</b>')); pop("#t21",45.6)
# 22 esposas que se abren
b=rays(540,900,"#1f8a5f","#279a6c",20,"ry22")+f'<g fill="none" stroke="{INK}" stroke-width="62"><g><circle cx="320" cy="960" r="150"/></g><g id="hc"><path d="M610 960 A150 150 0 0 1 910 960"/></g><path d="M610 960 A150 150 0 0 0 910 960"/></g><g fill="none" stroke="#cfd9dc" stroke-width="44"><circle cx="320" cy="960" r="150"/><g id="hd"><path d="M610 960 A150 150 0 0 1 910 960"/></g><path d="M610 960 A150 150 0 0 0 910 960"/></g><path d="M470 960 h140" stroke="{INK}" stroke-width="40"/><path d="M480 960 h120" stroke="{GO}" stroke-width="20" stroke-dasharray="26 10"/>'
scene("s22",47.22,48.42,svg("s22v",b)+T("t22",300,'<b class="b1 y">¡ABSUELTO!</b>')); slam("#t22",47.26,s=False); shake(47.4,7,14)
for i in ("hc","hd"): ft("#"+i,'rotation:0,svgOrigin:"910 960"','rotation:75,svgOrigin:"910 960"',.35,47.5,"back.out(2)")
ft("#ry22",'rotation:0,svgOrigin:"540 900"','rotation:16,svgOrigin:"540 900"',1.2,47.22,"none")
# 23 Caracas
b=f'<rect width="1080" height="1920" fill="#f08a4b"/><circle id="su" cx="540" cy="800" r="170" fill="#ffd98a"/><path id="m1" d="M-60 1010 L160 780 L300 860 L470 690 L640 830 L820 720 L1140 960 V1920 H-60 Z" fill="#7a3f63"/><path id="m2" d="M-60 1090 Q200 940 420 1040 T860 1000 T1140 1060 V1920 H-60 Z" fill="#4a2547"/>'+"".join(f'<path d="M{x} 1240 v-{h} h60 v{h} Z M{x-8} {1240-h} l38 -30 l38 30 Z" fill="#f3d9b0" stroke="{INK}" stroke-width="4"/>' for x,h in ((60,70),(150,100),(240,64),(720,90),(820,64),(910,110)))+cathedral(500,1240,.8,"#fff3d8","#b8472e")+f'<rect y="1240" width="1080" height="700" fill="#2b1530"/>'
scene("s23",48.42,49.78,svg("s23v",b)+T("t23",210,'<b class="b1">CARACAS</b><b class="b2 y">1845</b>')); pop("#t23",48.5); ft("#su","y:-120","y:170",1.36,48.42,"none"); ft("#m1","x:-40","x:20",1.36,48.42,"none")
# 24 sables y laurel
lv=""
for sg in (-1,1):
    for k in range(10):
        a=math.radians(100+k*15.5) if sg<0 else math.radians(80-k*15.5)
        x,y=540+315*math.cos(a),890+315*math.sin(a); rot=math.degrees(a)+(-60 if sg<0 else 240)
        lv+=f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f})"><g class="lf"><path d="M0 -62 Q42 -12 0 56 Q-42 -12 0 -62 Z" fill="{GO if k%2 else "#e0a418"}" stroke="{INK}" stroke-width="5"/></g></g>'
sab=lambda i,r:f'<g id="{i}"><g transform="rotate({r} 540 890)"><path d="M526 1090 Q500 860 560 600 Q572 860 556 1090 Z" fill="#e6eef0" stroke="{INK}" stroke-width="6"/><path d="M480 1090 H604 V1112 H480 Z" fill="{GO}" stroke="{INK}" stroke-width="6"/><rect x="524" y="1112" width="34" height="88" rx="12" fill="#8e1f3a" stroke="{INK}" stroke-width="6"/></g></g>'
scene("s24",49.78,52.16,svg("s24v",rays(540,890,"#14213d","#1b2c50",24,"ry24")+lv+sab("sa",-42)+sab("sb",42))+T("t24",190,'<em>ENTERRADO CON</em><b class="b3 y hm">HONORES MILITARES</b>'))
A('tl.fromTo(".lf",{scale:0,svgOrigin:"0 0"},{scale:1,svgOrigin:"0 0",duration:.25,stagger:.045,ease:"back.out(2)"},49.85);'); ft("#sa","x:-900,y:-500","x:0,y:0",.3,50.3,"power4.in"); ft("#sb","x:900,y:-500","x:0,y:0",.3,50.3,"power4.in"); shake(50.6,6,10); pop("#t24",49.9); ft("#ry24",'rotation:0,svgOrigin:"540 890"','rotation:18,svgOrigin:"540 890"',2.38,49.78,"none")
# 25 final
b=f'<path d="M0 0 H1080 V760 L0 1160 Z" fill="{GO}"/><path d="M0 1160 L1080 760 V1920 H0 Z" fill="#a3182b"/><path d="M0 1160 L1080 760" stroke="{INK}" stroke-width="16"/><g transform="translate(81,21) scale(.85)">{card("cd3","?")}</g>'
scene("s25",52.16,DUR,svg("s25v",b)+T("t25",170,'<b class="b0 ink">¿GENIO…</b>')+T("t25b",1215,'<b class="b2 cr">…O CRIMINAL?</b>'));
ft("#cd3",'rotation:0,svgOrigin:"540 905"','rotation:180,svgOrigin:"540 905"',.6,52.75,"back.inOut(1.4)"); A('tl.to("#cd3",{rotation:186,svgOrigin:"540 905",duration:.9,ease:"sine.inOut"},53.4);'); slam("#t25",52.18,s=False); slam("#t25b",52.8,s=False); shake(52.96,6,12)

CSS=f'''@font-face{{font-family:"Alfa";src:url(assets/alfa.woff2)}}@font-face{{font-family:"Barl";src:url(assets/barlow.woff2);font-weight:900}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#06282d}}
#root{{position:relative;width:1080px;height:1920px;background:#06282d;font-family:"Barl",sans-serif;overflow:hidden}}
#cam{{position:absolute;inset:0;z-index:1}}.bg{{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:2}}
.sc{{position:absolute;inset:0;z-index:5}}.shade{{position:absolute;inset:0;z-index:4;background:linear-gradient(180deg,rgba(4,20,23,.7) 0%,rgba(4,20,23,.25) 38%,rgba(4,20,23,.15) 58%,rgba(4,20,23,.6) 100%)}}
.low{{position:absolute;left:0;right:0;bottom:0;height:720px;z-index:8;background:linear-gradient(180deg,rgba(4,20,23,0),rgba(4,20,23,.45) 40%)}}
.t{{position:absolute;left:20px;right:20px;text-align:center}}.t b{{display:block;font-family:"Alfa";font-weight:400;font-size:100px;line-height:1.05;color:#fff;-webkit-text-stroke:16px {INK};paint-order:stroke fill;white-space:nowrap}}
.t .b0{{font-size:190px}}.t .b1{{font-size:156px}}.t .b2{{font-size:126px}}.t .b3{{font-size:88px}}.t .y{{color:{GO}}}.t .rd{{color:#ff6a4d}}.t .num{{font-size:220px}}.t .hm{{font-size:82px}}.t .cr{{font-size:116px}}.t .n8{{font-size:168px}}.t i{{font-style:normal}}
.t em{{display:block;font-style:normal;font-family:"Alfa";font-size:72px;line-height:1.2;color:#fff;-webkit-text-stroke:14px {INK};paint-order:stroke fill}}.t em.y{{color:{GO}}}
.t em.pill{{display:inline-block;font-size:50px;background:{CR};color:{INK};-webkit-text-stroke:0;padding:6px 34px;border:6px solid {INK};border-radius:8px}}.t em.pill.red{{background:{VE};color:#fff;font-size:64px}}
.t .ink{{color:{INK};-webkit-text-stroke:0}}
.cap{{position:absolute;left:40px;right:40px;top:1330px;z-index:9;display:flex;flex-wrap:wrap;justify-content:center;gap:4px 0}}
.cap span{{display:inline-block;padding:0 13px;font-weight:900;line-height:1.08;color:#fff;text-transform:uppercase;-webkit-text-stroke:14px #04161c;paint-order:stroke fill}}.cap span.k{{color:{GO}}}
.flash{{position:absolute;inset:0;z-index:10;background:#fff8e2;opacity:0}}'''
P=[f'<!doctype html><html lang="es"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/><script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>{CSS}</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">\n<audio id="voz" class="clip" src="assets/voz.mp3" data-start="0" data-duration="{VOZ}" data-volume="1"></audio><audio id="sfx" class="clip" src="assets/sfx.wav" data-start="0" data-duration="{DUR}" data-volume="0.45"></audio>\n<div id="cam">\n']
for i,(f,s,d,a,z) in enumerate(clips):
    P.append(f'<video id="bg{i}" class="clip bg" src="assets/{f}.mp4" data-start="{s}" data-duration="{d}" data-media-start="0" muted playsinline></video>\n')
    A(f'tl.fromTo("#bg{i}",{{scale:{a}}},{{scale:{z},duration:{d},ease:"none"}},{s});')
P.append(f'<div id="shade" class="clip shade" data-start="0" data-duration="{DUR}"></div>\n'+"".join(SC)+f'</div><div id="low" class="clip low" data-start="0" data-duration="52.12"></div>\n')
for k,t in enumerate(cuts):
    P.append(f'<div id="fl{k}" class="clip flash" data-start="{t-.05:.2f}" data-duration=".45"></div>\n')
    A(f'tl.fromTo("#fl{k}",{{opacity:0}},{{opacity:.45,duration:.05}},{t-.04:.2f});tl.to("#fl{k}",{{opacity:0,duration:.22}},{t+.02:.2f});')
for i,(gs,ge,ch) in enumerate(groups):
    if gs>=52.2: continue   # la pregunta final ya va en grande
    nx=groups[i+1][0] if i+1<len(groups) else DUR
    gd=min(ge+.15,nx)-gs
    n=sum(len(w) for w,_,_ in ch); fs=112 if n<=12 else(98 if n<=17 else 82)
    P.append(f'<div id="g{i}" class="clip cap" style="font-size:{fs}px" data-start="{gs:.2f}" data-duration="{gd:.2f}">'+"".join(f'<span id="g{i}w{j}" class="{"k" if w in KEY else ""}">{html.escape(w)}</span>' for j,(w,a,b) in enumerate(ch))+'</div>\n')
    if i:
        for j,(w,a,b) in enumerate(ch): A(f'tl.fromTo("#g{i}w{j}",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.15,ease:"back.out(2.6)"}},{a:.2f});')
A('window.__timelines=window.__timelines||{};window.__timelines["main"]=tl;')
P.append("</div><script>\n"+"\n".join(J)+"\n</script></body></html>")
open("/home/claude/short/index.html","w").write("".join(P)); print(len(groups),DUR)
