#!/usr/bin/env python3
"""Genera los planos (SVG, A2 vertical, escala 1:50) y verifica medidas.
Unidades en metros. x = 0..10 (izq. a der. visto desde la calle), y = 0..20 (calle a fondo)."""
import os
from collections import deque
OUT=os.path.dirname(os.path.abspath(__file__))
K=20; X0=85; Y0=52   # 1 m = 20 mm en papel (1:50)
X=lambda x:X0+K*x
Y=lambda y:Y0+K*(20-y)
mir=lambda r:(10-r[2],r[1],10-r[0],r[3])

class Planta:
    def __init__(s): s.muros=[]; s.esp=[]; s.van=[]; s.mob=[]; s.txt=[]
    def m(s,*r): s.muros.append(r)
    def e(s,n,*rs): s.esp.append((n,rs))
    # vano: tipo P(puerta) V(ventana) O(paso); dir h/v; w0,w1 caras del muro; a,b extremos
    def v(s,t,d,w0,w1,a,b,h='a',sw=1,lab=1): s.van.append((t,d,w0,w1,a,b,h,sw,lab))

def depto(p,izq,n,alto):
    """Depto izquierdo; el derecho es su espejo exacto."""
    f=(lambda *r:r) if izq else (lambda *r:mir(r))
    for r in [(0,12,.15,18.6),(1.85,12,2,18.6),(0,14.35,2,14.5),(1.85,15.45,5,15.6)]: p.m(*f(*r))
    p.e(f'{n} Sala',f(2,12.15,4.925,15.45)); p.e(f'{n} Baño',f(.15,12.15,1.85,14.35))
    p.e(f'{n} Cocina',f(.15,14.5,1.85,18.45)); p.e(f'{n} Recámara',f(2,15.6,4.925,18.45))
    def h(t,w0,w1,a,b,hg='a',sw=1,lab=1):
        if not izq: a,b=10-b,10-a; hg='b' if hg=='a' else 'a'
        p.v(t,'h',w0,w1,a,b,hg,sw,lab)
    def v(t,w0,w1,a,b,hg='a',sw=1,lab=1):
        if not izq: w0,w1=10-w1,10-w0; sw=-sw; lab=-lab
        p.v(t,'v',w0,w1,a,b,hg,sw,lab)
    h('P',12,12.15,3.95,4.85,'b',1,-1); h('V',12,12.15,2.2,3.4,lab=1); h('V',12,12.15,.7,1.3,lab=-1)
    v('P',1.85,2,13.45,14.15,'b',-1,1); v('O',1.85,2,14.5,15.4,lab=1)
    h('P',15.45,15.6,2.1,2.9,'a',1,-1); h('V',18.45,18.6,2.6,4.2,lab=-1)
    if alto: h('V',18.45,18.6,.5,1.5,lab=-1)
    else: h('P',18.45,18.6,.25,1,'a',1,-1); h('V',18.45,18.6,1.15,1.75,lab=-1)
    M=lambda k,*r:p.mob.append((k,f(*r)))
    M('r',.15,14.5,.7,17.3); M('r',.2,16.2,.65,16.8); M('q',.2,14.8,.65,15.3); M('r',.15,17.3,.8,17.95)  # barra, tarja, estufa, refri
    M('w',.35,13.0,.75,13.65); M('r',.15,12.15,.0+1.85,12.95); M('r',.3,13.95,.8,14.35)
    M('r',3.3,16.3,4.925,17.7); M('r',4.45,16.4,4.85,17.6); M('r',2.0,17.0,2.55,18.45)
    M('r',2.6,12.3,3.4,12.3); M('r',4.1,13.7,4.85,15.3); M('r',2.35,14.3,3.15,15.1)

def base(p,alto):
    p.m(0,0,.15,8.5); p.m(8.5,0,8.65,8.5); p.m(0,8.35,8.65,8.5)
    p.m(0,12,10,12.15); p.m(4.925,12,5.075,18.6); p.m(0,18.45,10,18.6)

PB=Planta(); p=PB; base(p,0)
for r in [(0,0,.15,20),(9.85,0,10,20),(0,19.85,10,20),(0,0,10,.15),(4.925,12,5.075,20),
 (2.95,0,3.1,4.1),(5.9,0,6.05,4.1),(0,3.95,6.05,4.1),(0,6.2,1.6,6.35),(1.45,6.2,1.6,8.5),
 (5.3,5.5,8.65,5.65),(5.3,5.5,5.45,8.5)]: p.m(*r)
p.e('Local 1',(.15,.15,2.95,3.95)); p.e('Local 2',(3.1,.15,5.9,3.95))
p.e('Casa Vestíbulo',(6.05,.15,8.5,5.5))
p.e('Casa Sala-comedor',(.15,4.1,6.05,5.5),(.15,5.5,5.3,6.2),(1.6,6.2,5.3,8.35))
p.e('Casa Medio baño',(.15,6.35,1.45,8.35)); p.e('Casa Cocina',(5.45,5.65,8.5,8.35))
p.e('Pasillo',(8.65,.15,9.85,8.5)); p.e('Patio central',(.15,8.5,9.85,12))
p.e('D1 Patio de servicio',(.15,18.6,4.925,19.85)); p.e('D2 Patio de servicio',(5.075,18.6,9.85,19.85))
p.v('P','h',0,.15,.4,1.35,'a',1,-1); p.v('V','h',0,.15,1.55,2.75,lab=-1)
p.v('P','h',0,.15,3.35,4.3,'a',1,-1); p.v('V','h',0,.15,4.5,5.7,lab=-1)
p.v('P','h',0,.15,6.25,7.25,'a',1,-1); p.v('P','h',0,.15,8.65,9.85,'b',1,-1)
p.v('V','h',8.35,8.5,.5,1.1,lab=1); p.v('V','h',8.35,8.5,1.9,4,lab=-1)
p.v('P','v',1.45,1.6,7.4,8.1,'b',-1,1); p.v('O','h',5.5,5.65,6.05,7.05,lab=1)
p.v('V','v',8.5,8.65,6.4,7.6,lab=1)
depto(p,1,'D1',0); depto(p,0,'D2',0)
R=lambda k,*r:p.mob.append((k,r))
R('r',5.45,7.75,8.5,8.35); R('r',7.9,5.65,8.5,7.75); R('r',6.6,7.85,7.2,8.25); R('q',8,6.7,8.4,7.3); R('r',5.45,7.0,6.1,7.7)
R('w',.25,6.45,.65,7.1); R('r',.15,7.55,.55,8.05)
R('r',.2,4.3,1.05,6.0); R('r',1.6,4.75,2.3,5.55); R('r',2.6,6.5,4.4,7.4)
for a in (2.75,3.3,3.85): R('r',a,6.05,a+.4,6.45); R('r',a,7.45,a+.4,7.85)

PA=Planta(); p=PA; base(p,1); p.m(9.85,12,10,18.6)
for r in [(0,0,8.65,.15),(3.7,0,3.85,5.5),(7.4,0,7.55,5.5),(0,5.35,7.55,5.5),(2.65,5.35,2.8,8.5),
 (2.65,6.5,8.65,6.65),(5.3,6.5,5.45,8.5)]: p.m(*r)
p.e('Casa Recámara 1',(.15,.15,3.7,5.35)); p.e('Casa Recámara 2',(3.85,.15,7.4,5.35))
p.e('Casa Escalera',(7.55,.15,8.5,5.5)); p.e('Casa Distribuidor',(2.8,5.5,8.5,6.5))
p.e('Casa Recámara 3',(.15,5.5,2.65,8.35)); p.e('Casa Baño',(2.8,6.65,5.3,8.35))
p.e('Casa Lavado',(5.45,6.65,8.5,8.35))
p.e('Circulación deptos',(3.45,8.5,8.65,9.45),(3.45,9.45,4.45,10.9),(3.45,10.9,6.2,12))
p.e('Vacío patio',(0,8.5,3.45,12),(8.65,8.5,10,9.45),(4.45,9.45,10,10.9),(6.2,10.9,10,12))
p.e('Vacío pasillo',(8.65,0,10,8.5)); p.e('Vacío patios de servicio',(0,18.6,10,20))
p.v('P','h',5.35,5.5,2.85,3.65,'b',-1,1); p.v('P','h',5.35,5.5,3.95,4.75,'a',-1,1)
p.v('P','v',2.65,2.8,5.6,6.4,'a',-1,1); p.v('P','h',6.5,6.65,4.45,5.2,'b',1,-1)
p.v('P','h',6.5,6.65,5.6,6.35,'a',1,-1)
p.v('V','h',0,.15,.9,2.9,lab=-1); p.v('V','h',0,.15,4.6,6.6,lab=-1)
p.v('V','h',8.35,8.5,.6,2.1,lab=1); p.v('V','h',8.35,8.5,3.5,4.3,lab=-1)
p.v('V','v',8.5,8.65,7,8,lab=1); p.v('V','v',8.5,8.65,2.5,4.5,lab=1)
depto(p,1,'D3',1); depto(p,0,'D4',1)
R('r',.15,4.75,2.7,5.35); R('r',4.9,4.75,7.4,5.35)
R('r',.15,1.6,2.15,3.2); R('r',.2,1.7,.6,3.1); R('r',5.4,1.6,7.4,3.2); R('r',6.95,1.7,7.35,3.1)
R('r',.15,6.8,1.15,8.35); R('r',.2,7.95,1.1,8.3)
R('r',2.8,6.65,3.6,8.35); R('w',3.75,7.65,4.15,8.3); R('r',4.65,7.85,5.3,8.35)
R('r',7.8,7.65,8.45,8.3); R('r',7.1,7.65,7.75,8.3); R('r',5.45,7.85,6.95,8.35)

# ---------- verificacion ----------
def verificar(p,nom):
    G=40 # celdas de 2.5 cm
    W,H=10*G,20*G; g=[[None]*W for _ in range(H)]
    c=lambda v:round(v*G)
    for r in p.muros+[r for _,rs in p.esp for r in rs]:
        for v in r: assert abs(v*G-c(v))<1e-6,(nom,r)
    for r in p.muros:
        for j in range(c(r[1]),c(r[3])):
            for i in range(c(r[0]),c(r[2])): g[j][i]='#'
    for n,rs in p.esp:
        for r in rs:
            for j in range(c(r[1]),c(r[3])):
                for i in range(c(r[0]),c(r[2])):
                    assert g[j][i] is None,(nom,'traslape',n,g[j][i],i/G,j/G); g[j][i]=n
    huec=[(i/G,j/G) for j in range(H) for i in range(W) if g[j][i] is None]
    assert not huec,(nom,'huecos',len(huec),huec[:3],huec[-3:])
    con=[]
    for t,d,w0,w1,a,b,*_ in p.van:
        mid=(a+b)/2
        for s in (a+.02,mid,b-.02):
            x,y=(s,(w0+w1)/2) if d=='h' else ((w0+w1)/2,s)
            assert g[int(y*G)][int(x*G)]=='#',(nom,'vano fuera de muro',t,x,y)
        q=[]
        for w in (w0-.02,w1+.02):
            x,y=(mid,w) if d=='h' else (w,mid)
            q.append('Calle' if y<0 else g[int(y*G)][int(x*G)])
        assert '#' not in q,(nom,'vano tapado',t,q)
        con.append((t,*q))
    return con
def accesos():
    con=[c for c in verificar(PB,'PB')+verificar(PA,'PA')]
    ady={}
    def u(a,b): ady.setdefault(a,set()).add(b); ady.setdefault(b,set()).add(a)
    for t,a,b in con:
        if t!='V': u(a,b)
    u('Casa Vestíbulo','Casa Sala-comedor'); u('Pasillo','Patio central')
    u('Casa Vestíbulo','Casa Escalera'); u('Casa Escalera','Casa Distribuidor'); u('Patio central','Circulación deptos')
    com={'Calle','Pasillo','Patio central','Circulación deptos'}
    todos=[n for p in (PB,PA) for n,_ in p.esp if not n.startswith('Vacío')]
    uni=lambda n:n if n.startswith('Local') else n.split()[0]
    for n in todos:
        if n in com: ok=com
        else: ok=com|{m for m in todos if uni(m)==uni(n)}
        vis={'Calle'}; q=deque(vis)
        while q:
            for w in ady.get(q.popleft(),()):
                if w in ok and w not in vis: vis.add(w); q.append(w)
        assert n in vis,('sin acceso independiente',n)
    luz={n for t,a,b in con for n in (a,b) if t=='V'}
    for n in todos:
        if any(k in n for k in ('Sala','Recámara','Cocina','Baño','baño')): assert n in luz,('sin ventana',n)
    print('OK: ambas plantas cubren 10.00 x 20.00 sin huecos ni traslapes; accesos independientes y ventanas verificados')

# ---------- dibujo ----------
F='font-family="Lato, Arial, sans-serif"'
def T(x,y,s,sz=2.4,an='middle',w=400,rot=0,c='#111'):
    r=f' transform="rotate({rot} {x:.2f} {y:.2f})"' if rot else ''
    return f'<text x="{x:.2f}" y="{y:.2f}" font-size="{sz}" text-anchor="{an}" font-weight="{w}" fill="{c}"{r}>{s}</text>'
def L(a,b,c,d,w=.18,col='#111',ex=''): return f'<line x1="{a:.2f}" y1="{b:.2f}" x2="{c:.2f}" y2="{d:.2f}" stroke="{col}" stroke-width="{w}" {ex}/>'
def B(r,fill,st='none',w=.18,ex=''):
    return f'<rect x="{X(r[0]):.2f}" y="{Y(r[3]):.2f}" width="{K*(r[2]-r[0]):.2f}" height="{K*(r[3]-r[1]):.2f}" fill="{fill}" stroke="{st}" stroke-width="{w}" {ex}/>'
AZ='#0b4f8a'
def cotas_h(pts,py,arriba):
    o=[L(X(pts[0]),py,X(pts[-1]),py,.15,AZ)]
    for v in pts: o+=[L(X(v),py-1.6,X(v),py+1.6,.15,AZ),L(X(v)-.8,py+.8,X(v)+.8,py-.8,.3,AZ)]
    for a,b in zip(pts,pts[1:]):
        m=(X(a)+X(b))/2; t=f'{b-a:.3f}' if abs(round((b-a)*100)-(b-a)*100)>.01 else f'{b-a:.2f}'
        o.append(T(m+.6,py-2.2,t,1.7,'start',rot=-90,c=AZ) if b-a<.3 else T(m,py-1,t,2.5,c=AZ))
    return o
def cotas_v(pts,px):
    o=[L(px,Y(pts[0]),px,Y(pts[-1]),.15,AZ)]
    for v in pts: o+=[L(px-1.6,Y(v),px+1.6,Y(v),.15,AZ),L(px-.8,Y(v)+.8,px+.8,Y(v)-.8,.3,AZ)]
    for a,b in zip(pts,pts[1:]):
        m=(Y(a)+Y(b))/2; t=f'{b-a:.2f}'
        o.append(T(px-2.2,m+.6,t,1.7,'end',c=AZ) if b-a<.3 else T(px-1,m,t,2.5,rot=-90,c=AZ))
    return o
def vano(t,d,w0,w1,a,b,h,sw,lab):
    o=[]
    P=(lambda s,w:(X(s),Y(w))) if d=='h' else (lambda s,w:(X(w),Y(s)))
    r=(a,w0,b,w1) if d=='h' else (w0,a,w1,b)
    o.append(B(r,'#fff'))
    l=lambda s0,q0,s1,q1,w=.2,c='#111':o.append(L(*P(s0,q0),*P(s1,q1),w,c))
    l(a,w0,a,w1); l(b,w0,b,w1)
    if t=='V':
        for q in (w0,(w0+w1)/2,w1): l(a,q,b,q,.22,'#1b75bb')
    if t=='O':
        for q in (w0,w1): o.append(L(*P(a,q),*P(b,q),.12,'#888','stroke-dasharray="1 .8"'))
    if t=='P':
        hs,os_=(a,b) if h=='a' else (b,a); fw=w1 if sw>0 else w0; e=fw+sw*(b-a)
        l(hs,fw,hs,e,.4,'#8a3b12'); x1,y1=P(hs,e); x2,y2=P(os_,fw); xh,yh=P(hs,fw)
        cr=(x1-xh)*(y2-yh)-(y1-yh)*(x2-xh); rr=K*(b-a)
        o.append(f'<path d="M{x1:.2f} {y1:.2f}A{rr:.2f} {rr:.2f} 0 0 {1 if cr>0 else 0} {x2:.2f} {y2:.2f}" fill="none" stroke="#8a3b12" stroke-width=".15"/>')
    s=f'{t if t!="O" else "Paso"} {b-a:.2f}'; m=(a+b)/2
    x,y=P(m,w1 if lab>0 else w0)
    if d=='h': o.append(T(x,y-.9 if lab>0 else y+2.2,s,1.75,c='#444'))
    else: o.append(T(x+2.2 if lab>0 else x-.9,y,s,1.75,rot=-90,c='#444'))
    return o
def escalera(r,eje,n,sube,corte):
    """n huellas; sube +1/-1 en el eje"""
    x0,y0,x1,y1=r; o=[B(r,'#fff','#111',.25)]
    for i in range(1,n):
        if eje=='y': q=y0+(y1-y0)*i/n; o.append(L(X(x0),Y(q),X(x1),Y(q),.15))
        else: q=x0+(x1-x0)*i/n; o.append(L(X(q),Y(y0),X(q),Y(y1),.15))
    if eje=='y': cx=X((x0+x1)/2); a,b=(Y(y0+.15),Y(y1-.15)); o+=[L(cx,a,cx,b,.25),f'<path d="M{cx-1} {b+2.5}L{cx} {b}L{cx+1} {b+2.5}" fill="none" stroke="#111" stroke-width=".25"/>',T(cx-1,Y((y0+y1)/2),corte,2.1,rot=-90,w=700)]
    else: cy=Y((y0+y1)/2); a,b=X(x1-.15),X(x0+.15); o+=[L(a,cy,b,cy,.25),f'<path d="M{b+2.5} {cy-1}L{b} {cy}L{b+2.5} {cy+1}" fill="none" stroke="#111" stroke-width=".25"/>',T(X((x0+x1)/2),cy-1,corte,2.1,w=700)]
    return o
COL={'Local':'#fdf0d5','Casa':'#eef4ea','Pasillo':'#ececec','Patio':'#dcefdc','D':'#e9eff8','Circulación':'#ececec','Vacío':'#fafafa'}
def color(n):
    if 'Patio de servicio' in n: return COL['Patio']
    return next((c for k,c in COL.items() if n.startswith(k)),COL['D'] if n[0]=='D' else '#fff')
def m2(p,n): return sum((r[2]-r[0])*(r[3]-r[1]) for k,rs in p.esp if k==n for r in rs)

def lamina(p,tit,num,rot,extra_antes,extra,ch,tabla,notas,arch):
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="594mm" viewBox="0 0 420 594" {F}>','<rect width="420" height="594" fill="#fff"/>','<rect x="8" y="8" width="404" height="578" fill="none" stroke="#111" stroke-width=".6"/>']
    for n,rs in p.esp:
        for r in rs: o.append(B(r,color(n)))
    o+=extra_antes
    for k,r in p.mob:
        if k=='r': o.append(B(r,'#fff','#8a8a8a',.15))
        if k=='q':
            o.append(B(r,'#fff','#8a8a8a',.15))
            for fx in (.28,.72):
                for fy in (.28,.72): o.append(f'<circle cx="{X(r[0]+(r[2]-r[0])*fx):.2f}" cy="{Y(r[1]+(r[3]-r[1])*fy):.2f}" r="1.3" fill="none" stroke="#8a8a8a" stroke-width=".15"/>')
        if k=='w': o.append(f'<ellipse cx="{X((r[0]+r[2])/2):.2f}" cy="{Y((r[1]+r[3])/2):.2f}" rx="{K*(r[2]-r[0])/2:.2f}" ry="{K*(r[3]-r[1])/2:.2f}" fill="#fff" stroke="#8a8a8a" stroke-width=".15"/>')
    for r in p.muros: o.append(B(r,'#2b2b2b'))
    for v in p.van: o+=vano(*v)
    o+=extra
    for x,y,ls in rot:
        w=max(len(s) for s in ls)*1.32+2; h=3.3*len(ls)+1
        o.append(f'<rect x="{X(x)-w/2:.2f}" y="{Y(y)-3.1:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#fff" fill-opacity=".82"/>')
        for i,s in enumerate(ls): o.append(T(X(x),Y(y)+3.3*i,s,2.7 if i==0 else 2.35,w=700 if i==0 else 400))
    o+=cotas_h(ch['abajo'],Y(0)+14,0)+cotas_h([0,10],Y(0)+23,0)
    o+=cotas_h(ch['arriba'],Y(20)-8,1)+cotas_h([0,10],Y(20)-17,1)
    o+=cotas_v(ch['izq'],X(0)-12)+cotas_v(ch['izq2'],X(0)-24)+cotas_v([0,20],X(0)-34)+cotas_v(ch['der'],X(10)+13)
    o.append(T(X(5),Y(0)+31,'C A L L E   (frente 10.00 m)',4,w=700))
    # panel derecho
    y=52; px=312
    def H(s):
        nonlocal y; o.append(T(px,y,s,3.6,'start',700)); o.append(L(px,y+1.5,408,y+1.5,.25)); y+=7
    H('SUPERFICIES ÚTILES (m²)')
    for n,a in tabla: o.append(T(px,y,n,2.6,'start')); o.append(T(408,y,f'{a:.2f}',2.6,'end')); y+=4.3
    y+=5; H('SIMBOLOGÍA')
    for s in ['P = puerta · V = ventana · Paso = vano sin puerta','Número junto al vano = ancho libre en m','Azul = cotas en m · Muro lleno = 0.15 m','Cotas de cuartos: ancho × fondo, a paños interiores']: o.append(T(px,y,s,2.5,'start')); y+=4.2
    y+=5; H('NOTAS')
    for s in notas: o.append(T(px,y,s,2.5,'start')); y+=4.2
    # escala grafica
    sy=522
    for i in range(5): o.append(f'<rect x="{X(i)}" y="{sy}" width="20" height="2.5" fill="{"#111" if i%2==0 else "#fff"}" stroke="#111" stroke-width=".2"/>')
    for i in range(6): o.append(T(X(i),sy-1.5,str(i)+(' m' if i==5 else ''),2.5))
    o.append('<rect x="8" y="540" width="404" height="46" fill="none" stroke="#111" stroke-width=".5"/>')
    o+=[T(16,555,'CASA + 2 LOCALES + 4 DEPARTAMENTOS',7,'start',700),T(16,565,'Terreno 10.00 × 20.00 m (200 m²)',4.2,'start'),T(16,574,'Anteproyecto. No es plano estructural ni ejecutivo: requiere revisión de arquitecto o DRO local.',3,'start')]
    o+=[L(285,540,285,586,.3),T(292,555,tit,7,'start',700),T(292,565,'Escala 1:50 en hoja A2 · cotas en metros',3.4,'start'),T(292,574,f'Lámina {num} de 2 · Diciembre 2026',3.4,'start')]
    o.append('</svg>'); open(os.path.join(OUT,arch),'w',encoding='utf-8').write('\n'.join(o))

def rot_dep(n,m):
    f=(lambda x:x) if m else (lambda x:10-x)
    return [(f(3.35),13.75,[f'{n} · Sala','2.925 × 3.30']),(f(1.27),13.3,['Baño','1.70 × 2.20']),(f(1.25),16.1,['Cocina','1.70 × 3.95']),(f(3.45),17.0,['Recámara','2.925 × 2.85'])]
def main():
    accesos()
    dt=lambda p,n:sum(m2(p,f'{n} {k}') for k in ('Sala','Baño','Cocina','Recámara'))
    es_int=escalera((7.55,1.3,8.5,5.5),'y',15,1,'SUBE 16 peraltes')
    es_ext=escalera((4.45,8.5,8.65,9.45),'x',15,-1,'SUBE a deptos 3 y 4 · 16 peraltes')
    das='stroke-dasharray="1.6 1.1"'
    proy=[B(r,'none','#777',.2,das) for r in [(3.45,8.5,4.45,10.9),(3.45,10.9,6.2,12)]]
    arbol=[f'<circle cx="{X(1.3)}" cy="{Y(10.3)}" r="{q}" fill="#b9dcb4" stroke="#4d8a47" stroke-width=".2"/>' for q in (11,5)]
    cv=[0,.15,3.95,4.1,5.5,5.65,8.35,8.5,12,12.15,14.35,14.5,18.45,18.6,19.85,20]
    dep=[0,.15,1.85,2,4.925,5.075,8,8.15,9.85,10]
    der=[0,8.5,12,12.15,15.45,15.6,18.45,18.6,19.85,20]
    zon=[0,8.5,12,18.6,20]
    lamina(PB,'PLANTA BAJA','1',
     [(1.55,2.4,['LOCAL 1','2.80 × 3.80']),(4.5,2.4,['LOCAL 2','2.80 × 3.80']),(6.8,2.9,['CASA','Vestíbulo','2.45 × 5.35']),
      (3.9,5.2,['CASA · Sala-comedor','5.15 × 4.25 máx.']),(.99,7.05,['½ Baño','1.30 × 2.00']),(6.95,7.3,['Cocina','3.05 × 2.70']),
      (9.25,4.6,['PASILLO','1.20 libre','a cielo abierto']),(7.6,10.7,['PATIO CENTRAL','9.70 × 3.50']),
      (2.55,19.3,['Patio serv. D1','4.775 × 1.25']),(7.45,19.3,['Patio serv. D2','4.775 × 1.25'])]+rot_dep('DEPTO 1',1)+rot_dep('DEPTO 2',0),
     arbol,es_int+es_ext+proy+[T(X(4.95),Y(11.4),'proyección de galería PA',1.9,c='#555')]+[T(X(a),Y(0)+7,s,2.5,w=700,c='#8a3b12') for a,s in ((.875,'Acceso Local 1'),(3.825,'Acceso Local 2'),(6.75,'Acceso Casa'),(9.25,'Acceso Deptos'))],
     dict(abajo=[0,.15,2.95,3.1,5.9,6.05,8.5,8.65,9.85,10],arriba=dep,izq=cv,izq2=zon,der=der),
     [('Local 1',m2(PB,'Local 1')),('Local 2',m2(PB,'Local 2')),('Casa, planta baja',sum(m2(PB,n) for n,_ in PB.esp if n.startswith('Casa'))),('Depto 1',dt(PB,'D1')),('Depto 2',dt(PB,'D2')),('Pasillo lateral',m2(PB,'Pasillo')),('Patio central',m2(PB,'Patio central')),('Patios de servicio (2)',2*m2(PB,'D1 Patio de servicio'))],
     ['Deptos 1 y 2 son espejo exacto.','Entrepiso: 2.80 m de piso a piso.','Escaleras: 16 peraltes de 0.175 y','15 huellas de 0.28; ancho 0.95.','El patio da luz a salas y baños; los','patios de servicio, a cocinas y recámaras.','Escalera exterior y galería sobre el patio.'],'planta-baja.svg')
    vac=[L(X(8.65),Y(0),X(10),Y(8.5),.12,'#bbb'),L(X(10),Y(0),X(8.65),Y(8.5),.12,'#bbb'),L(X(0),Y(18.6),X(10),Y(20),.12,'#bbb'),L(X(10),Y(18.6),X(0),Y(20),.12,'#bbb'),L(X(0),Y(8.5),X(3.45),Y(12),.12,'#bbb'),L(X(3.45),Y(8.5),X(0),Y(12),.12,'#bbb')]
    lin=[B((0,0,10,20),'none','#111',.35)]
    bar=[L(X(a),Y(b),X(c),Y(d),.5,'#666') for a,b,c,d in [(3.45,8.5,3.45,12),(4.45,9.45,4.45,10.9),(4.45,10.9,6.2,10.9),(6.2,10.9,6.2,12),(4.45,9.45,8.65,9.45)]]
    lamina(PA,'PLANTA ALTA','2',
     [(2.6,3.9,['CASA · Recámara 1','3.55 × 5.20']),(5.2,3.9,['CASA · Recámara 2','3.55 × 5.20']),(1.75,6.65,['Recámara 3','2.50 × 2.85']),
      (4.03,7.25,['Baño','2.50 × 1.70']),(6.7,7.4,['Lavado','3.05 × 1.70']),(6.6,6.1,['Distribuidor 5.70 × 1.00']),
      (9.3,4.6,['VACÍO','pasillo abajo']),(1.6,10.4,['VACÍO','patio central']),(7.9,10.7,['VACÍO','patio central']),(5,19.3,['VACÍO · patios de servicio abajo']),
      (3.95,10.3,['Puente','1.00 × 1.45']),(5.3,11.35,['Galería','2.75 × 1.10']),(3.95,9.05,['Descanso','1.00 × 0.95'])]+rot_dep('DEPTO 3',1)+rot_dep('DEPTO 4',0),
     vac,(escalera((7.55,1.3,8.5,5.5),'y',15,1,'LLEGA de planta baja')+escalera((4.45,8.5,8.65,9.45),'x',15,-1,'LLEGA del patio'))+bar+lin+[T(X(8.025),Y(.7),'vacío',2,c='#555'),T(X(1.42),Y(5.0),'clóset',2,c='#555'),T(X(6.15),Y(5.0),'clóset',2,c='#555')],
     dict(abajo=[0,.15,3.7,3.85,7.4,7.55,8.5,8.65,10],arriba=dep,izq=[0,.15,5.35,5.5,8.35,8.5,12,12.15,14.35,14.5,18.45,18.6,20],izq2=zon,der=[0,5.5,6.5,6.65,8.35,8.5,9.45,10.9,12,12.15,15.45,15.6,18.45,18.6,20]),
     [('Casa, planta alta (sin escalera)',sum(m2(PA,n) for n,_ in PA.esp if n.startswith('Casa') and n!='Casa Escalera')),('Depto 3',dt(PA,'D3')),('Depto 4',dt(PA,'D4')),('Escalera, puente y galería',m2(PA,'Circulación deptos'))],
     ['Deptos 3 y 4 repiten a 1 y 2.','Barandal de 0.90 m en escalera,','puente y galería (línea gris gruesa).','Ventanas del baño y lavado de la casa:','altas, antepecho 1.80, por privacidad.','Muros de recámaras sobre locales no','coinciden con los de abajo: llevan trabe.'],'planta-alta.svg')
main()
