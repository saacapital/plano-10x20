#!/usr/bin/env python3
"""Orden 3 - esquina 24.00 x 20.00. Genera plantas SVG 1:50 (A1 horizontal), geometria.json y tabla de cumplimiento.
Metros. x=0..24 (izq. a der. visto desde la calle del frente), y=0..20 (frente a fondo). Calle lateral en x=24; vecinos en x=0 y y=20.
Si falla una verificacion, no escribe nada."""
import os,json,math
from collections import deque
OUT=os.environ.get('SALIDA') or os.path.dirname(os.path.abspath(__file__))
K=20; X0=100; Y0=66; AN=24; FO=20
X=lambda x:X0+K*x
Y=lambda y:Y0+K*(FO-y)
ENTREPISO=2.80; LOSA=.15; LIBRE=round(ENTREPISO-LOSA,2); PRETIL=.90; BARDA_PA=1.10
R3=lambda v:round(v,4)

class Planta:
    def __init__(s): s.muros=[]; s.esp=[]; s.van=[]; s.mob=[]
    def m(s,*r): s.muros.append(tuple(map(R3,r)))
    def e(s,n,*rs): s.esp.append((n,[tuple(map(R3,r)) for r in rs]))
    # vano: P puerta, V ventana, O paso; dir h/v; w0,w1 caras del muro; a,b extremos; sill/alto para fachadas
    def v(s,t,d,w0,w1,a,b,h='a',sw=1,lab=1,sill=0,alto=2.10): s.van.append((t,d,R3(w0),R3(w1),R3(a),R3(b),h,sw,lab,sill,alto))

# ---------- planta baja ----------
Y_LOC=7.1; Y_CAJ=14.3                       # fin de locales / inicio de cajones del fondo: maniobra de 7.20
BLQ=(4.825,1.6,11.325,7.1)                  # bloque de 2 cajones atras de los locales 1 y 2
CAJ={i+1:(x,Y_CAJ,R3(x+2.7),R3(Y_CAJ+5.5)) for i,x in enumerate([.2,2.9,5.8,8.5,11.4,14.1,17.0,19.7])}
CAJ[9]=(4.825,1.6,7.525,7.1); CAJ[10]=(7.525,1.6,11.325,7.1)   # el 10 es de 5.50 x 3.80 (discapacidad)
JUNTA=[(0,0,.05,20),(.05,19.95,24,20)]
ESC=(22.55,14.1,23.85,18.6); VEST=(22.55,18.6,23.85,19.8)       # un tramo de 16 peraltes, sube hacia el frente
PB=Planta(); p=PB
for r in [(.05,0,24,.15),(.05,0,.2,19.95),(.05,19.8,24,19.95),(23.85,0,24,Y_LOC),(23.85,Y_CAJ,24,19.95),
          (.05,6.95,4.825,Y_LOC),(11.325,6.95,24,Y_LOC),(4.675,1.45,4.825,Y_LOC),(11.325,1.45,11.475,Y_LOC),(4.675,1.45,11.475,1.6),
          (8,0,8.15,1.6),(15.95,0,16.1,Y_LOC),(17.85,3.6,18,Y_LOC),(17.85,3.6,24,3.75),
          (.2,5.7,2,5.85),(1.85,5.7,2,6.95),(14.15,5.7,15.95,5.85),(14.15,5.7,14.3,6.95),(16.1,5.7,17.85,5.85),(18,5.7,19.8,5.85),(19.65,5.7,19.8,6.95),
          (22.4,Y_CAJ,22.55,19.8),(22.4,Y_CAJ,24,14.45)]: p.m(*r)
COLS=[(x,y,x+.2,y+.3) for x in (5.6,11.2,16.8) for y in (14.3,17.0)]
for r in COLS: p.m(*r)
p.e('Local 1',(.2,.15,4.675,5.7),(2,5.7,4.675,6.95),(4.675,.15,8,1.45)); p.e('Local 1 Baño',(.2,5.85,1.85,6.95))
p.e('Local 2',(11.475,.15,15.95,5.7),(11.475,5.7,14.15,6.95),(8.15,.15,11.475,1.45)); p.e('Local 2 Baño',(14.3,5.85,15.95,6.95))
p.e('Local 3',(16.1,.15,23.85,3.6),(16.1,3.6,17.85,5.7)); p.e('Local 3 Baño',(16.1,5.85,17.85,6.95))
p.e('Local 4',(18,3.75,23.85,5.7),(19.8,5.7,23.85,6.95)); p.e('Local 4 Baño',(18,5.85,19.65,6.95))
p.e('Maniobra',(.2,Y_LOC,24,Y_CAJ))
for i,r in CAJ.items(): p.e(f'Cajón {i}',r)
p.e('Franja de columnas',*[(x,a,x+.2,b) for x in (5.6,11.2,16.8) for a,b in ((14.6,17.0),(17.3,19.8))])
p.e('Escalera',(22.55,14.45,23.85,18.6)); p.e('Vestíbulo',VEST); p.e('Junta',*JUNTA)
def vit(d,w0,w1,a,b,lab): p.v('V',d,w0,w1,a,b,lab=lab,sill=.1,alto=2.3)
def pta(d,w0,w1,a,b,h,sw,lab): p.v('P',d,w0,w1,a,b,h,sw,lab,alto=2.4)
vit('h',0,.15,.5,2.9,-1); pta('h',0,.15,3.2,4.4,'a',1,-1); vit('h',0,.15,4.9,7.7,-1)
vit('h',0,.15,8.45,11.25,-1); pta('h',0,.15,11.75,12.95,'b',1,-1); vit('h',0,.15,13.25,15.65,-1)
vit('h',0,.15,16.4,18.8,-1); pta('h',0,.15,19.1,20.3,'a',1,-1); vit('h',0,.15,20.6,23.5,-1)
vit('v',23.85,24,.5,3.3,1); pta('v',23.85,24,4.05,5.25,'a',-1,1); vit('v',23.85,24,5.45,6.65,1)
for x,m in ((.2,0),(14.3,1),(16.1,0),(18,0)):                                  # banos de locales
    q=(lambda a,b:(x+a,x+b)) if not m else (lambda a,b:(x+1.65-b,x+1.65-a))
    p.v('P','h',5.7,5.85,*q(.9,1.6),'a' if m else 'b',-1,1); p.v('V','h',6.95,7.1,*q(.55,1.15),lab=1,sill=1.6,alto=.6)
    a,b=q(.15,.55); p.mob.append(('w',(a,6.15,b,6.8))); a,b=q(1.05,1.6); p.mob.append(('r',(a,6.4,b,6.95)))
pta('v',23.85,24,18.7,19.7,'b',-1,1)

# ---------- departamentos (planta alta) ----------
MUEB={}
def depto(p,n,x0,a,b,esp,yb,s,g,bd,bk,dw):
    """a=ancho sala/recamara, b=ancho cocina/bano; v=0 en la cara de la galeria, s=+1/-1 sentido hacia el fondo del depto."""
    w=a+.1+b; r0=.15+g; r1=r0+.1; r2=r1+bk
    fx=(lambda u:x0+w-u) if esp else (lambda u:x0+u); fy=lambda v:yb+s*v
    def f(u0,v0,u1,v1): x=sorted((fx(u0),fx(u1))); y=sorted((fy(v0),fy(v1))); return tuple(map(R3,(x[0],y[0],x[1],y[1])))
    p.m(*f(a,.15,a+.1,.15+bd+.1)); p.m(*f(a,.15+bd,w,.15+bd+.1)); p.m(*f(0,r0,w,r1)); p.m(*f(a,r1,a+.1,r2))
    p.e(f'{n} Sala',f(0,.15,a,r0)); p.e(f'{n} Baño',f(a+.1,.15,w,.15+bd)); p.e(f'{n} Paso',f(a,.25+bd,w,r0))
    p.e(f'{n} Recámara',f(0,r1,a,r2)); p.e(f'{n} Cocina',f(a+.1,r1,w,r2))
    def h(t,v0,v1,u0,u1,hg='a',sw=1,lab=1,**k):
        x=sorted((fx(u0),fx(u1))); y=sorted((fy(v0),fy(v1)))
        if esp: hg='b' if hg=='a' else 'a'
        p.v(t,'h',*y,*x,hg,sw*s,lab*s,**k)
    h('P',0,.15,a-1,a-.1,'b',1,-1); h('V',0,.15,.1,1.6,lab=-1,sill=.9,alto=1.2); h('V',0,.15,w-.65,w-.05,lab=-1,sill=1.5,alto=.6)
    h('P',.15+bd,.25+bd,a+.15,a+.15+dw,'a',-1,1); h('P',r0,r1,a-.9,a-.1,'b',1,-1); c=a+.1+b/2; h('O',r0,r1,c-.45,c+.45,lab=-1)
    h('V',r2,r2+.15,(a-1.5)/2,(a+1.5)/2,lab=1,sill=.9,alto=1.2); h('V',r2,r2+.15,c-.5,c+.5,lab=1,sill=1.1,alto=1.0)
    M=lambda k,*r:p.mob.append((k,f(*r)))
    M('r',a+.1,.15,a+.9,.95); M('w',w-.55,.17,w-.15,.82); M('r',w-.55,1.25,w,1.8)
    MUEB[n]={'Regadera':f(a+.1,.15,a+.9,.95),'Excusado':f(w-.7,.15,w,1.2),'Lavabo':f(w-.7,1.2,w,1.9)}
    M('r',a+.1,r2-.6,w,r2); M('q',a+.15,r2-.55,a+.65,r2-.05); M('r',a+.8,r2-.52,w-.1,r2-.1); M('r',w-.65,r1+1.05,w,r1+1.7)
    M('r',0,r2-1.9,1.35,r2); M('r',.1,r2-.4,1.25,r2-.05); M('r',a-.6,r1+.95,a,r1+2.3)
    M('r',0,1.15,.8,2.75); M('r',1.1,1.5,1.7,2.3)
    return f
PA=Planta(); p=PA
FR=[.2,4.95,9.7,14.45,19.2]; TR=[.2,4.65,9.1,13.55,18.0]
for r in [(.05,0,24,.15),(.05,5.95,24,6.1),(.05,0,.2,19.95),(.05,19.8,24,19.95),(23.85,0,24,19.95),(.05,11,22.55,11.15),(.05,17.1,22.55,17.25),(22.4,11,22.55,19.8)]: p.m(*r)
for x in FR[1:]: p.m(x-.15,0,x,6.1)
for x in TR[1:]: p.m(x-.15,11,x,17.25)
FFR=[];FTR=[]
for i,x in enumerate(FR): FFR.append(depto(p,f'D{i+1}',x,2.95 if i==4 else 2.9,1.6,i%2==0,6.1,-1,2.9,1.75,2.8,.7))
for i,x in enumerate(TR): FTR.append(depto(p,f'D{i+6}',x,2.8 if i==4 else 2.7,1.5,i%2==0,11,1,2.85,1.85,3.0,.6))
p.v('V','v',23.85,24,3.6,5.1,lab=1,sill=.9,alto=1.2)                            # sala de esquina
PLAT=[(.2,6.1,23.85,7.3),(22.55,7.3,23.85,9.8),(.2,9.8,23.85,11),(22.55,11,23.85,14.1)]   # galerias, puente y llegada
PATC=(.2,7.3,22.55,9.8); PATP=(.2,17.25,22.4,19.8)
p.e('Circulación',*PLAT); p.e('Escalera',ESC); p.e('Vacío vestíbulo',VEST); p.e('Vacío patio central',PATC); p.e('Vacío patio posterior',PATP); p.e('Junta',*JUNTA)

# ---------- verificacion geometrica ----------
RAIL=[(.2,7.3,22.55,7.3),(22.55,7.3,22.55,9.8),(.2,9.8,22.55,9.8)]
def verificar(p,nom):
    G=40; W,H=AN*G,FO*G; g=[[None]*W for _ in range(H)]; c=lambda v:round(v*G)
    for r in p.muros+[r for _,rs in p.esp for r in rs]:
        for v in r: assert abs(v*G-c(v))<1e-6,(nom,'fuera de reticula',r)
        assert 0<=r[0]<r[2]<=AN and 0<=r[1]<r[3]<=FO,(nom,r)
    for r in p.muros:
        for j in range(c(r[1]),c(r[3])):
            for i in range(c(r[0]),c(r[2])): g[j][i]='#'
    for n,rs in p.esp:
        for r in rs:
            for j in range(c(r[1]),c(r[3])):
                for i in range(c(r[0]),c(r[2])):
                    assert g[j][i] is None,(nom,'traslape',n,g[j][i],i/G,j/G); g[j][i]=n
    hue=[(i/G,j/G) for j in range(H) for i in range(W) if g[j][i] is None]
    assert not hue,(nom,'huecos',len(hue),hue[:3],hue[-3:])
    con=[]
    for v in p.van:
        t,d,w0,w1,a,b=v[:6]; mid=(a+b)/2
        for s in (a+.02,mid,b-.02):
            x,y=(s,(w0+w1)/2) if d=='h' else ((w0+w1)/2,s)
            assert g[int(y*G)][int(x*G)]=='#',(nom,'vano fuera de muro',t,x,y)
        for s in (a+.02,b-.02):
            q=[]
            for w in (w0-.02,w1+.02):
                x,y=(s,w) if d=='h' else (w,s); q.append('Calle' if y<0 else 'Calle lateral' if x>AN else g[int(y*G)][int(x*G)])
            assert '#' not in q and 'Junta' not in q,(nom,'vano tapado',t,x,y,q)
        con.append((v,*q))
    return con,g
CPB,GPB=verificar(PB,'PB'); CPA,GPA=verificar(PA,'PA'); CON=CPB+CPA
CALLES={'Calle','Calle lateral'}
def accesos():
    ady={}
    def u(a,b): ady.setdefault(a,set()).add(b); ady.setdefault(b,set()).add(a)
    for v,a,b in CON:
        if v[0]!='V': u(a,b)
    # bordes abiertos (sin muro): se comprueban sobre la reticula, no se suponen
    G=40
    def abierto(g,n1,n2):
        return sum(1 for j in range(FO*G) for i in range(AN*G) if g[j][i]==n1 and ((i+1<AN*G and g[j][i+1]==n2) or (j+1<FO*G and g[j+1][i]==n2) or (i and g[j][i-1]==n2) or (j and g[j-1][i]==n2)))/G
    ancho=sum(1 for j in range(FO*G) if GPB[j][AN*G-1]=='Maniobra')/G
    assert ancho>=7.2-1e-9,('entrada de autos',ancho); u('Calle lateral','Maniobra')
    for i,r in CAJ.items():
        assert abierto(GPB,f'Cajón {i}','Maniobra')>=r[2]-r[0]-1e-9,('cajon sin salida a la maniobra',i); u(f'Cajón {i}','Maniobra')
        # 7.20 m libres frente a cada cajon
        for j in range(round(Y_LOC*G),round((Y_LOC+7.2)*G)):
            for k in range(round(r[0]*G),round(r[2]*G)): assert GPB[j][k]=='Maniobra',('maniobra invadida',i,k/G,j/G)
    for g,a,b,m in ((GPB,'Vestíbulo','Escalera',1.2),(GPA,'Escalera','Circulación',1.2)): assert abierto(g,a,b)>=m-1e-9,(a,b); u(a,b)
    for n in DEP: assert abierto(GPA,n+' Sala',n+' Paso')>=.9-1e-9,(n,'paso'); u(n+' Sala',n+' Paso')
    com={'Calle','Calle lateral','Vestíbulo','Escalera','Circulación','Maniobra'}
    todos=[n for p in (PB,PA) for n,_ in p.esp if not n.startswith(('Vacío','Junta','Franja'))]
    uni=lambda n:' '.join(n.split()[:2]) if n.startswith(('Local','Cajón')) else n.split()[0]
    for n in todos:
        # los deptos deben alcanzarse SIN pasar por la maniobra de autos
        ok=(com if n in com or n.startswith('Cajón') else com-{'Maniobra'})|{m for m in todos if uni(m)==uni(n)}
        vis=set(CALLES); q=deque(vis)
        while q:
            for w in ady.get(q.popleft(),()):
                if w in ok and w not in vis: vis.add(w); q.append(w)
        assert n in vis,('sin acceso independiente',n)
    for n in todos:
        if n[0]=='D' and 'Paso' not in n:
            assert any(v[0]=='V' and n in (a,b) and (a if b==n else b).startswith(('Calle','Vacío patio','Circulación')) for v,a,b in CPA),('sin ventana al exterior',n)
DEP=[f'D{i}' for i in range(1,11)]
accesos()

# ---------- cumplimiento ----------
def rects(n): return next(rs for p in (PB,PA) for k,rs in p.esp if k==n)
def area(n): return sum((r[2]-r[0])*(r[3]-r[1]) for r in rects(n))
def lado(n): return min(min(r[2]-r[0],r[3]-r[1]) for r in rects(n))
def ventana(n): return sum((v[5]-v[4])*v[10] for v,a,b in CON if v[0]=='V' and n in (a,b))
cruza=lambda a,b:a[0]<b[2]-1e-9 and b[0]<a[2]-1e-9 and a[1]<b[3]-1e-9 and b[1]<a[3]-1e-9
dentro=lambda a,b:a[0]>=b[0]-1e-9 and a[1]>=b[1]-1e-9 and a[2]<=b[2]+1e-9 and a[3]<=b[3]+1e-9
FALLAS=[]; FILAS=[]; CUARTOS=[]
def ok(c,q):
    if not c: FALLAS.append(q)
    return c
MIN={'Recámara':((7.00,2.70),(7.29,2.70)),'Sala':((7.30,2.70),(7.29,2.70)),'Cocina':((3.00,1.50),(3.30,1.50)),'Baño':((None,None),(2.73,1.30))}
for n,_ in sorted(PA.esp,key=lambda e:int(e[0].split()[0][1:]) if e[0][0]=='D' else 99):
    t=n.split()[-1]
    if n[0]=='D' and n[1].isdigit() and t in MIN:
        A,Ld,V=area(n),lado(n),ventana(n); (ma,ml),(ca,cl)=MIN[t]
        for m,v in ((ma,A),(ml,Ld),(ca,A),(cl,Ld)):
            if m: ok(v>=m-1e-9,(n,v,m))
        pc=.15 if t in('Recámara','Sala') else (.10 if t=='Cocina' else 0)
        ok(V>=A*.10-1e-9,(n,'ventana 10%',V,A*.1)); ok(V>=(A*pc if pc else .16)-1e-9,(n,'ventana CEV',V)); ok(V/2>=A*.05-1e-9,(n,'ventilacion 5%',V/2)); ok(LIBRE>=2.5,(n,'altura'))
        CUARTOS.append((n,A,Ld,V,ma,ml,ca,cl,pc))
        if t=='Recámara': ok(A-.81>=7.29,(n,'recamara descontando closet',A-.81))
def fila(esp,med,mc,art,me,sec,cumple): ok(cumple,(esp,med)); FILAS.append((esp,med,mc,art,me,sec))
def esp_min(a,mc,me=None): return a>=mc-1e-9 and (me is None or a>=me-1e-9)
NDEP=len({n.split()[0] for n,_ in PA.esp+PB.esp if n[0]=='D' and n[1].isdigit()})
BUENOS=[i for i,r in CAJ.items() if abs(r[3]-r[1]-5.5)<1e-9 and r[2]-r[0]>=2.7-1e-9]
fila('Departamentos contra cajones',f'{NDEP} deptos, {len(BUENOS)} cajones','1 por vivienda de hasta 60 m²','159-I','—','',NDEP<=len(BUENOS) and len(BUENOS)==len(CAJ))
assert NDEP<=len(BUENOS),('REGLA DURA: mas deptos que cajones',NDEP,len(BUENOS))
for n in DEP: ok(sum(area(f'{n} {k}') for k in ('Sala','Baño','Cocina','Recámara','Paso'))<=60,(n,'mas de 60 m2'))
i_,j_=[r for r in CAJ.items()][0],CAJ[10]
fila('Cajones 1 a 9, en batería',f'5.50 × {min(CAJ[i][2]-CAJ[i][0] for i in range(1,10)):.2f} m','5.50 × 2.70 m','159-V','5.40 × 2.40 m (grande)','Tabla 703.2',all(CAJ[i][3]-CAJ[i][1]>=5.5-1e-9 for i in CAJ))
fila('Cajón 10, para discapacidad',f'{j_[3]-j_[1]:.2f} × {j_[2]-j_[0]:.2f} m','5.50 × 3.80 m, 1 por cada 50 o fracción','159-VIII','—','',j_[2]-j_[0]>=3.8-1e-9)
fila('Circulación de autos a 90°, ancho',f'{Y_CAJ-Y_LOC:.2f} m','7.20 m','159-VI','—','',Y_CAJ-Y_LOC>=7.2-1e-9)
fila('Entrada de autos por la calle lateral',f'{Y_CAJ-Y_LOC:.2f} m','2 carriles de 3.50 m (solo estacionamiento público)','161','—','',Y_CAJ-Y_LOC>=7)
def en_reg(r,rs): return any(dentro(r,q) for q in rs)
for nm,ns in (('Baño deptos 1 a 5',DEP[:5]),('Baño deptos 6 a 10',DEP[5:])):
    for mu,mm in (('Regadera',(.70,.70)),('Excusado',(.70,1.05)),('Lavabo',(.70,.70))):
        bien=True; s=None
        for n in ns:
            q=list(MUEB[n].values()); room=rects(n+' Baño')[0]; r=MUEB[n][mu]; s=sorted((r[2]-r[0],r[3]-r[1]))
            bien&=all(dentro(z,room) for z in q) and not any(cruza(a,b) for i,a in enumerate(q) for b in q[i+1:]) and s[0]>=mm[0]-1e-9 and s[1]>=mm[1]-1e-9
        fila(f'{nm}: {mu.lower()}',f'{s[0]:.2f} × {s[1]:.2f} m',f'{mm[0]:.2f} × {mm[1]:.2f} m','Tabla 22 (Título 7º)','Regadera 0.80 × 0.80 m' if mu=='Regadera' else '—','814.3' if mu=='Regadera' else '',bien)
LB=[rects(f'Local {i} Baño')[0] for i in range(1,5)]
wb,hb=min(r[2]-r[0] for r in LB),min(r[3]-r[1] for r in LB)
fila('Baño de cada local',f'{wb:.2f} × {hb:.2f} m','excusado 0.75 × 1.10 y lavabo 0.75 × 0.90 m, juntos','Tabla 22 (Título 7º)','—','',wb>=1.5 and hb>=1.1-1e-9)
fila('Vestíbulo de entrada a deptos',f'{VEST[2]-VEST[0]:.2f} × {VEST[3]-VEST[1]:.2f} m','1.20 m','169-I','1.20 m; acceso 1.30 m','812.6 y 812.4',VEST[3]-VEST[1]>=1.2-1e-9 and VEST[2]-VEST[0]>=1.3-1e-9)
aP=min(min(r[2]-r[0],r[3]-r[1]) for r in PLAT); fila('Galerías y puente PA, ancho',f'{aP:.2f} m','1.20 m','169-I','1.20 m','812.6',aP>=1.2-1e-9)
nh=round((ESC[3]-ESC[1])/.3); per=ENTREPISO/(nh+1)
fila('Escalera, ancho',f'{ESC[2]-ESC[0]:.2f} m','1.20 m','172-I','1.20 m','812.7.1',ESC[2]-ESC[0]>=1.2-1e-9)
fila('Escalera, huella','0.30 m','0.30 m','172-II-C','0.25 m','811 (fig.)',abs(nh*.3-(ESC[3]-ESC[1]))<1e-9)
fila('Escalera, peralte',f'{per:.3f} m','0.14 a 0.18 m','172-II-D','0.18 m máx.','811 (fig.)',.14<=per<=.18)
fila('Escalera, 2 peraltes + 1 huella',f'{2*per+.3:.2f} m','0.61 a 0.65 m','172-II-E','—','',.61<=2*per+.3<=.65+1e-9)
fila('Escalera, peraltes por tramo',f'{nh+1}','máx. 16','172-II-A','máx. 16','812.7.2',nh+1<=16)
alt=2*ENTREPISO+PRETIL; mp=max(2.5,alt/3)
for nm,r in (('Patio central, a la altura de los deptos',PATC),('Patio posterior',PATP)):
    s=sorted((r[2]-r[0],r[3]-r[1])); ok(not any(cruza(r,q) for q in PLAT+[ESC]),(nm,'invadido'))
    fila(nm,f'{s[0]:.2f} × {s[1]:.2f} m',f'{mp:.2f} m (mayor de 2.50 y altura/3 = {alt/3:.2f})','183-II','2.10 m y 4.41 m²','802.1',s[0]>=mp-1e-9)
# area libre = celdas sin techo en PA y sin construccion en PB (escalera y su vestibulo no cuentan)
LIB=sum(1 for j in range(FO*40) for i in range(AN*40) if str(GPA[j][i]).startswith('Vacío patio') and str(GPB[j][i]).startswith(('Maniobra','Cajón','Franja','#')))/1600
fila('Área libre (sin escalera, galerías ni juntas)',f'{LIB:.2f} m² = {LIB/4.8:.1f} %','96.00 m² = 20 %','155','—','',LIB>=96)
pt=[(v[5]-v[4],{a,b}) for v,a,b in CON if v[0]=='P']; g=lambda f:min(w for w,s in pt if f(s))
w=g(lambda s:'Circulación' in s); fila('Puerta de entrada de cada depto',f'{w:.2f} m','0.90 m','174','—','',w>=.9-1e-9)
w=g(lambda s:'Vestíbulo' in s); fila('Puerta de la calle lateral a la escalera',f'{w:.2f} m','0.90 m','174','—','',w>=.9-1e-9)
w=g(lambda s:any('Recámara' in q for q in s)); fila('Puerta de recámaras',f'{w:.2f} m','0.75 m','174','—','',w>=.75)
w=g(lambda s:any('Baño' in q for q in s)); fila('Puerta de baños',f'{w:.2f} m','0.60 m','174','—','',w>=.6-1e-9)
w=min(lado(n+' Paso') for n in DEP); fila('Paso interior de deptos',f'{w:.2f} m','0.90 m','169-I','—','',w>=.9-1e-9)
ALOC={}
for i in range(1,5):
    n=f'Local {i}'; ALOC[i]=area(n)+area(n+' Baño'); w=g(lambda s:s&CALLES and n in s); ld=min(min(r[2]-r[0],r[3]-r[1]) for r in rects(n))
    fila(f'{n}: puerta a la calle',f'{w:.2f} m','1.20 m','174-III','no aplica','',w>=1.2-1e-9)
    fila(f'{n}: parte más angosta',f'{ld:.2f} m','0.90 m','169-II.02','no aplica','',ld>=.9)
    fila(f'{n}: altura ({ALOC[i]:.2f} m² útiles)',f'{LIBRE:.2f} m','2.50 m (hasta 50 m²)','154-II.2','no aplica','',LIBRE>=2.5 and ALOC[i]<=50)
fila('Junta con vecinos (lado izquierdo y fondo)','0.05 m','sin cifra; Art. 352 remite a otra parte','352 y 278','0.05 m','801.8',True)
fila('Barda de colindancia','3.90 m','1.00 m','158','—','',True)
fila('Barandales','0.90 m','0.90 m','172-II-G','0.90 m','811.14',True)
# superficie construida de locales (con muros): franja 24.00-0.05 x 7.10 menos el bloque de cajones
CLOC=(24-.05)*Y_LOC-(BLQ[2]-BLQ[0])*(BLQ[3]-BLQ[1])
LOCALES={1:(.2,8.0),2:(8.15,15.95),3:(16.1,23.85)}
assert not FALLAS,('NO CUMPLE',FALLAS)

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
def vano(t,d,w0,w1,a,b,h,sw,lab,sill,alto):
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
COL={'Maniobra':'#ececec','Franja':'#e2e2e2','Vestíbulo':'#fff','Local':'#fdf0d5','Casa':'#eef4ea','Cajón':'#fff3d6','Junta':'#f6c9c9','Pozo':'#dcefdc','Descanso':'#fff','Escalera':'#fff','Pasillo':'#ececec','Patio':'#dcefdc','D':'#e9eff8','Circulación':'#ececec','Vacío':'#fafafa'}
def color(n):
    if 'Patio de servicio' in n: return COL['Patio']
    return next((c for k,c in COL.items() if n.startswith(k)),COL['D'] if n[0]=='D' else '#fff')
def m2(p,n): return sum((r[2]-r[0])*(r[3]-r[1]) for k,rs in p.esp if k==n for r in rs)

def lamina(p,tit,num,rot,extra_antes,extra,ch,tabla,notas,arch):
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="841mm" height="594mm" viewBox="0 0 841 594" {F}>','<rect width="841" height="594" fill="#fff"/>','<rect x="8" y="8" width="825" height="578" fill="none" stroke="#111" stroke-width=".6"/>']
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
    o+=cotas_h(ch['abajo'],Y(0)+14,0)+cotas_h([0,AN],Y(0)+23,0)
    o+=cotas_h(ch['arriba'],Y(20)-8,1)+cotas_h([0,AN],Y(20)-17,1)
    o+=cotas_v(ch['izq'],X(0)-12)+cotas_v(ch['izq2'],X(0)-24)+cotas_v([0,20],X(0)-34)+cotas_v(ch['der'],X(AN)+15)+cotas_v([0,20],X(AN)+27)
    o.append(T(X(AN)+38,Y(10),'C A L L E   L A T E R A L   (20.00 m)',4,w=700,rot=-90))
    o.append(T(X(12),Y(0)+31,'C A L L E   D E L   F R E N T E   (24.00 m)',4,w=700))
    # panel derecho
    y=66; px=650
    def H(s):
        nonlocal y; o.append(T(px,y,s,3.6,'start',700)); o.append(L(px,y+1.5,825,y+1.5,.25)); y+=7
    H('SUPERFICIES ÚTILES (m²)')
    for n,a in tabla: o.append(T(px,y,n,2.6,'start')); o.append(T(825,y,f'{a+1e-9:.2f}',2.6,'end')); y+=4.3
    y+=5; H('SIMBOLOGÍA')
    for s in ['P = puerta · V = ventana · Paso = vano sin puerta','Número junto al vano = ancho libre en m','Azul = cotas en m · Muros de 0.15 y 0.10 m','Cotas de cuartos: ancho × fondo, a paños interiores']: o.append(T(px,y,s,2.5,'start')); y+=4.2
    y+=5; H('NOTAS')
    for s in notas: o.append(T(px,y,s,2.5,'start')); y+=4.2
    # escala grafica
    sy=515
    for i in range(5): o.append(f'<rect x="{X(i)}" y="{sy}" width="20" height="2.5" fill="{"#111" if i%2==0 else "#fff"}" stroke="#111" stroke-width=".2"/>')
    for i in range(6): o.append(T(X(i),sy-1.5,str(i)+(' m' if i==5 else ''),2.5))
    o.append('<rect x="8" y="540" width="825" height="46" fill="none" stroke="#111" stroke-width=".5"/>')
    o+=[T(16,555,'4 LOCALES + 10 DEPARTAMENTOS + 10 CAJONES',7,'start',700),T(16,565,'Terreno en esquina 24.00 × 20.00 m (480 m²)',4.2,'start'),T(16,574,'Anteproyecto. No es plano estructural ni ejecutivo: requiere revisión de arquitecto o DRO local.',3,'start')]
    o+=[L(600,540,600,586,.3),T(610,555,tit,7,'start',700),T(610,565,'Escala 1:50 en hoja A1 · cotas en metros',3.4,'start'),T(610,574,f'Lámina {num} de 2 · Diciembre 2026',3.4,'start')]
    o.append('</svg>'); open(os.path.join(OUT,arch),'w',encoding='utf-8').write('\n'.join(o))

def esc_dib(txt):
    o=[B(ESC,'#fff','#111',.25)]; o+=[L(X(ESC[0]),Y(ESC[1]+.3*i),X(ESC[2]),Y(ESC[1]+.3*i),.15) for i in range(1,nh)]
    c=X(23.2); return o+[L(c,Y(18.5),c,Y(14.25),.25),f'<path d="M{c-1} {Y(14.25)-2.5}L{c} {Y(14.25)}L{c+1} {Y(14.25)-2.5}" fill="none" stroke="#111" stroke-width=".25"/>',T(c-1,Y(17.6),txt,2.1,w=700,rot=-90),T(c+3,Y(16.2),'16 peraltes de 0.175',2,w=700,rot=-90)]
def sumas():
    """Cadenas de cotas: cada una debe sumar exactamente 24.00 o 20.00 y caer en caras de muro o limites de espacio."""
    xs=lambda p,y:sorted({v for r in p.muros+[r for _,q in p.esp for r in q] if r[1]-1e-9<=y<=r[3]+1e-9 for v in (r[0],r[2])})
    ys=lambda p,x:sorted({v for r in p.muros+[r for _,q in p.esp for r in q] if r[0]-1e-9<=x<=r[2]+1e-9 for v in (r[1],r[3])})
    def lim(l): 
        l=[v for i,v in enumerate(l) if i==0 or v-l[i-1]>1e-6]; return l
    c=dict(pb_h=lim(xs(PB,1.0)),pb_arr=lim(xs(PB,16)),pa_h=lim(xs(PA,1.0)),pa_arr=lim(xs(PA,16)),pb_i=lim(ys(PB,1.0)),pb_d=lim(ys(PB,23.0)),pa_i=lim(ys(PA,4.0)),pa_d=lim(ys(PA,23.0)))
    for k,l in c.items():
        T_=AN if ('_h' in k or 'arr' in k) else FO
        assert l[0]==0 and l[-1]==T_ and abs(sum(round((b-a)*1000) for a,b in zip(l,l[1:]))-T_*1000)<1e-9,(k,l)
    return c
C=sumas()
def main():
    dt=lambda n:sum(m2(PA,f'{n} {k}') for k in ('Sala','Baño','Cocina','Recámara','Paso'))
    das='stroke-dasharray="1.6 1.1"'
    caj=[]
    for i,r in CAJ.items():
        caj.append(B((r[0]+.04,r[1]+.04,r[2]-.04,r[3]-.04),'none','#c77700',.5)); yy=r[3]-.25 if i<9 else r[1]+.25; caj.append(L(X(r[0]+.4),Y(yy),X(r[2]-.4),Y(yy),1.2,'#c77700'))
    proy=[B(r,'none','#777',.2,das) for r in [(.05,0,24,6.1),(.05,11,22.55,17.25)]+PLAT[:3]]
    flecha=[L(X(23.7),Y(10.7),X(21.6),Y(10.7),.5,'#8a3b12'),f'<path d="M{X(21.6)+3} {Y(10.7)-1.6}L{X(21.6)} {Y(10.7)}L{X(21.6)+3} {Y(10.7)+1.6}" fill="none" stroke="#8a3b12" stroke-width=".5"/>']
    rc=[((r[0]+r[2])/2,(r[1]+r[3])/2,[f'CAJÓN {i}',f'5.50 × {r[2]-r[0]:.2f}']+(['discapacidad'] if i==10 else [])) for i,r in CAJ.items()]
    TOTC=NDEP+math.ceil(CLOC/40)
    lamina(PB,'PLANTA BAJA','1',[(2.3,3.3,['LOCAL 1','frente 7.80','fondo 6.80']),(13.7,3.3,['LOCAL 2','frente 7.80','fondo 6.80']),(20.6,2.0,['LOCAL 3','frente 7.75 + 3.45 lateral']),(21.6,5.2,['LOCAL 4','frente lateral 3.20','fondo 5.85']),
      (6.3,.95,['Aparador L1','3.325 × 1.30']),(9.8,.95,['Aparador L2','3.325 × 1.30']),(11,10.9,['CIRCULACIÓN Y MANIOBRA','7.20 libre · 159-VI']),(20.0,10.0,['ENTRADA Y SALIDA','DE AUTOS']),(23.2,19.0,['Vestíbulo','1.30 × 1.20'])]+rc,
      caj,esc_dib('SUBE')+proy+flecha+[T(X(11),Y(8.4),'proyección del puente y galerías PA (línea punteada); entre ellas, patio a cielo abierto',2.2,c='#555')]
      +[T(X(a),Y(0)+7.5,s,2.5,w=700,c='#8a3b12') for a,s in ((3.8,'Local 1'),(12.35,'Local 2'),(19.7,'Local 3'))]+[T(X(24)+7,Y(a),s,2.5,w=700,rot=-90,c='#8a3b12') for a,s in ((4.65,'Local 4'),(10.7,'Entrada autos 7.20'),(19.0,'Entrada deptos'))],
      dict(abajo=C['pb_h'],arriba=C['pb_arr'],izq=C['pb_i'],izq2=[0,7.1,14.3,20],der=C['pb_d']),
      [(f'Local {i} con baño',ALOC[i]) for i in ALOC]+[('Cajones 1 a 9 (14.85 cada uno)',sum(m2(PB,f'Cajón {i}') for i in range(1,10))),('Cajón 10 (discapacidad)',m2(PB,'Cajón 10')),('Circulación de autos',m2(PB,'Maniobra')),('Escalera y vestíbulo',m2(PB,'Escalera')+m2(PB,'Vestíbulo')),('Área libre reglamentaria (mín. 96.00)',LIB)],
      ['Frente de 24.00 m: solo locales. Ningún acceso','ni escalera lo ocupa.','10 deptos, 10 cajones independientes.','Escalera y autos entran por la calle lateral.','Juntas de 0.05 m con los vecinos.','Piso a piso 2.80; altura libre 2.65.','Área libre: pavimento permeable (Art. 155).','Faltan cajones de los locales y el ochavo de','la esquina: ver REPORTE.md.'],'planta-baja.svg')
    vac=[]
    for a,b,c,d in (PATC,PATP,VEST): vac+=[L(X(a),Y(b),X(c),Y(d),.12,'#bbb'),L(X(c),Y(b),X(a),Y(d),.12,'#bbb')]
    bar=[L(X(a),Y(b),X(c),Y(d),.5,'#666') for a,b,c,d in RAIL]
    rd=[]
    for n in DEP:
        for k in ('Sala','Recámara','Cocina','Baño'):
            r=rects(f'{n} {k}')[0]; cx,cy=(r[0]+r[2])/2,(r[1]+r[3])/2
            fr=int(n[1:])<=5
            if k=='Sala': cy=r[1]+.55 if fr else r[3]-.4
            if k=='Recámara': cy+=(-.1 if fr else .1); cx+=0
            if k=='Baño': cy+=(-.25 if fr else .3)
            if k=='Cocina': cy+=(-.25 if fr else .25)
            t=f'{r[2]-r[0]:.2f} × {r[3]-r[1]:.2f}'; rd.append((cx,cy,[f'DEPTO {n[1:]} · Sala' if k=='Sala' else k,t]))
    lamina(PA,'PLANTA ALTA','2',rd+[(11,6.75,['Galería de los deptos 1 a 5 · 1.20 ancho']),(11,10.4,['Galería de los deptos 6 a 10 · 1.20 ancho']),(11,8.6,['VACÍO · PATIO CENTRAL','22.35 × 2.50 a cielo abierto']),(11,18.6,['VACÍO · PATIO POSTERIOR','22.20 × 2.55 a cielo abierto']),(23.2,8.6,['Puente','1.30']),(23.2,12.6,['Llegada','1.30']),(23.2,19.2,['Vacío'])],
      vac,esc_dib('LLEGA')+bar,
      dict(abajo=C['pa_h'],arriba=C['pa_arr'],izq=C['pa_i'],izq2=[0,6.1,7.3,9.8,11,17.25,20],der=C['pa_d']),
      [(f'Depto {n[1:]}',dt(n)) for n in DEP]+[('Galerías, puente y llegada',m2(PA,'Circulación')),('Escalera',m2(PA,'Escalera'))],
      ['Galerías, puente y escalera sin techo.','Barandal de 0.90 (línea gris gruesa).','Colindancias: barda de 1.10 sobre este piso.','Ventana en sala, cocina, recámara y baño de','los 10 deptos; baños con vidrio esmerilado.','Deptos 6 a 10 vuelan sobre cajones y','maniobra: requieren columnas y trabes.'],'planta-alta.svg')
    # vanos que dan al exterior, para las guias: dir, cara, signo, a, b, z0, z1, tipo
    ext=[]
    for con,z in ((CPB,0),(CPA,ENTREPISO)):
        for v,a,b in con:
            if v[0]=='O': continue
            for nm,car,sg in ((a,v[2],-1),(b,v[3],1)):
                if nm.startswith(('Calle','Maniobra','Circulación','Vacío')): ext.append([v[1],car,sg,v[4],v[5],R3(z+v[9]),R3(z+v[9]+v[10]),'V' if v[0]=='V' or (z==0 and v[5]-v[4]>=1.2-1e-9) else 'P'])
    json.dump(dict(ext=ext,plat=PLAT,esc=ESC,vest=VEST,cajones=list(CAJ.values()),blq=BLQ,cols=COLS,rail=RAIL,patc=PATC,patp=PATP,y_loc=Y_LOC,y_caj=Y_CAJ,entrepiso=ENTREPISO,losa=LOSA,pretil=PRETIL,barda_pa=BARDA_PA),open(os.path.join(OUT,'geometria.json'),'w'))
    t=['| Espacio | Área m² | Mín. Cuauhtémoc | Mín. CEV | Lado menor m | Mín. ambos | Ventana m² | Mín. 10 % Art. 180 | Mín. CEV 806 | ¿Cumple? |','|---|---|---|---|---|---|---|---|---|---|']
    for n,A,Ld,V,ma,ml,ca,cl,pc in CUARTOS:
        t.append(f'| {n.replace("D","Depto ",1)} | {A:.2f} | {f"{ma:.2f}" if ma else "sin cifra"} | {ca:.2f} | {Ld:.2f} | {f"{ml:.2f}" if ml else f"{cl:.2f} (CEV)"} | {V:.2f} | {A*.1:.2f} | {A*pc if pc else .16:.2f} | Sí |')
    t+=['','| Elemento | Medida del plano | Mín. Cuauhtémoc | Artículo | CEV 2017 | Sección | ¿Cumple? |','|---|---|---|---|---|---|---|']
    t+=[f'| {a} | {b} | {c} | {d} | {e} | {f or "—"} | Sí |' for a,b,c,d,e,f in FILAS]
    open(os.path.join(OUT,'tabla-cumplimiento.md'),'w',encoding='utf-8').write('\n'.join(t)+'\n')
    print(f'OK: 24.00 x 20.00 exactos en 2 plantas; {NDEP} deptos <= {len(CAJ)} cajones; {len(CUARTOS)} cuartos y {len(FILAS)} elementos sobre su minimo; area libre {LIB:.2f} m2; locales construidos {CLOC:.2f} m2 -> {math.ceil(CLOC/40)} cajones; '+' '.join(f'L{i}={a:.2f}' for i,a in ALOC.items())+' '+' '.join(f'{n}={dt(n):.2f}' for n in DEP))
main()
