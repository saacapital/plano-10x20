// Guías volumétricas a escala (proyección ortogonal), leídas de geometria.json. Uso: node guias.mjs carpeta_salida
// Metros. x 0..8 frente, y 0..20 fondo, z altura. Escribe PPM.
import fs from 'fs';
const G=JSON.parse(fs.readFileSync(new URL('./geometria.json',import.meta.url))),H=G.entrepiso,Z=2*H,TP=Z+G.pretil;
const B=[]; const b=(x0,y0,z0,x1,y1,z1,c)=>B.push([x0,y0,z0,x1,y1,z1,c]);
const M=[236,228,214],AZO=[205,200,192],VID=[120,170,205],PTA=[140,85,45],PISO=[190,188,182],PATIO=[196,205,180],MET=[70,70,75],ESC=[170,168,165],BARDA=[222,212,196],RAYA=[240,190,40];
b(-12,-3.5,-.3,20,0,-.02,[150,150,150]); b(0,0,-.3,8,20,0,PISO); b(.2,5.5,0,7.8,10.4,.01,PATIO);
const [px0,py0,px1,py1]=G.pozo;
// volumen trasero (deptos 1 a 4) con pozo de luz
for(const [x0,y0,x1,y1] of [[.05,10.4,px0,19.95],[px1,10.4,7.95,19.95],[px0,10.4,px1,py0],[px0,py1,px1,19.95]]){b(x0,y0,0,x1,y1,Z,M);b(x0,y0,Z,x1,y1,Z+.01,AZO);}
const pre=(x0,y0,x1,y1)=>b(x0,y0,Z-.3,x1,y1,TP,M);
pre(.05,10.4,7.95,10.55);pre(.05,19.8,7.95,19.95);pre(.05,10.4,.2,19.95);pre(7.8,10.4,7.95,19.95);
pre(px0-.15,py0-.15,px1+.15,py0);pre(px0-.15,py1,px1+.15,py1+.15);pre(px0-.15,py0,px0,py1);pre(px1,py0,px1+.15,py1);
// volumen del frente: locales abajo, depto 5 arriba volando sobre cajón y pasillo
b(4.2,0,0,7.95,4.95,H-G.losa,M); b(.05,0,0,.2,4.95,H-G.losa,M); b(.05,0,H-G.losa,7.95,4.95,Z,M); b(.2,.15,Z,7.8,4.8,Z+.01,AZO);
pre(.05,0,7.95,.15);pre(.05,4.8,7.95,4.95);pre(.05,0,.2,4.95);pre(7.8,0,7.95,4.95);
b(.05,4.95,0,.2,10.4,2.4,BARDA); b(7.8,4.95,0,7.95,10.4,2.4,BARDA);
const c=G.cajon; b(c[2]-.08,c[1],0,c[2],c[3],.012,RAYA); b(c[0],c[3]-.08,0,c[2],c[3],.012,RAYA); b(c[0]+.3,c[3]-.35,0,c[2]-.3,c[3]-.2,.13,[230,200,60]);
// puertas y ventanas: exactamente los vanos del plano
const e=.03; const ext=(d,w0,w1,m)=>{ // caras que dan al exterior
 if(d==='h'){ if(w0===0) return [[w0,-1]]; if(w0===4.8) return [[w1,1]]; if(w0===10.4) return [[w0,-1]]; if(w0===16.95) return [[w0,-1]]; return []; }
 if(Math.abs(w1-px0)<1e-6) return [[w1,1]]; if(Math.abs(w0-px1)<1e-6) return [[w0,-1]]; return []; };
for(const [vs,z] of [[G.pb,0],[G.pa,H]]) for(const [t,d,w0,w1,a,k,,,,sill,alto] of vs){ if(t==='O') continue; const col=t==='V'||w0===0?VID:PTA;
 for(const [w,s] of ext(d,w0,w1)) d==='h'? b(a,Math.min(w,w+s*e),z+sill,k,Math.max(w,w+s*e),z+sill+alto,col) : b(Math.min(w,w+s*e),a,z+sill,Math.max(w,w+s*e),k,z+sill+alto,col); }
// escalera: 6 + 10 peraltes
const P=H/16,[ax0,ay0,ax1,ay1]=G.esc1,[bx0,by0,bx1,by1]=G.esc2,n1=Math.round((ax1-ax0)/.3),n2=Math.round((bx1-bx0)/.3);
for(let i=0;i<n1;i++) b(ax1-.3*(i+1),ay0,Math.max(0,P*(i+1)-.3),ax1-.3*i,ay1,P*(i+1),ESC);
const zd=P*(n1+1); b(...G.desc.slice(0,2),zd-.15,...G.desc.slice(2),zd,ESC);
for(let i=0;i<n2;i++) b(bx0+.3*i,by0,Math.max(0,zd+P*(i+1)-.3),bx0+.3*(i+1),by1,zd+P*(i+1),ESC);
for(const q of G.plat) b(q[0],q[1],H-.15,q[2],q[3],H,ESC);
const rail=(x0,y0,x1,y1)=>{b(x0,y0,H+.85,x1,y1,H+.9,MET);const L=Math.max(x1-x0,y1-y0),n=Math.max(1,Math.round(L/.35));for(let i=0;i<=n;i++){const u=i/n,px=x1-x0>.1?x0+(x1-x0-.04)*u:x0,py=y1-y0>.1?y0+(y1-y0-.04)*u:y0;b(px,py,H,px+.04,py+.04,H+.85,MET);}};
rail(4.1,4.95,4.14,6.7);rail(4.1,7.9,4.14,9.2);rail(2.9,9.2,4.14,9.24);rail(2.9,9.2,2.94,10.4);rail(5.26,4.95,5.3,10.4);
for(let i=0;i<n2;i++){const x=bx0+.3*(i+.5),z=zd+P*(i+1);for(const y of [by0,by1-.04]){b(x-.02,y,z,x+.02,y+.04,z+.85,MET);b(x-.15,y,z+.82,x+.15,y+.04,z+.9,MET);}}
b(6.6,8.9,0,7.4,9.7,.35,[120,95,70]); b(6.5,8.8,1.2,7.5,9.8,2.2,[95,140,80]); b(6.9,9.2,.35,7.1,9.4,1.2,[110,80,55]);

const dot=(a,c)=>a[0]*c[0]+a[1]*c[1]+a[2]*c[2],cr=(a,c)=>[a[1]*c[2]-a[2]*c[1],a[2]*c[0]-a[0]*c[2],a[0]*c[1]-a[1]*c[0]],nz=a=>{const l=Math.hypot(...a);return a.map(v=>v/l)};
function hit(o,d,any){let bt=1e9,bi=-1,bn=0;for(let i=0;i<B.length;i++){const q=B[i];let t0=1e-4,t1=1e9,ax=-1;for(let k=0;k<3;k++){if(Math.abs(d[k])<1e-9){if(o[k]<q[k]||o[k]>q[k+3]){t1=-1;break}continue}
 let u=(q[k]-o[k])/d[k],v=(q[k+3]-o[k])/d[k];if(u>v)[u,v]=[v,u];if(u>t0){t0=u;ax=k}if(v<t1)t1=v;if(t0>t1)break}
 if(t0<t1&&ax>=0&&t0<bt){if(any)return 1;bt=t0;bi=i;bn=ax}}return any?0:[bt,bi,bn]}
function render(file,W,H,c,fwd,esc){const f=nz(fwd),r=nz(cr(f,[0,0,1])),u=cr(r,f),sol=nz([.45,-.75,1.1]);const id=new Int32Array(W*H),px=Buffer.alloc(W*H*3);
 for(let j=0;j<H;j++)for(let i=0;i<W;i++){const a=(i+.5-W/2)/esc,h=(H/2-j-.5)/esc,o=[0,1,2].map(k=>c[k]+r[k]*a+u[k]*h-f[k]*60);const [t,q,n]=hit(o,f);let col=[226,236,244];id[j*W+i]=-1;
  if(q>=0){const p=o.map((v,k)=>v+f[k]*t),N=[0,0,0];N[n]=f[n]>0?-1:1;const s=p.map((v,k)=>v+N[k]*.002);const l=Math.max(0,dot(N,sol));const sh=l>0&&!hit(s,sol,1)?l:0;col=B[q][6].map(v=>Math.min(255,v*(.6+.5*sh)));id[j*W+i]=(B[q][6]===AZO?9000:B[q][6]===M||B[q][6]===ESC?1000+(B[q][6]===ESC?q:B[q][1]>=10?1:0):q)*3+n}
  px.set(col,(j*W+i)*3)}
 for(let j=0;j<H-1;j++)for(let i=0;i<W-1;i++){const k=j*W+i;if(id[k]!==id[k+1]||id[k]!==id[k+W])px.set([40,40,40],k*3)}
 fs.writeFileSync(file,Buffer.concat([Buffer.from(`P6 ${W} ${H} 255\n`),px]));}
const out=process.argv[2]||'.';
// Fachada: 100 px = 1 m. x=0 en px 368, x=8 en px 1168; piso z=0 en px 732; pretil 6.50 en px 82
render(out+'/fachada.ppm',1536,864,[4,0,3],[0,1,0],100);
const az=58*Math.PI/180,el=62*Math.PI/180;
render(out+'/aerea.ppm',1536,1152,[4,10,2.6],[-Math.sin(az)*Math.cos(el),Math.cos(az)*Math.cos(el),-Math.sin(el)],58);
