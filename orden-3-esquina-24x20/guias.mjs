// Guías volumétricas a escala (proyección ortogonal), leídas de geometria.json. Uso: node guias.mjs carpeta_salida
// Metros. x 0..24 frente, y 0..20 fondo, z altura. Calle lateral en x=24. Escribe PPM.
import fs from 'fs';
const G=JSON.parse(fs.readFileSync(new URL('./geometria.json',import.meta.url))),H=G.entrepiso,Z=2*H,TP=Z+G.pretil,S=H-G.losa,BP=H+G.barda_pa,YL=G.y_loc,YC=G.y_caj;
const B=[]; const b=(x0,y0,z0,x1,y1,z1,c)=>B.push([x0,y0,z0,x1,y1,z1,c]);
const M=[236,228,214],AZO=[205,200,192],VID=[120,170,205],PTA=[140,85,45],PISO=[190,188,182],MET=[70,70,75],ESC=[170,168,165],BARDA=[222,212,196],RAYA=[240,190,40],CALLE=[150,150,150];
b(-12,-6,-.3,24,-1.5,-.12,CALLE); b(25.5,-6,-.3,30,26,-.12,CALLE); b(24,-6,-.3,25.5,-1.5,-.121,CALLE);
b(-12,-1.5,-.3,24,0,-.02,[205,203,198]); b(24,-1.5,-.3,25.5,26,-.021,[205,203,198]); b(0,0,-.3,24,20,0,PISO);
// planta baja: locales con el bloque de 2 cajones, y muros
const [qx0,qy0,qx1,qy1]=G.blq;
b(.05,0,0,24,qy0,H,M); b(.05,qy0,0,qx0,YL,H,M); b(qx1,qy0,0,24,YL,H,M); b(qx0,qy0,S,qx1,YL,H,M);
b(.05,YL,0,.2,19.95,BP,BARDA); b(.05,19.8,0,24,19.95,BP,BARDA); b(23.85,YC,0,24,19.95,BP,BARDA); b(23.85,6.1,S,24,YC,BP,BARDA);
b(22.4,YC,0,22.55,19.8,BP,BARDA); for(const c of G.cols) b(c[0],c[1],0,c[2],c[3],S,BARDA);
// planta alta: dos cuerpos con pretil
const cuerpo=(x0,y0,x1,y1)=>{b(x0,y0,S,x1,y1,Z,M);b(x0+.15,y0+.15,Z,x1-.15,y1-.15,Z+.01,AZO);
 b(x0,y0,Z-.3,x1,y0+.15,TP,M);b(x0,y1-.15,Z-.3,x1,y1,TP,M);b(x0,y0,Z-.3,x0+.15,y1,TP,M);b(x1-.15,y0,Z-.3,x1,y1,TP,M);};
cuerpo(.05,0,24,6.1); cuerpo(.05,11,22.55,17.25);
for(const q of G.plat) b(q[0],q[1],S,q[2],q[3],H,ESC);
for(const c of G.cajones){ b(c[0],c[1],0,c[0]+.08,c[3],.012,RAYA); b(c[2]-.08,c[1],0,c[2],c[3],.012,RAYA); const y=c[1]>10?c[3]-.35:c[1]+.2; b(c[0]+.4,y,0,c[2]-.4,y+.15,.13,[230,200,60]); }
const [ex0,ey0,ex1,ey1]=G.esc,n=Math.round((ey1-ey0)/.3),P=H/(n+1); for(let i=0;i<n;i++) b(ex0,ey1-.3*(i+1),Math.max(0,P*(i+1)-.3),ex1,ey1-.3*i,P*(i+1),ESC);
// puertas y ventanas: exactamente los vanos del plano
const e=.03; for(const [d,w,s,a,k,z0,z1,t] of G.ext){const col=t==='V'?VID:PTA,p=Math.min(w,w+s*e),q=Math.max(w,w+s*e); d==='h'?b(a,p,z0,k,q,z1,col):b(p,a,z0,q,k,z1,col);}
for(const [x0,y0,x1,y1] of G.rail){const h=y0===y1,L=h?x1-x0:y1-y0,m=Math.round(L/.5); h?b(x0,y0-.02,H+.85,x1,y0+.02,H+.9,MET):b(x0-.02,y0,H+.85,x0+.02,y1,H+.9,MET);
 for(let i=0;i<=m;i++){const u=L*i/m; h?b(x0+u-.02,y0-.02,H,x0+u+.02,y0+.02,H+.85,MET):b(x0-.02,y0+u-.02,H,x0+.02,y0+u+.02,H+.85,MET);}}

const dot=(a,c)=>a[0]*c[0]+a[1]*c[1]+a[2]*c[2],cr=(a,c)=>[a[1]*c[2]-a[2]*c[1],a[2]*c[0]-a[0]*c[2],a[0]*c[1]-a[1]*c[0]],nz=a=>{const l=Math.hypot(...a);return a.map(v=>v/l)};
function hit(o,d,any){let bt=1e9,bi=-1,bn=0;for(let i=0;i<B.length;i++){const q=B[i];let t0=1e-4,t1=1e9,ax=-1;for(let k=0;k<3;k++){if(Math.abs(d[k])<1e-9){if(o[k]<q[k]||o[k]>q[k+3]){t1=-1;break}continue}
 let u=(q[k]-o[k])/d[k],v=(q[k+3]-o[k])/d[k];if(u>v)[u,v]=[v,u];if(u>t0){t0=u;ax=k}if(v<t1)t1=v;if(t0>t1)break}
 if(t0<t1&&ax>=0&&t0<bt){if(any)return 1;bt=t0;bi=i;bn=ax}}return any?0:[bt,bi,bn]}
function render(file,W,H,c,fwd,esc){const f=nz(fwd),r=nz(cr(f,[0,0,1])),u=cr(r,f),sol=nz([.45,-.75,1.1]);const id=new Int32Array(W*H),px=Buffer.alloc(W*H*3);
 for(let j=0;j<H;j++)for(let i=0;i<W;i++){const a=(i+.5-W/2)/esc,h=(H/2-j-.5)/esc,o=[0,1,2].map(k=>c[k]+r[k]*a+u[k]*h-f[k]*60);const [t,q,n]=hit(o,f);let col=[226,236,244];id[j*W+i]=-1;
  if(q>=0){const p=o.map((v,k)=>v+f[k]*t),N=[0,0,0];N[n]=f[n]>0?-1:1;const s=p.map((v,k)=>v+N[k]*.002);const l=Math.max(0,dot(N,sol));const sh=l>0&&!hit(s,sol,1)?l:0;col=B[q][6].map(v=>Math.min(255,v*(.6+.5*sh)));id[j*W+i]=(B[q][6]===AZO?9000:B[q][6]===M?1000+(B[q][1]>=10?1:0):q)*3+n}
  px.set(col,(j*W+i)*3)}
 for(let j=0;j<H-1;j++)for(let i=0;i<W-1;i++){const k=j*W+i;if(id[k]!==id[k+1]||id[k]!==id[k+W])px.set([40,40,40],k*3)}
 fs.writeFileSync(file,Buffer.concat([Buffer.from(`P6 ${W} ${H} 255\n`),px]));}
const out=process.argv[2]||'.';
// Fachada: 60 px = 1 m. x=0 en px 48, x=24 en px 1488; piso z=0 en px 612; pretil 6.50 en px 222
render(out+'/fachada.ppm',1536,864,[12,0,3],[0,1,0],60);
const az=-38*Math.PI/180,el=48*Math.PI/180;
render(out+'/aerea.ppm',1536,1152,[12.6,9.6,2.2],[Math.sin(az)*Math.cos(el),Math.cos(az)*Math.cos(el),-Math.sin(el)],43);
