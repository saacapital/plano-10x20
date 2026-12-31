// Guías volumétricas exactas (proyección ortogonal) con las medidas del plano. Uso: node guias.mjs carpeta_salida
// Unidades: metros. x 0..10 frente, y 0..20 fondo, z altura. Escribe PPM.
import fs from 'fs';
const B=[]; const b=(x0,y0,z0,x1,y1,z1,c)=>B.push([x0,y0,z0,x1,y1,z1,c]);
const M=[236,228,214],AZO=[205,200,192],VID=[120,170,205],PTA=[140,85,45],PISO=[190,188,182],PATIO=[196,205,180],MET=[70,70,75],ESC=[170,168,165],BARDA=[222,212,196];
b(-12,-3.5,-.3,22,0,-.02,[150,150,150]); b(0,0,-.3,10,20,0,PISO); b(.15,8.5,0,9.85,12,.01,PATIO);
const vol=(x0,y0,x1,y1)=>{b(x0,y0,0,x1,y1,5.6,M);b(x0+.15,y0+.15,5.6,x1-.15,y1-.15,5.61,AZO);
 b(x0,y0,5.6,x1,y0+.15,6.5,M);b(x0,y1-.15,5.6,x1,y1,6.5,M);b(x0,y0,5.6,x0+.15,y1,6.5,M);b(x1-.15,y0,5.6,x1,y1,6.5,M);};
vol(0,0,8.65,8.5); vol(0,12,10,18.6);
b(9.85,0,0,10,20,2.6,BARDA); b(0,8.5,0,.15,12,2.6,BARDA); b(0,18.6,0,.15,20,2.6,BARDA); b(0,19.85,0,10,20,2.6,BARDA); b(4.925,18.6,0,5.075,20,2.6,BARDA);
const e=.03, fr=(y,s,a,c,z0,z1,k)=>s<0?b(a,y-e,z0,c,y,z1,k):b(a,y,z0,c,y+e,z1,k), lat=(x,a,c,z0,z1,k)=>b(x,a,z0,x+e,c,z1,k);
// fachada a la calle
fr(0,-1,.40,1.35,0,2.1,PTA); fr(0,-1,1.55,2.75,.4,2.1,VID); fr(0,-1,3.35,4.30,0,2.1,PTA); fr(0,-1,4.50,5.70,.4,2.1,VID);
fr(0,-1,6.25,7.25,0,2.1,PTA); fr(0,-1,.9,2.9,3.7,4.9,VID); fr(0,-1,4.6,6.6,3.7,4.9,VID); b(8.65,0,0,9.85,.06,2.4,MET);
// costado al pasillo y patio
lat(8.65,6.4,7.6,1,2.1,VID); lat(8.65,2.5,4.5,3.7,4.9,VID); lat(8.65,7,8,4.6,5.1,VID);
fr(8.5,1,.5,1.1,1.5,2.1,VID); fr(8.5,1,1.9,4,.9,2.1,VID); fr(8.5,1,.6,2.1,3.7,4.9,VID); fr(8.5,1,3.5,4.3,4.6,5.1,VID);
// deptos (ambos pisos) hacia el patio y al fondo
for(const z of [0,2.8]){ for(const [a,c] of [[3.95,4.85],[5.15,6.05]]) fr(12,-1,a,c,z,z+2.1,PTA);
 for(const [a,c] of [[2.2,3.4],[6.6,7.8]]) fr(12,-1,a,c,z+.9,z+2.1,VID); for(const [a,c] of [[.7,1.3],[8.7,9.3]]) fr(12,-1,a,c,z+1.5,z+2.1,VID);
 for(const [a,c] of [[2.6,4.2],[5.8,7.4]]) fr(18.6,1,a,c,z+.9,z+2.1,VID);}
// escalera exterior: 15 huellas de 0.28, 16 peraltes de 0.175
for(let i=0;i<15;i++) b(8.65-.28*(i+1),8.5,Math.max(0,.175*(i+1)-.3),8.65-.28*i,9.45,.175*(i+1),ESC);
b(3.45,8.5,2.65,4.45,10.9,2.8,ESC); b(3.45,10.9,2.65,6.2,12,2.8,ESC);
const rail=(x0,y0,x1,y1)=>{b(x0,y0,3.65,x1,y1,3.7,MET);const L=Math.max(x1-x0,y1-y0),n=Math.max(1,Math.round(L/.35));for(let i=0;i<=n;i++){const u=i/n,px=x1-x0>.1?x0+(x1-x0-.04)*u:x0,py=y1-y0>.1?y0+(y1-y0-.04)*u:y0;b(px,py,2.8,px+.04,py+.04,3.65,MET);}};
rail(3.45,8.5,3.49,12);rail(4.41,9.45,4.45,10.9);rail(4.45,10.9,6.2,10.94);rail(6.16,10.9,6.2,12);
for(let i=0;i<15;i++){const x=8.65-.28*(i+.5),z=.175*(i+1);b(x-.02,9.41,z,x+.02,9.45,z+.9,MET);b(x-.14,9.41,z+.85,x+.14,9.45,z+.95,MET);}
b(.9,9.9,0,1.7,10.7,.35,[120,95,70]); b(.8,9.8,1.2,1.8,10.8,2.3,[95,140,80]); b(1.2,10.2,.35,1.4,10.4,1.2,[110,80,55]);

const dot=(a,c)=>a[0]*c[0]+a[1]*c[1]+a[2]*c[2],cr=(a,c)=>[a[1]*c[2]-a[2]*c[1],a[2]*c[0]-a[0]*c[2],a[0]*c[1]-a[1]*c[0]],nz=a=>{const l=Math.hypot(...a);return a.map(v=>v/l)};
function hit(o,d,any){let bt=1e9,bi=-1,bn=0;for(let i=0;i<B.length;i++){const q=B[i];let t0=1e-4,t1=1e9,ax=-1;for(let k=0;k<3;k++){if(Math.abs(d[k])<1e-9){if(o[k]<q[k]||o[k]>q[k+3]){t1=-1;break}continue}
 let u=(q[k]-o[k])/d[k],v=(q[k+3]-o[k])/d[k];if(u>v)[u,v]=[v,u];if(u>t0){t0=u;ax=k}if(v<t1)t1=v;if(t0>t1)break}
 if(t0<t1&&ax>=0&&t0<bt){if(any)return 1;bt=t0;bi=i;bn=ax}}return any?0:[bt,bi,bn]}
function render(file,W,H,c,fwd,esc){const f=nz(fwd),r=nz(cr(f,[0,0,1])),u=cr(r,f),sol=nz([.45,-.75,1.1]);const id=new Int32Array(W*H),px=Buffer.alloc(W*H*3);
 for(let j=0;j<H;j++)for(let i=0;i<W;i++){const a=(i+.5-W/2)/esc,h=(H/2-j-.5)/esc,o=[0,1,2].map(k=>c[k]+r[k]*a+u[k]*h-f[k]*60);const [t,q,n]=hit(o,f);let col=[226,236,244];id[j*W+i]=-1;
  if(q>=0){const p=o.map((v,k)=>v+f[k]*t),N=[0,0,0];N[n]=f[n]>0?-1:1;const s=p.map((v,k)=>v+N[k]*.002);const l=Math.max(0,dot(N,sol));const sh=l>0&&!hit(s,sol,1)?l:0;col=B[q][6].map(v=>Math.min(255,v*(.6+.5*sh)));id[j*W+i]=(B[q][6]===M||B[q][6]===ESC?1000+(B[q][6]===ESC?q:B[q][1]>=12?1:0):q)*3+n}
  px.set(col,(j*W+i)*3)}
 for(let j=0;j<H-1;j++)for(let i=0;i<W-1;i++){const k=j*W+i;if(id[k]!==id[k+1]||id[k]!==id[k+W])px.set([40,40,40],k*3)}
 fs.writeFileSync(file,Buffer.concat([Buffer.from(`P6 ${W} ${H} 255\n`),px]));}
const out=process.argv[2]||'.';
// Fachada: 100 px = 1 m. Lote x=0 en px 268, x=10 en px 1268; piso z=0 en px 732, pretil 6.50 en px 82
render(out+'/fachada.ppm',1536,864,[5,0,3],[0,1,0],100);
const az=58*Math.PI/180,el=62*Math.PI/180;
render(out+'/aerea.ppm',1536,1152,[5,10,2.6],[-Math.sin(az)*Math.cos(el),Math.cos(az)*Math.cos(el),-Math.sin(el)],54);
