#!/usr/bin/env python3
"""Orden 2 - terreno 8.00 x 20.00. Genera plantas SVG 1:50 (A2), geometria.json y tabla de cumplimiento.
Metros. x=0..8 (izq. a der. visto desde la calle), y=0..20 (calle a fondo). Si falla una verificacion, no escribe nada."""
import os,json
from collections import deque
OUT=os.path.dirname(os.path.abspath(__file__))
K=20; X0=105; Y0=52; AN=8; FO=20
X=lambda x:X0+K*x
Y=lambda y:Y0+K*(FO-y)
mir=lambda r:(AN-r[2],r[1],AN-r[0],r[3])
ENTREPISO=2.80; LOSA=.15; LIBRE=round(ENTREPISO-LOSA,2); PRETIL=.90

class Planta:
    def __init__(s): s.muros=[]; s.esp=[]; s.van=[]; s.mob=[]
    def m(s,*r): s.muros.append(r)
    def e(s,n,*rs): s.esp.append((n,rs))
    # vano: P puerta, V ventana, O paso; dir h/v; w0,w1 caras del muro; a,b extremos; sill/alto para fachadas
    def v(s,t,d,w0,w1,a,b,h='a',sw=1,lab=1,sill=0,alto=2.10): s.van.append((t,d,w0,w1,a,b,h,sw,lab,sill,alto))

def depto(p,izq,n):
    """Depto trasero izquierdo; el derecho es su espejo exacto."""
    f=(lambda *r:r) if izq else (lambda *r:mir(r))
    for r in [(.05,10.4,.2,19.95),(0.05,10.4,4.075,10.55),(3.925,10.4,4.075,13.4),(2.8,13.25,4.075,13.4),(2.8,13.25,2.95,17.1),
              (2.8,16.95,4.075,17.1),(3.925,16.95,4.075,19.95),(.05,19.8,4.075,19.95),(.2,15.15,2.8,15.25),(.2,17,2.8,17.1),(1.1,15.15,1.2,17.1)]: p.m(*f(*r))
    p.e(f'{n} Sala',f(.2,10.55,3.925,13.25)); p.e(f'{n} Cocina',f(.2,13.25,2.8,15.15))
    p.e(f'{n} Baño',f(1.2,15.25,2.8,17)); p.e(f'{n} Paso',f(.2,15.25,1.1,17)); p.e(f'{n} Recámara',f(.2,17.1,3.925,19.8))
    def h(t,w0,w1,a,b,hg='a',sw=1,lab=1,**k):
        if not izq: a,b=AN-b,AN-a; hg='b' if hg=='a' else 'a'
        p.v(t,'h',w0,w1,a,b,hg,sw,lab,**k)
    def v(t,w0,w1,a,b,hg='a',sw=1,lab=1,**k):
        if not izq: w0,w1=AN-w1,AN-w0; sw=-sw; lab=-lab
        p.v(t,'v',w0,w1,a,b,hg,sw,lab,**k)
    h('P',10.4,10.55,2.95,3.85,'b',1,-1); h('V',10.4,10.55,.5,2.3,lab=1,sill=.9,alto=1.2)
    h('O',15.15,15.25,.2,1.1,lab=-1)
    v('V',2.8,2.95,13.6,14.6,lab=-1,sill=1.1,alto=1.0); v('V',2.8,2.95,15.9,16.5,lab=-1,sill=1.5,alto=.6)
    v('P',1.1,1.2,16.2,16.9,'b',1,-1); h('P',17,17.1,.25,1.05,'a',1,-1)
    h('V',16.95,17.1,2.975,3.875,lab=1,sill=.45,alto=1.75)
    M=lambda k,*r:p.mob.append((k,f(*r)))
    M('r',2.2,13.25,2.8,15.15); M('r',2.27,13.4,2.72,14.0); M('q',2.25,14.1,2.75,14.6); M('r',1.45,14.45,2.15,15.15)
    M('r',1.2,15.25,2.0,16.05); M('w',2.25,15.27,2.65,15.92); M('r',2.2,16.4,2.8,16.95)
    M('r',.2,18.0,2.1,19.4); M('r',.25,18.1,.65,19.3); M('r',2.575,19.2,3.925,19.8)
    M('r',.25,10.9,1.05,12.7); M('r',1.5,11.4,2.2,12.2)
# espacio minimo por mueble (frente x fondo): Cuauhtemoc, Tabla 22 -> comprobado dentro del bano y sin traslape
MUEB_T={'Regadera':(1.2,15.25,2.0,16.05),'Excusado':(2.1,15.25,2.8,16.3),'Lavabo':(2.1,16.3,2.8,17.0)}
MUEB_F={'Regadera':(.2,4.0,1.0,4.8),'Excusado':(1.05,3.75,1.75,4.8),'Lavabo':(.2,3.1,.9,3.8)}
MUEB_L={'Excusado':(4.35,3.7,5.1,4.8),'Lavabo':(5.25,3.9,6.0,4.8)}

ESC1=(1.4,5.5,2.9,6.7); ESC2=(1.4,6.7,4.1,7.9); DESC=(.2,5.5,1.4,7.9)       # tramos y descanso
PLAT=[(4.1,4.95,5.3,10.4),(2.9,9.2,4.1,10.4)]                                 # puente y galeria PA
JUNTA=[(0,0,.05,20),(7.95,0,8,20),(.05,19.95,7.95,20)]
POZO=(2.95,13.4,5.05,16.95)

PB=Planta(); p=PB; depto(p,1,'D1'); depto(p,0,'D2')
for r in [(.05,0,.2,10.4),(7.8,0,7.95,10.4),(4.2,0,4.35,4.95),(6,0,6.15,4.95),(4.2,0,7.95,.15),(4.2,4.8,7.95,4.95),(4.2,3.55,7.95,3.7)]: p.m(*r)
p.e('Cajón de estacionamiento',(.2,0,2.9,5.5)); p.e('Pasillo',(2.9,0,4.2,4.95))
p.e('Local 1',(4.35,.15,6,3.55)); p.e('Local 2',(6.15,.15,7.8,3.55))
p.e('Local 1 Baño',(4.35,3.7,6,4.8)); p.e('Local 2 Baño',(6.15,3.7,7.8,4.8))
p.e('Patio central',(2.9,4.95,7.8,10.4),(.2,5.5,2.9,10.4)); p.e('Pozo de luz',POZO); p.e('Junta',*JUNTA)
for d in (0,1.8):
    p.v('P','h',0,.15,4.4+d,5.6+d,'a',1,-1,alto=2.2); p.v('V','h',0,.15,5.65+d,5.95+d,lab=1,sill=0,alto=2.2)
    p.v('P','h',3.55,3.7,5.25+d,5.95+d,'b',-1,1); p.v('V','h',4.8,4.95,4.9+d,5.5+d,lab=1,sill=1.6,alto=.6)
    p.mob+=[('w',(4.5+d,3.98,4.9+d,4.63)),('r',(5.35+d,4.25,5.9+d,4.8))]

PA=Planta(); p=PA; depto(p,1,'D3'); depto(p,0,'D4')
for r in [(.05,0,7.95,.15),(.05,4.8,7.95,4.95),(.05,0,.2,4.95),(7.8,0,7.95,4.95),(3.15,0,3.3,3.1),(4.9,0,5.05,3.1),(.05,2.95,5.05,3.1),(1.85,3.1,1.95,4.8)]: p.m(*r)
p.e('D5 Recámara',(.2,.15,3.15,2.95)); p.e('D5 Cocina',(3.3,.15,4.9,2.95)); p.e('D5 Baño',(.2,3.1,1.85,4.8))
p.e('D5 Paso',(1.95,3.1,5.05,4.8)); p.e('D5 Sala',(5.05,.15,7.8,4.8))
p.v('V','h',0,.15,.9,2.7,lab=-1,sill=.9,alto=1.2); p.v('V','h',0,.15,3.6,4.6,lab=-1,sill=1.1,alto=1.0); p.v('V','h',0,.15,5.5,7.3,lab=-1,sill=.9,alto=1.2)
p.v('P','h',2.95,3.1,2.05,2.85,'b',-1,1); p.v('O','h',2.95,3.1,3.65,4.55,lab=1)
p.v('P','v',1.85,1.95,3.125,3.725,'a',-1,1); p.v('P','h',4.8,4.95,4.2,5.1,'a',-1,1); p.v('V','h',4.8,4.95,.5,1.1,lab=-1,sill=1.5,alto=.6)
p.e('Descanso de escalera',DESC); p.e('Escalera',ESC1,ESC2); p.e('Circulación',*PLAT); p.e('Vacío pozo',POZO)
p.e('Vacío patio',(.05,4.95,.2,10.4),(.2,4.95,2.9,5.5),(2.9,4.95,4.1,6.7),(.2,7.9,2.9,10.4),(2.9,7.9,4.1,9.2),(5.3,4.95,7.95,10.4)); p.e('Junta',*JUNTA)
R=lambda k,*r:p.mob.append((k,r))
R('r',.95,.75,2.95,2.05); R('r',2.5,.85,2.9,1.95); R('r',.2,1.6,.8,2.95)
R('r',3.3,.15,4.9,.75); R('q',3.35,.2,3.85,.7); R('r',3.95,.22,4.75,.68); R('r',3.3,.85,4.0,1.55)
R('r',.2,4.0,1.0,4.8); R('w',1.2,4.13,1.6,4.78); R('r',.2,3.15,.75,3.75)
R('r',6.95,1.0,7.75,2.8); R('r',6.0,1.5,6.7,2.3); R('r',5.6,3.5,6.9,4.3)

# ---------- verificacion geometrica ----------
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
                x,y=(s,w) if d=='h' else (w,s); q.append('Calle' if y<0 else g[int(y*G)][int(x*G)])
            assert '#' not in q and 'Junta' not in q,(nom,'vano tapado',t,x,y,q)
        con.append((v,*q))
    return con
CON=verificar(PB,'PB')+verificar(PA,'PA')
def accesos():
    ady={}
    def u(a,b): ady.setdefault(a,set()).add(b); ady.setdefault(b,set()).add(a)
    for v,a,b in CON:
        if v[0]!='V': u(a,b)
    u('Calle','Pasillo'); u('Calle','Cajón de estacionamiento'); u('Pasillo','Patio central'); u('Patio central','Escalera'); u('Escalera','Descanso de escalera'); u('Escalera','Circulación')
    for n in ('D1','D2','D3','D4'): u(n+' Sala',n+' Cocina')   # planta abierta entre sala y cocina
    u('D5 Paso','D5 Sala')
    com={'Calle','Pasillo','Patio central','Escalera','Descanso de escalera','Circulación'}
    todos=[n for p in (PB,PA) for n,_ in p.esp if not n.startswith(('Vacío','Junta','Pozo'))]
    uni=lambda n:' '.join(n.split()[:2]) if n.startswith('Local') else n.split()[0]
    for n in todos:
        ok=com if n in com else com|{m for m in todos if uni(m)==uni(n)}
        vis={'Calle'}; q=deque(vis)
        while q:
            for w in ady.get(q.popleft(),()):
                if w in ok and w not in vis: vis.add(w); q.append(w)
        assert n in vis,('sin acceso independiente',n)
    exterior=('Calle','Patio central','Pozo','Vacío','Escalera','Descanso','Circulación')
    for n in todos:
        if n[0]=='D' and n[1].isdigit() and 'Paso' not in n:
            assert any(v[0]=='V' and n in (a,b) and (a if b==n else b).startswith(exterior) for v,a,b in CON),('sin ventana al exterior',n)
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
for n,_ in PB.esp+PA.esp:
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
for nm,room,M in (('Baño deptos 1 a 4','D1 Baño',MUEB_T),('Baño depto 5','D5 Baño',MUEB_F),('Baño de cada local','Local 1 Baño',MUEB_L)):
    q=list(M.values()); ok(all(dentro(r,rects(room)[0]) for r in q) and not any(cruza(a,b) for i,a in enumerate(q) for b in q[i+1:]),(nm,'muebles'))
    pub='local' in nm
    for mu,r in M.items():
        s=sorted((r[2]-r[0],r[3]-r[1])); m=sorted({'Excusado':(.75,1.10),'Lavabo':(.75,.90)}[mu] if pub else {'Excusado':(.70,1.05),'Lavabo':(.70,.70),'Regadera':(.70,.70)}[mu])
        fila(f'{nm}: {mu.lower()}',f'{s[0]:.2f} × {s[1]:.2f} m',f'{m[0]:.2f} × {m[1]:.2f} m','Tabla 22 (Título 7º)','Regadera 0.80 × 0.80 m' if mu=='Regadera' else '—','814.3' if mu=='Regadera' else '',s[0]>=m[0]-1e-9 and s[1]>=m[1]-1e-9)
cj=rects('Cajón de estacionamiento')[0]
fila('Cajón (1), en batería',f'{cj[3]-cj[1]:.2f} × {cj[2]-cj[0]:.2f} m','5.50 × 2.70 m','159-V','5.40 × 2.40 m (grande)','Tabla 703.2',cj[3]-cj[1]>=5.5-1e-9 and cj[2]-cj[0]>=2.7-1e-9)
fila('Pasillo a los deptos, ancho',f'{lado("Pasillo"):.2f} m','1.20 m','169-I','1.20 m; acceso 1.30 m','812.6 y 812.4',esp_min(lado('Pasillo'),1.2,1.3))
fila('Pasillo, altura bajo losa',f'{LIBRE:.2f} m','2.30 m','169-I','2.50 m','812.6',LIBRE>=2.5)
fila('Puente y galería PA, ancho',f'{min(min(r[2]-r[0],r[3]-r[1]) for r in PLAT):.2f} m','1.20 m','169-I','1.20 m','812.6',min(min(r[2]-r[0],r[3]-r[1]) for r in PLAT)>=1.2-1e-9)
paso_l=ESC2[1]-4.95; paso_x=5.3-4.1
fila('Paso en patio entre locales y escalera',f'{paso_l:.2f} m','1.20 m','169-I','1.20 m','812.6',paso_l>=1.2)
n1,n2=round((ESC1[2]-ESC1[0])/.3),round((ESC2[2]-ESC2[0])/.3); per=ENTREPISO/(n1+1+n2+1)
fila('Escalera común, ancho',f'{ESC1[3]-ESC1[1]:.2f} m','1.20 m','172-I','1.20 m','812.7.1',ESC1[3]-ESC1[1]>=1.2-1e-9 and ESC2[3]-ESC2[1]>=1.2-1e-9)
fila('Escalera, huella','0.30 m','0.30 m','172-II-C','0.25 m','811 (fig.)',abs(n1*.3-(ESC1[2]-ESC1[0]))<1e-9 and abs(n2*.3-(ESC2[2]-ESC2[0]))<1e-9)
fila('Escalera, peralte',f'{per:.3f} m','0.14 a 0.18 m','172-II-D','0.18 m máx.','811 (fig.)',.14<=per<=.18)
fila('Escalera, 2 peraltes + 1 huella',f'{2*per+.3:.2f} m','0.61 a 0.65 m','172-II-E','—','',.61<=2*per+.3<=.65+1e-9)
fila('Escalera, peraltes por tramo',f'{n1+1} y {n2+1}','máx. 16','172-II-A','máx. 16','812.7.2',max(n1,n2)+1<=16)
fila('Descanso de escalera',f'{DESC[2]-DESC[0]:.2f} × {DESC[3]-DESC[1]:.2f} m','1.20 m','172-II-B','radio 1.20 m','812.7.2.2',DESC[2]-DESC[0]>=1.2-1e-9)
altura=2*ENTREPISO+PRETIL; mp=max(2.5,altura/3)
estorbos=[ESC1,ESC2,DESC]+PLAT
for nm,r in (('Patio frente a deptos izq. (tramo libre)',(.2,7.9,2.9,10.4)),('Patio frente a deptos der. (tramo libre)',(5.3,4.95,7.8,10.4))):
    ok(not any(cruza(r,q) for q in estorbos) and any(dentro(r,q) for q in [(.2,5.5,7.8,10.4),(2.9,4.95,7.8,10.4)]),(nm,'libre')); s=sorted((r[2]-r[0],r[3]-r[1]))
    fila(nm,f'{s[0]:.2f} × {s[1]:.2f} m',f'{mp:.2f} m (mayor de 2.50 y altura/3 = {altura/3:.2f})','183-II','2.10 m y 4.41 m²','802.1',s[0]>=mp-1e-9)
s=sorted((POZO[2]-POZO[0],POZO[3]-POZO[1]))
fila('Pozo de luz central',f'{s[0]:.2f} × {s[1]:.2f} m = {s[0]*s[1]:.2f} m²','2.00 × 3.00 m (tolerancia de 1/5 sobre 2.50)','183-III-A','2.10 m y 4.41 m²','802.1',s[0]>=2.1-1e-9 and s[1]>=3 and s[0]*s[1]>=4.41)
pat=area('Patio central')+(2.9-.2)*(5.5-4.95)
esc=sum((r[2]-r[0])*(r[3]-r[1]) for r in (ESC1,ESC2,DESC)); pla=sum((r[2]-r[0])*(r[3]-r[1]) for r in PLAT)
LIB=pat-esc-pla+area('Pozo de luz')
fila('Área libre (sin contar escalera, puente ni juntas)',f'{LIB:.2f} m² = {LIB/1.6:.1f} %','32.00 m² = 20 %','155','—','',LIB>=32)
pt={}
for v,a,b in CON:
    if v[0]=='P': pt.setdefault((a,b),v[5]-v[4])
g=lambda f:min(w for (a,b),w in pt.items() if f(a,b))
fila('Puerta de entrada de cada depto',f'{g(lambda a,b:any(s in("Patio central","Circulación") for s in(a,b)) and not any("Local" in s for s in (a,b))):.2f} m','0.90 m','174','—','',g(lambda a,b:any(s in("Patio central","Circulación") for s in(a,b)))>=.9-1e-9)
fila('Puerta de recámaras',f'{g(lambda a,b:any("Recámara" in s for s in(a,b))):.2f} m','0.75 m','174','—','',g(lambda a,b:any("Recámara" in s for s in(a,b)))>=.75)
fila('Puerta de baños',f'{g(lambda a,b:any("Baño" in s for s in(a,b))):.2f} m','0.60 m','174','—','',g(lambda a,b:any("Baño" in s for s in(a,b)))>=.6-1e-9)
fila('Paso interior de deptos',f'{lado("D1 Paso"):.2f} m','0.90 m','169-I','—','',lado('D1 Paso')>=.9-1e-9)
for i in (1,2):
    n=f'Local {i}'; w=g(lambda a,b:'Calle' in(a,b) and n in(a,b))
    fila(f'{n}: puerta a la calle',f'{w:.2f} m','1.20 m','174-III','no aplica','',w>=1.2-1e-9)
    fila(f'{n}: ancho de circulación',f'{lado(n):.2f} m (local completo)','0.90 m','169-II.02','no aplica','',lado(n)>=.9)
    fila(f'{n}: altura',f'{LIBRE:.2f} m','2.50 m (hasta 50 m²)','154-II.2','no aplica','',LIBRE>=2.5)
fila('Junta con vecinos (2 lados y fondo)','0.05 m','sin cifra; Art. 352 remite a otra parte','352 y 278','0.05 m','801.8',True)
fila('Barda de patio','2.40 m','1.00 m','158','—','',True)
fila('Barandales','0.90 m','0.90 m','172-II-G','0.90 m','811.14',True)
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
COL={'Local':'#fdf0d5','Casa':'#eef4ea','Cajón':'#fff3d6','Junta':'#f6c9c9','Pozo':'#dcefdc','Descanso':'#fff','Escalera':'#fff','Pasillo':'#ececec','Patio':'#dcefdc','D':'#e9eff8','Circulación':'#ececec','Vacío':'#fafafa'}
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
    o+=cotas_h(ch['abajo'],Y(0)+14,0)+cotas_h([0,AN],Y(0)+23,0)
    o+=cotas_h(ch['arriba'],Y(20)-8,1)+cotas_h([0,AN],Y(20)-17,1)
    o+=cotas_v(ch['izq'],X(0)-12)+cotas_v(ch['izq2'],X(0)-24)+cotas_v([0,20],X(0)-34)+cotas_v(ch['der'],X(AN)+13)
    o.append(T(X(4),Y(0)+31,'C A L L E   (frente 8.00 m)',4,w=700))
    # panel derecho
    y=52; px=312
    def H(s):
        nonlocal y; o.append(T(px,y,s,3.6,'start',700)); o.append(L(px,y+1.5,408,y+1.5,.25)); y+=7
    H('SUPERFICIES ÚTILES (m²)')
    for n,a in tabla: o.append(T(px,y,n,2.6,'start')); o.append(T(408,y,f'{a+1e-9:.2f}',2.6,'end')); y+=4.3
    y+=5; H('SIMBOLOGÍA')
    for s in ['P = puerta · V = ventana · Paso = vano sin puerta','Número junto al vano = ancho libre en m','Azul = cotas en m · Muros de 0.15 y 0.10 m','Cotas de cuartos: ancho × fondo, a paños interiores']: o.append(T(px,y,s,2.5,'start')); y+=4.2
    y+=5; H('NOTAS')
    for s in notas: o.append(T(px,y,s,2.5,'start')); y+=4.2
    # escala grafica
    sy=522
    for i in range(5): o.append(f'<rect x="{X(i)}" y="{sy}" width="20" height="2.5" fill="{"#111" if i%2==0 else "#fff"}" stroke="#111" stroke-width=".2"/>')
    for i in range(6): o.append(T(X(i),sy-1.5,str(i)+(' m' if i==5 else ''),2.5))
    o.append('<rect x="8" y="540" width="404" height="46" fill="none" stroke="#111" stroke-width=".5"/>')
    o+=[T(16,555,'2 LOCALES + 5 DEPARTAMENTOS',7,'start',700),T(16,565,'Terreno 8.00 × 20.00 m (160 m²)',4.2,'start'),T(16,574,'Anteproyecto. No es plano estructural ni ejecutivo: requiere revisión de arquitecto o DRO local.',3,'start')]
    o+=[L(285,540,285,586,.3),T(292,555,tit,7,'start',700),T(292,565,'Escala 1:50 en hoja A2 · cotas en metros',3.4,'start'),T(292,574,f'Lámina {num} de 2 · Diciembre 2026',3.4,'start')]
    o.append('</svg>'); open(os.path.join(OUT,arch),'w',encoding='utf-8').write('\n'.join(o))

def esc_dib(txt):
    o=[]
    for r in (ESC1,ESC2,DESC): o.append(B(r,'#fff','#111',.25))
    for r in (ESC1,ESC2):
        n=round((r[2]-r[0])/.3); o+=[L(X(r[0]+.3*i),Y(r[1]),X(r[0]+.3*i),Y(r[3]),.15) for i in range(1,n)]
    a,b,c=Y(6.1),Y(7.3),X(.8)
    o+=[L(X(2.75),a,c,a,.25),L(c,a,c,b,.25),L(c,b,X(3.95),b,.25),f'<path d="M{X(3.95)-2.5} {b-1}L{X(3.95)} {b}L{X(3.95)-2.5} {b+1}" fill="none" stroke="#111" stroke-width=".25"/>']
    return o+[T(X(2.15),a-1,txt,2.1,w=700),T(X(2.75),b-1,'16 peraltes de 0.175',2,w=700)]
def rot_dep(n,m):
    f=(lambda x:x) if m else (lambda x:AN-x)
    return [(f(2.75),12.75,[f'DEPTO {n} · Sala','3.725 × 2.70']),(f(1.15),14.15,['Cocina','2.60 × 1.90']),(f(1.62),16.1,['Baño','1.60 × 1.75']),(f(2.95),18.7,['Recámara','3.725 × 2.70'])]
def main():
    dt=lambda p,n:sum(m2(p,f'{n} {k}') for k in ('Sala','Baño','Cocina','Recámara','Paso'))
    dep=[0,.05,.2,2.8,2.95,5.05,5.2,7.8,7.95,8]
    izq=[0,5.5,7.9,10.4,10.55,13.25,15.15,15.25,17,17.1,19.8,19.95,20]; zon=[0,4.95,10.4,20]
    das='stroke-dasharray="1.6 1.1"'
    cu=rects('Cajón de estacionamiento')[0]
    caj=[B((cu[0]+.05,cu[1]+.03,cu[2]-.05,cu[3]-.05),'none','#c77700',.6),L(X(.5),Y(5.3),X(2.6),Y(5.3),1.2,'#c77700')]
    proy=[B((.05,0,7.95,4.95),'none','#777',.2,das)]+[B(r,'none','#777',.2,das) for r in PLAT]
    jun='Juntas de 0.05 con vecinos'
    lamina(PB,'PLANTA BAJA','1',[(1.55,2.9,['ESTACIONAMIENTO','1 cajón 5.50 × 2.70']),(3.55,2.6,['PASILLO','1.30 libre']),
      (5.18,2.4,['LOCAL 1','1.65 × 3.40']),(6.98,2.4,['LOCAL 2','1.65 × 3.40']),(6.45,8.3,['PATIO CENTRAL','7.60 × 5.45','a cielo abierto']),(1.55,9.2,['Patio libre','2.70 × 2.50']),
      (4,15.2,['POZO DE LUZ','2.10 × 3.55'])]+rot_dep(1,1)+rot_dep(2,0),
      caj,esc_dib('SUBE')+proy+[T(X(4.7),Y(8.6),'proyección de puente PA',1.9,rot=-90,c='#555')]+[T(X(a),Y(0)+7,s,2.5,w=700,c='#8a3b12') for a,s in ((1.55,'Entrada auto'),(3.55,'Entrada deptos'),(5.0,'Local 1'),(6.8,'Local 2'))],
      dict(abajo=[0,.05,.2,2.9,4.2,4.35,6,6.15,7.8,7.95,8],arriba=dep,izq=izq,izq2=zon,der=[0,.15,3.55,3.7,4.8,4.95,10.4,10.55,13.25,13.4,16.95,17.1,19.8,19.95,20]),
      [('Local 1 + baño',m2(PB,'Local 1')+m2(PB,'Local 1 Baño')),('Local 2 + baño',m2(PB,'Local 2')+m2(PB,'Local 2 Baño')),('Depto 1',dt(PB,'D1')),('Depto 2',dt(PB,'D2')),('Cajón de estacionamiento',m2(PB,'Cajón de estacionamiento')),('Pasillo',m2(PB,'Pasillo')),('Patio central',m2(PB,'Patio central')),('Pozo de luz',m2(PB,'Pozo de luz')),('Área libre reglamentaria (mín. 32.00)',LIB)],
      ['Deptos 1 y 2 son espejo exacto.',jun+'.','Piso a piso 2.80; altura libre 2.65.','El depto 5 cubre el frente hasta 4.95 m','(línea punteada).','Local: puerta de 1.20 a la calle y baño.','Faltan cajones: ver REPORTE.md.'],'planta-baja.svg')
    vac=[]
    for a,b,c,d in [(.05,7.9,2.9,10.4),(5.3,4.95,7.95,10.4),POZO]: vac+=[L(X(a),Y(b),X(c),Y(d),.12,'#bbb'),L(X(c),Y(b),X(a),Y(d),.12,'#bbb')]
    bar=[L(X(a),Y(b),X(c),Y(d),.5,'#666') for a,b,c,d in [(4.1,4.95,4.1,6.7),(4.1,7.9,4.1,9.2),(2.9,9.2,4.1,9.2),(2.9,9.2,2.9,10.4),(5.3,4.95,5.3,10.4),(1.4,7.9,4.1,7.9),(1.4,6.7,4.1,6.7)]]
    lamina(PA,'PLANTA ALTA','2',[(1.75,.55,['Recámara','2.95 × 2.80']),(4.35,1.9,['Cocina','1.60 × 2.80']),(6.0,3.0,['DEPTO 5 · Sala','2.75 × 4.65']),(1.35,3.95,['Baño','1.65 × 1.70']),(3.3,4.15,['Paso','3.10 × 1.70']),
      (4.7,8.6,['Puente','1.20 ancho']),(3.6,9.75,['Galería','1.20 ancho']),(1.5,9.2,['VACÍO','patio']),(6.6,7.8,['VACÍO','patio']),(4,15.2,['VACÍO','pozo de luz'])]+rot_dep(3,1)+rot_dep(4,0),
      vac,esc_dib('LLEGA')+bar,
      dict(abajo=[0,.05,.2,3.15,3.3,4.9,5.05,7.8,7.95,8],arriba=dep,izq=[0,.15,2.95,3.1,4.8,4.95,5.5,7.9,10.4,10.55,13.25,15.15,15.25,17,17.1,19.8,19.95,20],izq2=zon,der=[0,.15,4.8,4.95,9.2,10.4,10.55,13.25,13.4,16.95,17.1,19.8,19.95,20]),
      [('Depto 3',dt(PA,'D3')),('Depto 4',dt(PA,'D4')),('Depto 5 (sobre los locales)',dt(PA,'D5')),('Puente y galería',m2(PA,'Circulación')),('Escalera y descanso',m2(PA,'Escalera')+m2(PA,'Descanso de escalera'))],
      ['Deptos 3 y 4 repiten a 1 y 2.',jun+'.','Barandal de 0.90 en escalera, puente','y galería (línea gris gruesa).','Baños y cocinas al pozo: vidrio esmerilado.','Muros del depto 5 no coinciden con los de','abajo: requieren trabes.'],'planta-alta.svg')
    json.dump(dict(pb=PB.van,pa=PA.van,pozo=POZO,plat=PLAT,esc1=ESC1,esc2=ESC2,desc=DESC,entrepiso=ENTREPISO,losa=LOSA,pretil=PRETIL,cajon=cu),open(os.path.join(OUT,'geometria.json'),'w'))
    t=['| Espacio | Área m² | Mín. Cuauhtémoc | Mín. CEV | Lado menor m | Mín. ambos | Ventana m² | Mín. 10 % Art. 180 | Mín. CEV 806 | ¿Cumple? |','|---|---|---|---|---|---|---|---|---|---|']
    for n,A,Ld,V,ma,ml,ca,cl,pc in CUARTOS:
        t.append(f'| {n.replace("D","Depto ",1)} | {A:.2f} | {f"{ma:.2f}" if ma else "sin cifra"} | {ca:.2f} | {Ld:.2f} | {f"{ml:.2f}" if ml else f"{cl:.2f} (CEV)"} | {V:.2f} | {A*.1:.2f} | {A*pc if pc else .16:.2f} | Sí |')
    t+=['','| Elemento | Medida del plano | Mín. Cuauhtémoc | Artículo | CEV 2017 | Sección | ¿Cumple? |','|---|---|---|---|---|---|---|']
    t+=[f'| {a} | {b} | {c} | {d} | {e} | {f or "—"} | Sí |' for a,b,c,d,e,f in FILAS]
    open(os.path.join(OUT,'tabla-cumplimiento.md'),'w',encoding='utf-8').write('\n'.join(t)+'\n')
    print(f'OK: 8.00 x 20.00 exactos en 2 plantas; {len(CUARTOS)} cuartos y {len(FILAS)} elementos sobre su minimo; area libre {LIB:.2f} m2')
main()
