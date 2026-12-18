const cv=$('world'),ctx=cv.getContext('2d'),tau=Math.PI*2,cos=Math.cos,sin=Math.sin,glow=['#62f2d1','#74bfff','#ffab70','#c6a1ff','#f7d275','#ff8fbc','#70def8','#c2ed88'];
let zoom=1,rot=0,tilt=0,panX=0,panY=0,drag=null,screenPts=[],frame=0,shown={},activeDot=null,glassHover=false;
const zoomMax=()=>mode==='path'?10:42;
// Screen size of a tile (centre-to-edge, in CSS pixels) decides what the globe shows.
// Below NAME_AP: subject names only. From NAME_AP: the topic name inside each tile.
// From DETAIL_AP: the old topic card is drawn inside the tile you are zoomed into.
const NAME_AP=28, DETAIL_AP=150;
const hexTint=[[207,196,222],[189,211,196],[221,210,188],[189,208,220],[216,200,182],[216,198,210],[201,205,200],[221,214,184]];
let hexHits=[],focusId=null,holdNames=false,detailNeed=DETAIL_AP;
const vadd=(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]];
const vsub=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]];
const vdot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
const vcross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const vlen=a=>Math.sqrt(Math.max(0,vdot(a,a)));
const vnorm=a=>{const L=vlen(a)||1;return [a[0]/L,a[1]/L,a[2]/L]};
const sph=(lat,lon)=>{const cl=cos(lat);return [cl*sin(lon),-sin(lat),cl*cos(lon)]};
const wrapLon=lon=>{while(lon<=-Math.PI)lon+=tau;while(lon>Math.PI)lon-=tau;return lon};
function buildHexCells(){
 // Watertight dual of a latitude triangulation: 2,445 cells, almost all hexagons.
 // A sphere cannot be tiled by hexagons alone, so a few pentagons and heptagons remain.
 const sizes=[6,10,15,21,27,32,37,42,47,52,57,61,65,68,72,75,78,80,82,83,84,85,85,85,84,83,82,80,78,75,72,68,65,61,57,52,47,42,37,32,27,21,15,10,6];
 const R=sizes.length,verts=[sph(-Math.PI/2+1e-8,0)],rings=[];
 for(let i=0;i<R;i++){
  const lat=-Math.PI/2+(i+1)*Math.PI/(R+1),n=sizes[i],ring=[];
  for(let k=0;k<n;k++){verts.push(sph(lat,-Math.PI+k*tau/n));ring.push(verts.length-1)}
  rings.push(ring)
 }
 verts.push(sph(Math.PI/2-1e-8,0));
 const north=verts.length-1,tris=[];
 function fan(pole,ring,inward){const n=ring.length;for(let i=0;i<n;i++)tris.push(inward?[pole,ring[(i+1)%n],ring[i]]:[pole,ring[i],ring[(i+1)%n]])}
 function stitch(a,b){
  const n=a.length,m=b.length;let i=0,j=0,guard=0;
  while((i<n||j<m)&&guard<n+m+8){guard++;
   if(j===m||(i<n&&i/n<=(m?j/m:1))){tris.push([a[i%n],a[(i+1)%n],b[j%m]]);i++}
   else{tris.push([b[j%m],a[i%n],b[(j+1)%m]]);j++}}
 }
 fan(0,rings[0],false);
 for(let i=0;i<R-1;i++)stitch(rings[i],rings[i+1]);
 fan(north,rings[R-1],true);
 const inc=verts.map(()=>[]);
 tris.forEach((t,ti)=>t.forEach(v=>inc[v].push(ti)));
 const cells=verts.map((p,v)=>{
  const cents=inc[v].map(ti=>{const [a,b,c]=tris[ti];return vnorm(vadd(vadd(verts[a],verts[b]),verts[c]))});
  const ref=Math.abs(p[1])<.9?[0,-1,0]:[1,0,0],east=vnorm(vcross(ref,p)),northv=vcross(p,east);
  cents.sort((A,B)=>{const da=vsub(A,p),db=vsub(B,p);return Math.atan2(vdot(da,northv),vdot(da,east))-Math.atan2(vdot(db,northv),vdot(db,east))});
  return {center:p,verts:cents,id:null,sub:0}
 });
 // Bands run west to east. 118° puts Mathematics, Science, The Arts, Technology,
 // Humanities, Health and a Languages edge on the opening face. English sits just around the limb.
 const bandOrder=[3,2,4,5,0,1,6,7];
 function place(shift){
  const keyed=cells.map(cell=>({cell,lon:wrapLon(Math.atan2(cell.center[0],cell.center[2])+shift),lat:Math.asin(Math.max(-1,Math.min(1,-cell.center[1])))}));
  keyed.sort((a,b)=>a.lon-b.lon||a.lat-b.lat);
  let i=0;
  for(const k of bandOrder){
   const slice=keyed.slice(i,i+groups[k].length);i+=groups[k].length;
   const nodes=groups[k].slice().sort((a,b)=>endYear(a)-endYear(b)||(D[a][3]<D[b][3]?-1:D[a][3]>D[b][3]?1:0));
   slice.sort((a,b)=>b.lat-a.lat||a.lon-b.lon);
   slice.forEach((item,n)=>{item.cell.id=nodes[n];item.cell.sub=k})
  }
 }
 place(118*Math.PI/180);
 if(cells.some(c=>!c.id))throw Error('Hex map did not place every topic');
 return cells
}
const hexCells=buildHexCells();
const pts={},lines=[];
groups.forEach((rows,k)=>{
 let t=k*tau/8-1.96;
 rows.forEach((id,n)=>{
  let z=1-2*(n+.5)/rows.length,rr=Math.sqrt(Math.max(0,1-z*z)),phi=t+((n*.618034)%1-.5)*.77+.4*z;
  pts[id]=[rr*cos(phi),rr*sin(phi),z]
 })
});
for(let i of ids)for(let j of [...(E[i]||[]).map(r=>r[0]),...(A[i]?.[0]||[])]){let a=pts[i],b=pts[j];if(a&&b&&Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2])<.52)lines.push([i,j])}
const labels=[];
groups.forEach((_,k)=>{const b=button(names[k],()=>browse(k),'region');$('labels').append(b);labels.push(b)});
function pip(x,y,poly){let w=false;for(let i=0,j=poly.length-1;i<poly.length;j=i++){const xi=poly[i][0],yi=poly[i][1],xj=poly[j][0],yj=poly[j][1];if((yi>y)!==(yj>y)&&x<(xj-xi)*(y-yi)/((yj-yi)||1e-9)+xi)w=!w}return w}
function hitHex(px,py){
 let best=null,depth=-1;
 for(const h of hexHits){if(h.depth<depth)continue;if(pip(px,py,h.poly)){best=h.id;depth=h.depth}}
 if(best)return best;
 let bd=1e9,id=null;
 for(const h of hexHits){const d=Math.hypot(px-h.cx,py-h.cy);if(d<=Math.max(8,h.ap*1.08)&&d<bd){bd=d;id=h.id}}
 return id
}
function fitLines(text,maxW,maxLines,fs){
 ctx.font='500 '+fs+'px "Helvetica Neue",Arial,sans-serif';
 const words=String(text||'').replace(/\s+/g,' ').trim().split(' ').filter(Boolean);
 if(!words.length)return [];
 const lines=[];let cur='',wi=0;
 while(wi<words.length&&lines.length<maxLines){
  const word=words[wi],trial=cur?cur+' '+word:word;
  if(ctx.measureText(trial).width<=maxW){cur=trial;wi++;continue}
  if(cur){lines.push(cur);cur='';continue}
  let cut=word;while(cut.length>1&&ctx.measureText(cut+'…').width>maxW)cut=cut.slice(0,-1);
  lines.push(cut.length<word.length?cut+'…':cut);wi=words.length;cur=''
 }
 if(cur&&lines.length<maxLines)lines.push(cur);
 if(wi<words.length&&lines.length){let last=lines[lines.length-1].replace(/…$/,'')+'…';while(last.length>1&&ctx.measureText(last).width>maxW)last=last.slice(0,-2)+'…';lines[lines.length-1]=last}
 return lines
}
function drawHexGlobe(w,h){
 if(zoom<=1.001){focusId=null;holdNames=false}
 const x=w/2+panX,y=h*.485+panY,r=Math.min(w*.382,h*.374)*zoom,c=cos(rot),s=sin(rot),u=cos(tilt),vv=sin(tilt);
 const rotP=([a,b,z])=>{const l=c*z-s*a,depth=l*u+b*vv;return [c*a+s*z,u*b-vv*l,depth]};
 const proj=([x3,y3,depth])=>{const m=r/(1.075-depth*.075);return [x+x3*m,y+y3*m]};
 function clipFront(poly){
  const out=[];
  for(let i=0;i<poly.length;i++){
   const A=poly[i],B=poly[(i+1)%poly.length],ain=A[2]>=0,bin=B[2]>=0;
   if(ain&&bin)out.push(B);
   else if(ain!==bin){const t=(0-A[2])/(B[2]-A[2]||1e-9);out.push([A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t,0]);if(bin)out.push(B)}
  }
  return out
 }
 function metrics(poly){
  let cx=0,cy=0;for(const p of poly){cx+=p[0];cy+=p[1]}cx/=poly.length;cy/=poly.length;
  let ap=1e9;
  for(let i=0;i<poly.length;i++){const a=poly[i],b=poly[(i+1)%poly.length],dx=b[0]-a[0],dy=b[1]-a[1],L=Math.hypot(dx,dy)||1;ap=Math.min(ap,Math.abs(dx*(a[1]-cy)-dy*(a[0]-cx))/L)}
  return {cx,cy,ap}
 }
 const Rscreen=r/1.075;
 ctx.beginPath();ctx.arc(x,y,Rscreen,0,tau);ctx.fillStyle='#e4e2e8';ctx.fill();
 const drawn=[];
 for(const cell of hexCells){
  const rc=rotP(cell.center);
  if(rc[2]<.02)continue;
  const rv=cell.verts.map(rotP),clipped=rv.some(p=>p[2]<0),poly3=clipped?clipFront(rv):rv;
  if(poly3.length<3)continue;
  const poly=poly3.map(proj);
  let minX=1e9,minY=1e9,maxX=-1e9,maxY=-1e9;
  for(const p of poly){minX=Math.min(minX,p[0]);minY=Math.min(minY,p[1]);maxX=Math.max(maxX,p[0]);maxY=Math.max(maxY,p[1])}
  if(maxX<-30||maxY<-30||minX>w+30||minY>h+30)continue;
  const m=metrics(poly);
  drawn.push({cell,poly,depth:rc[2],clipped,cx:m.cx,cy:m.cy,ap:m.ap})
 }
 drawn.sort((a,b)=>a.depth-b.depth);
 const shade=v=>Math.max(0,Math.min(255,v|0));
 for(const d of drawn){
  const L=.97+.08*Math.max(0,Math.min(1,d.depth)),tint=hexTint[d.cell.sub];
  let cx=0,cy=0;for(const p of d.poly){cx+=p[0];cy+=p[1]}cx/=d.poly.length;cy/=d.poly.length;
  ctx.beginPath();
  d.poly.forEach((p,i)=>{const dx=p[0]-cx,dy=p[1]-cy,len=Math.hypot(dx,dy)||1,ox=p[0]+dx/len*.45,oy=p[1]+dy/len*.45;i?ctx.lineTo(ox,oy):ctx.moveTo(ox,oy)});
  ctx.closePath();
  ctx.fillStyle='rgba('+shade(tint[0]*L)+','+shade(tint[1]*L)+','+shade(tint[2]*L)+',.97)';
  ctx.fill()
 }
 ctx.save();ctx.beginPath();ctx.arc(x,y,Rscreen,0,tau);ctx.clip();
 const g=ctx.createRadialGradient(x-Rscreen*.34,y-Rscreen*.38,Rscreen*.05,x+Rscreen*.08,y+Rscreen*.16,Rscreen*1.02);
 g.addColorStop(0,'rgba(255,255,255,.22)');g.addColorStop(.45,'rgba(255,255,255,.04)');g.addColorStop(1,'rgba(16,20,30,.16)');
 ctx.fillStyle=g;ctx.fillRect(x-Rscreen,y-Rscreen,Rscreen*2,Rscreen*2);ctx.restore();
 ctx.lineJoin='round';ctx.lineCap='round';
 for(const d of drawn){
  ctx.beginPath();d.poly.forEach((p,i)=>i?ctx.lineTo(p[0],p[1]):ctx.moveTo(p[0],p[1]));ctx.closePath();
  const hot=d.cell.id===focusId;
  ctx.strokeStyle=hot?'rgba(255,255,255,.96)':'rgba(255,255,255,'+(0.42+.4*d.depth)+')';
  ctx.lineWidth=hot?Math.max(1.5,Math.min(2.8,d.ap*.04)):Math.max(.7,Math.min(1.7,Rscreen*.0032));
  ctx.stroke()
 }
 ctx.beginPath();ctx.arc(x,y,Rscreen,0,tau);ctx.strokeStyle='rgba(255,255,255,.48)';ctx.lineWidth=1.3;ctx.stroke();
 let centerCell=null,bestD=1e9;
 for(const d of drawn){if(d.depth<.25)continue;const dist=Math.hypot(d.cx-x,d.cy-y);if(dist<bestD){bestD=dist;centerCell=d}}
 const viewAp=centerCell?centerCell.ap:0;
 detailNeed=Math.min(DETAIL_AP,Math.max(76,Math.min(w,h)*.36));
 if(viewAp<detailNeed*.92)holdNames=false;
 cv.dataset.ap=viewAp.toFixed(1);
 cv.dataset.hex=viewAp>=detailNeed?'deep':viewAp>=NAME_AP?'mid':'far';
 cv.dataset.focus=focusId||'';
 hexHits=drawn.map(d=>({id:d.cell.id,sub:d.cell.sub,poly:d.poly.map(p=>[p[0],p[1]]),cx:d.cx,cy:d.cy,ap:d.ap,depth:d.depth}));
 shown={};screenPts=[];
 for(const d of drawn){shown[d.cell.id]=[d.cx,d.cy];if(d.depth>=0)screenPts.push([d.cx,d.cy,d.cell.id])}
 if(viewAp>=NAME_AP){
  ctx.textAlign='center';ctx.textBaseline='middle';
  for(const d of drawn){
   if(d.clipped||d.depth<.52||d.ap<NAME_AP)continue;
   if(glass.classList.contains('in-hex')&&!glass.hidden&&glass.dataset.topic===d.cell.id)continue;
   const fs=Math.max(9,Math.min(14.5,d.ap*.28)),maxW=Math.max(20,d.ap*1.28),maxLines=Math.max(2,Math.min(5,Math.floor(d.ap*1.35/fs)));
   const lines=fitLines(mathText(title(d.cell.id)),maxW,maxLines,fs);
   if(!lines.length)continue;
   const lh=fs*1.14,y0=d.cy-(lines.length-1)*lh/2;
   ctx.font='500 '+fs+'px "Helvetica Neue",Arial,sans-serif';
   ctx.fillStyle='rgba(42,48,60,'+(0.58+.34*Math.min(1,d.depth))+')';
   lines.forEach((ln,i)=>ctx.fillText(ln,d.cx,y0+i*lh))
  }
 }
 labels.forEach(b=>b.hidden=true);
 if(viewAp<NAME_AP){
  const buckets=names.map(()=>({sx:0,sy:0,n:0,depth:0}));
  for(const d of drawn){if(d.depth<.28||d.clipped)continue;const b=buckets[d.cell.sub];b.sx+=d.cx;b.sy+=d.cy;b.n++;b.depth=Math.max(b.depth,d.depth)}
  const boxes=[],order=[1,0,2,4,5,6,7,3];
  for(const k of order){
   const b=buckets[k];if(b.n<5)continue;
   let cx=b.sx/b.n,cy=b.sy/b.n,dx=cx-x,dy=cy-y,dist=Math.hypot(dx,dy)||1,maxR=Rscreen*.8;
   if(dist>maxR){cx=x+dx/dist*maxR;cy=y+dy/dist*maxR}
   const label=labels[k];label.hidden=false;
   const width=label.offsetWidth||80,hgt=label.offsetHeight||20;
   const shifts=[[0,0],[0,-42],[0,42],[0,-78],[0,78],[0,-110],[0,110]];
   let placed=false,px=cx,py=cy;
   for(const [sx,sy] of shifts){
    const qx=cx+sx,qy=cy+sy;
    if(Math.hypot(qx-x,qy-y)>maxR)continue;
    if(boxes.some(([bx,by,bw,bh])=>Math.abs(bx-qx)<(bw+width)/2+10&&Math.abs(by-qy)<(bh+hgt)/2+8))continue;
    px=qx;py=qy;placed=true;break
   }
   if(!placed&&k!==1){label.hidden=true;continue}
   boxes.push([px,py,width,hgt]);label.style.left=px+'px';label.style.top=py+'px';label.style.opacity=b.depth<.5?.72:1
  }
  $('maptitle').textContent='TAP A SUBJECT  ·  SCROLL TO ZOOM'
 }else $('maptitle').textContent=viewAp>=detailNeed?'TOPIC OPENS INSIDE ITS HEXAGON':'SCROLL TO ZOOM  ·  TAP A HEXAGON';
 syncHexGlass()
}
function draw(){
 const path=mode==='path',w=cv.clientWidth,h=cv.clientHeight,scale=Math.min(devicePixelRatio||1,2);
 if(!w||!h)return;
 cv.width=w*scale;cv.height=h*scale;ctx.scale(scale,scale);
 cv.dataset.zoom=zoom.toFixed(3);cv.dataset.mode=mode;
 if(!path){cv.dataset.hex=cv.dataset.hex||'far';drawHexGlobe(w,h);ctx.globalAlpha=1;return}
 cv.dataset.hex='path';
 const x=w/2+panX,y=h*.485+panY,r=Math.min(w*.382,h*.374)*zoom,c=cos(rot),s=sin(rot),u=cos(tilt),v=sin(tilt);
 function project([a,b,z]){let l=c*z-s*a,depth=l*u+b*v,m=r/(1.075-depth*.075);return [x+(c*a+s*z)*m,y+(u*b-v*l)*m,depth]}
 function point(a,b,rad,col,alpha=1){ctx.globalAlpha=alpha;ctx.fillStyle=col;ctx.beginPath();ctx.arc(a,b,rad,0,tau);ctx.fill()}
 function haze(a,b,rad,col,alpha=1){let g=ctx.createRadialGradient(a,b,0,a,b,rad);g.addColorStop(0,col);g.addColorStop(1,col+'00');point(a,b,rad,g,alpha)}
 function line(a,b,col,opacity,weight=1){ctx.globalAlpha=opacity;ctx.strokeStyle=col;ctx.lineWidth=weight;ctx.beginPath();ctx.moveTo(...a.slice(0,2));ctx.lineTo(...b.slice(0,2));ctx.stroke()}
 for(let i=1;i<390;i++)point(w*((i*.618)%1),h*(sin(i*32)*.49+.5),.35+(i%5)*.13,'#b6e8ff',.13+i%8*.044)
 haze(x,y,r*1.45,'#178eb1',.61);haze(x-r*.36,y-r*.3,r*1.06,'#218785',.46);
 let orb=ctx.createRadialGradient(x-.16*r,y-.22*r,0,x,y,r*.94);orb.addColorStop(0,'#133f52');orb.addColorStop(.78,'#0a2036');orb.addColorStop(.97,'#10354c');orb.addColorStop(1,'#326675');point(x,y,r*.935,orb);
 ctx.strokeStyle='#7fdcf3';ctx.lineWidth=.85;
 for(let f of [.943,1.04,1.069]){ctx.globalAlpha=f<1?.62:.19;ctx.beginPath();ctx.arc(x,y,r*f,0,tau);ctx.stroke()}
 for(let n=0;n<120;n++){let a=n*tau/120,m=n%5===0?1.098:1.076;line([x+r*1.06*cos(a),y+r*1.06*sin(a)],[x+r*m*cos(a),y+r*m*sin(a)],'#80dfed',.38)}
 for(let j=1;j<9;j++){
 let prev;
 for(let n=0;n<=100;n++){let t=n*tau/100,phi=j*Math.PI/9,p=project([sin(phi)*cos(t),sin(phi)*sin(t),cos(phi)]);if(prev)line(prev,p,'#9ad9ec',.09,.75);prev=p}
 }
 let dots={};for(let i of ids)dots[i]=project(pts[i]);
 for(let [i,j] of lines)line(dots[i],dots[j],glow[cat(i)],(path?.045:.11)*(1+dots[i][2]),.78);
 const dotGrow=Math.min(2.1,Math.pow(Math.max(1,zoom),.3));
 screenPts=[];shown={};
 for(let i of ids){
 let [a,b,z]=dots[i],color=glow[cat(i)],size=(z+1)*.66+.47;
 if(!path)shown[i]=[a,b];
 if(!path&&z>.76&&i.charCodeAt(1)%5===0)haze(a,b,7*dotGrow,color,.46);
 point(a,b,size*Math.min(1.22,r/230+.16)*dotGrow,color,(path?.23:1)*(z<0?.19:.44+.52*z));
 if(!path&&z>=0)screenPts.push([a,b,i])
 }
 labels.forEach(b=>b.hidden=true);
 {
 const order=routeIDs.length?routeIDs:[goal],live=new Set(routeIDs),nodes={},markers=new Set(selectedStart),n=order.length,cols=Math.max(2,Math.ceil(Math.sqrt(n*1.3))),rows=Math.ceil(n/cols);
 order.forEach((id,j)=>{
 let row=Math.floor(j/cols),col=j%cols,len=Math.min(cols,n-row*cols),a=(row%2?-1:1)*(col-(len-1)/2)*1.22/Math.max(1,cols-1),b=rows===1?-.35*a:(row/(rows-1)-.5)*1.24;
 if(n<6){a=n===1?0:-.63+1.26*j/(n-1);b=n===1?0:-.6*a+.13*sin(j*2.1)}
 else {a+=.07*sin(b*5);b+=.085*sin(4*a+row)}
 nodes[id]=project([a,b,Math.sqrt(Math.max(.05,1-a*a-b*b))])
 });
 for(let j=1;j<n;j++){
 let a=nodes[order[j-1]],b=nodes[order[j]];
 line(a,b,'#4fe6df',.10,10);line(a,b,'#a4fff4',.9,1.7)
 }
 if(highlight&&nodes[highlight])for(let [j,kind] of E[highlight]||[])if(nodes[j]&&(kind.startsWith('grade_')||['suggested','sequence_advice'].includes(kind))){
 ctx.setLineDash([3,6]);line(nodes[highlight],nodes[j],'#ffd584',.94,2);ctx.setLineDash([])}
  let compact=r/cols<17,radius=(compact?Math.max(1.8,r*.30/cols):Math.max(5,Math.min(14,r*.47/cols)))*Math.min(1.6,Math.pow(Math.max(1,zoom),.25));
 for(let i of order){
 let [a,b,z]=nodes[i],on=live.has(i),hot=highlight===i,col=i===goal?'#ffd584':on?'#6cf8e1':markers.has(i)?'#add2ed':'#7891a6',q=radius*(hot?1.32:1);
 if(on&&(!compact||hot||i===goal))haze(a,b,q*2.8,col,hot?.96:.65);
 if(i===routeIDs[0]){ctx.globalAlpha=.82;ctx.strokeStyle=col;ctx.beginPath();ctx.arc(a,b,q+7,0,tau);ctx.stroke()}point(a,b,q+(compact?.45:2),col);point(a,b,q,on?col:'#102e43');
 ctx.font='bold '+Math.max(9,q)+'px Arial';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillStyle=on?'#082037':'#dcf6ff';if(!compact)ctx.fillText(on?routeIDs.indexOf(i)+1:'–',a,b);
 screenPts.push([a,b,i]);shown[i]=[a,b]
 }
 $('maptitle').textContent=routeIDs.length?'YOUR PATH   ·   '+routeIDs.length+' REMAINING':'GOAL MARKED AS KNOWN'
 }
 if(activeDot&&shown[activeDot]&&glassOpen()){
 let [a,b]=shown[activeDot],q=(path?10:6)+3*Math.min(1.6,Math.pow(Math.max(1,zoom),.25));
 ctx.globalAlpha=.9;ctx.strokeStyle='#ffffff';ctx.lineWidth=2;ctx.shadowColor='#8ff5e4';ctx.shadowBlur=14;ctx.beginPath();ctx.arc(a,b,q+5,0,tau);ctx.stroke();
 ctx.shadowBlur=0;ctx.globalAlpha=.55;ctx.strokeStyle='#8ff5e4';ctx.lineWidth=1.2;ctx.beginPath();ctx.arc(a,b,q+10,0,tau);ctx.stroke()
 }
 ctx.globalAlpha=1
}
function refresh(){if(!frame)frame=requestAnimationFrame(()=>{frame=0;draw()})}
// The floating card stays on the learning path. On the globe, zooming opens the same content inside a hexagon.
let hoverDot=null,hoverCloseTimer=0,lastPointer='mouse';
function cancelHoverClose(){clearTimeout(hoverCloseTimer);hoverCloseTimer=0}
function scheduleHoverClose(ms){cancelHoverClose();hoverCloseTimer=setTimeout(()=>{hoverCloseTimer=0;if(glass.classList.contains('in-hex'))return;if(!glassHover&&hoverDot!==activeDot)closeGlass()},ms)}
function nearest(e){let best=16,id;for(let [a,b,i] of screenPts){let d=Math.hypot(e.offsetX-a,e.offsetY-b);if(d<best){best=d;id=i}}return id}
function clampPan(){const w=cv.clientWidth,h=cv.clientHeight,lx=w*(.12+.5*Math.max(0,zoom-.6)),ly=h*(.12+.5*Math.max(0,zoom-.6));panX=Math.max(-lx,Math.min(lx,panX));panY=Math.max(-ly,Math.min(ly,panY))}
function zoomAt(next,px,py){
 const w=cv.clientWidth,h=cv.clientHeight,prev=zoom;next=Math.max(.68,Math.min(zoomMax(),next));
 if(px==null){px=w/2;py=h*.485}
 if(mode!=='path'&&next>prev+1e-4){
  const hit=hitHex(px,py);
  if(hit&&hit!==focusId){focusId=hit;holdNames=false}
  else if(hit)focusId=hit;
  else if(!focusId)focusId=hitHex(w/2,h*.485)
 }
 const k=next/zoom;panX=(px-w/2)-(px-w/2-panX)*k;panY=(py-h*.485)-(py-h*.485-panY)*k;zoom=next;
 if(zoom<=1.001&&mode!=='path'){panX*=.5;panY*=.5}
 clampPan();refresh();
 if(mode==='path'){if(glassOpen()&&!glassAllowed())closeGlass();else if(!glass.hidden){sizeGlass();placeGlass()}}
}
function zoomBy(s){
 if(mode!=='path'&&focusId){const h=hexHits.find(x=>x.id===focusId);if(h)return zoomAt(zoom*s,h.cx,h.cy)}
 zoomAt(zoom*s)
}
function resetView(){zoom=1;rot=tilt=panX=panY=0;focusId=null;holdNames=false;closeGlass();refresh()}
cv.onpointerdown=e=>{lastPointer=e.pointerType;cancelHoverClose();if(e.button!==0&&e.pointerType==='mouse')return;cv.setPointerCapture(e.pointerId);drag=[e.clientX,e.clientY,rot,tilt,panX,panY]};
cv.onpointermove=e=>{if(drag){let dx=e.clientX-drag[0],dy=e.clientY-drag[1];if(Math.hypot(dx,dy)>=5&&glassOpen()&&!glass.classList.contains('in-hex'))closeGlass(true);hoverDot=null;
 if(mode==='path'&&zoom>1.2){panX=drag[4]+dx;panY=drag[5]+dy;clampPan()}
 else{const k=.007/Math.max(1,zoom*.7);rot=drag[2]+dx*k;tilt=drag[3]-dy*k;if(mode==='path'){rot=Math.max(-.58,Math.min(.58,rot));tilt=Math.max(-.52,Math.min(.52,tilt))}}
 refresh();if(mode==='path')placeGlass();return}
 const i=mode==='path'?nearest(e):hitHex(e.offsetX,e.offsetY);cv.style.cursor=i?'pointer':'';
 if(mode!=='path'||e.pointerType==='touch')return;
 if(i){hoverDot=i;cancelHoverClose();if(!glassOpen()||activeDot!==i)openGlass(i)}
 else{hoverDot=null;if(glassOpen())scheduleHoverClose(300)}
};
cv.onpointerleave=e=>{cv.style.cursor='';hoverDot=null;if(e.pointerType!=='touch'&&glassOpen()&&!glass.classList.contains('in-hex'))scheduleHoverClose(300)};cv.onpointercancel=()=>drag=null;
cv.onpointerup=e=>{if(drag&&Math.hypot(e.clientX-drag[0],e.clientY-drag[1])<5){
 if(mode==='path'){let i=nearest(e);if(i){cancelHoverClose();openGlass(i)}else closeGlass(true)}
 else{const i=hitHex(e.offsetX,e.offsetY);if(i){focusId=i;holdNames=false}else{focusId=null;holdNames=true;closeGlass(true)}refresh()}
}drag=null};
cv.addEventListener('wheel',e=>{e.preventDefault();
 let d=e.deltaY*(e.deltaMode===1?16:e.deltaMode===2?cv.clientHeight:1);d=Math.max(-240,Math.min(240,d));
 zoomAt(zoom*Math.exp(-d*(e.ctrlKey?.01:.0022)),e.offsetX,e.offsetY)},{passive:false});
$('plus').onclick=()=>zoomBy(1.23);$('minus').onclick=()=>zoomBy(.82);$('reset').onclick=resetView;window.addEventListener('resize',()=>{refresh();if(mode==='path')placeGlass()});

// ---- Topic card. On the learning path it floats beside a dot. On the globe it is clipped inside a hexagon. ----
const glass=el('div','','glass');glass.id='glass';glass.hidden=true;glass.setAttribute('role','dialog');glass.setAttribute('aria-labelledby','glassTitle');
const glassHead=el('div','','glass-head'),glassMeta=el('div','','glass-meta'),glassClose=button('×',()=>{
 if(glass.classList.contains('in-hex')){holdNames=true;glassHover=false;closeGlass(true);return}
 closeGlass();cv.focus?.()
},'glass-close');
glassClose.setAttribute('aria-label','Close topic');glassHead.append(glassMeta,glassClose);
const glassBody=el('div','','glass-body');glassBody.tabIndex=0;
const glassFoot=el('div','','glass-foot');glass.append(glassHead,glassBody,glassFoot);$('scene').append(glass);
let glassTimer=0;
function glassOpen(){return !glass.hidden&&!glass.classList.contains('closing')}
glass.addEventListener('pointerenter',e=>{if(e.pointerType==='touch')return;glassHover=true;cancelHoverClose()});
glass.addEventListener('pointerleave',e=>{glassHover=false;if(glass.classList.contains('in-hex'))return;if(e.pointerType!=='touch'&&glassOpen())scheduleHoverClose(240)});
glassClose.addEventListener('click',()=>{glassHover=false;cancelHoverClose()});
for(const t of ['wheel','pointerdown','pointermove','pointerup','touchstart','touchmove','dblclick'])glass.addEventListener(t,e=>e.stopPropagation(),{passive:true});
const plainOf=s=>decodeEntities(String(s||'').replace(/<[^<>]*>/g,' ')).replace(/\s+/g,' ').trim();
function elaborations(i){return (T[i]||[]).filter(r=>plainOf(r[2]).length>0)}
function exampleBlock(t,label){let v=el('div','','glass-example');if(label)v.append(el('small',label));v.append(richText(t));return v}
function fillGlass(i){
 glass.dataset.topic=i;glassMeta.replaceChildren();
 const m=el('small',D[i][1]+'  ·  '+D[i][2],'glass-subject');m.style.color=glow[cat(i)];glassMeta.append(m);
 if(D[i][3]&&!D[i][1].includes(D[i][3]))glassMeta.append(el('small',D[i][3],'glass-code'));
 const body=[];const name=title(i),h=el('h3',name);h.id='glassTitle';body.push(h);
 if(plainOf(D[i][0])&&plainOf(D[i][0])!==plainOf(name)){const d=el('div','','glass-desc');d.append(richText(D[i][0]));body.push(d)}
 const list=elaborations(i);
 if(list.length){
  let k=0;for(let n=1;n<list.length;n++)if(plainOf(list[n][2]).length<plainOf(list[k][2]).length)k=n;
  const ex=el('div','','glass-examples');ex.append(el('div','Simple example','glass-label'),exampleBlock(list[k][2]));
  const rest=list.filter((_,n)=>n!==k);
  if(rest.length){
   const more=el('div','','glass-more');more.hidden=true;rest.forEach((r,n)=>more.append(exampleBlock(r[2],'Example '+(n+2))));
   const toggle=button('Show more examples ('+rest.length+')',()=>{more.hidden=!more.hidden;toggle.textContent=more.hidden?'Show more examples ('+rest.length+')':'Hide extra examples';toggle.setAttribute('aria-expanded',String(!more.hidden));if(mode==='path')placeGlass()},'glass-pill');
   toggle.setAttribute('aria-expanded','false');ex.append(toggle,more)
  }
  body.push(ex)
 }
 glassBody.replaceChildren(...body);glassBody.scrollTop=0;
 glassFoot.replaceChildren();
 if(i!==goal||mode!=='path')glassFoot.append(button('Make this my goal →',()=>{closeGlass(true);choose(i)},'glass-goal'));
 glassFoot.hidden=!glassFoot.children.length
}
function glassAllowed(){return mode==='path'}
function clearHexStyle(){
 glass.classList.remove('in-hex','long-title');
 glass.style.clipPath='';glass.style.padding='';glass.style.height='';glass.style.maxHeight='';
 glass.style.width='';glass.style.background='';glass.style.fontSize='';glass.style.borderRadius=''
}
function sizeGlass(){
 if(glass.classList.contains('in-hex'))return;
 const scene=$('scene'),sw=scene.clientWidth,sh=scene.clientHeight;
 let t=mode==='path'?(zoom-1)/3.5:(zoom-2.2)/5.8;t=Math.max(0,Math.min(1,t));t=1-(1-t)*(1-t);
 const lerp=(a,b)=>a+(b-a)*t;
 const w=Math.min(lerp(mode==='path'?245:235,355),sw-28);
 const h=Math.min(lerp(Math.min(sh*.38,210),Math.min(sh*.58,390,sh-76)),sh-76);
 glass.style.width=Math.round(w)+'px';glass.style.maxHeight=Math.round(Math.max(120,h))+'px';
 glass.style.setProperty('--gs',lerp(.86,1).toFixed(3));
 glass.classList.toggle('compact',t<.5);
}
function placeGlass(){
 if(glass.hidden||glass.classList.contains('in-hex'))return;
 const scene=$('scene'),sw=scene.clientWidth,sh=scene.clientHeight,gw=glass.offsetWidth,gh=glass.offsetHeight,pad=12;
 const tools=$('tools'),bottomLimit=tools&&tools.offsetParent?Math.min(sh-pad,tools.offsetTop-8):sh-pad;
 const topLimit=Math.max(pad,$('maptitle').offsetHeight?$('maptitle').offsetTop+$('maptitle').offsetHeight+4:pad);
 let left,top;const p=activeDot&&shown[activeDot];
 if(sw<560||!p){left=(sw-gw)/2;top=bottomLimit-gh}
 else{
  const [a,b]=p,gap=22;left=a+gap;
  if(left+gw>sw-pad)left=a-gw-gap;
  if(left<pad){left=Math.max(pad,Math.min(sw-gw-pad,a-gw/2));top=b+gap;if(top+gh>bottomLimit)top=b-gh-gap}
  else top=b-gh/2
 }
 left=Math.max(pad,Math.min(sw-gw-pad,left));
 top=Math.max(topLimit,Math.min(bottomLimit-gh,top));
 glass.style.left=Math.round(left)+'px';glass.style.top=Math.round(top)+'px'
}
function placeInHex(h){
 const poly=h.poly;let minX=1e9,minY=1e9,maxX=-1e9,maxY=-1e9,cx=0,cy=0;
 for(const p of poly){minX=Math.min(minX,p[0]);minY=Math.min(minY,p[1]);maxX=Math.max(maxX,p[0]);maxY=Math.max(maxY,p[1]);cx+=p[0];cy+=p[1]}
 const bw=Math.max(1,maxX-minX),bh=Math.max(1,maxY-minY);cx/=poly.length;cy/=poly.length;
 const clip=poly.map(p=>{const dx=p[0]-cx,dy=p[1]-cy,L=Math.hypot(dx,dy)||1;return [p[0]-dx/L*1.7,p[1]-dy/L*1.7]});
 glass.style.left=minX+'px';glass.style.top=minY+'px';glass.style.width=bw+'px';glass.style.height=bh+'px';glass.style.maxHeight='none';glass.style.borderRadius='0';
 glass.style.clipPath='polygon('+clip.map(p=>((p[0]-minX)/bw*100).toFixed(2)+'% '+((p[1]-minY)/bh*100).toFixed(2)+'%').join(',')+')';
 let apEdge=1e9;
 for(let i=0;i<poly.length;i++){const a=poly[i],b=poly[(i+1)%poly.length],dx=b[0]-a[0],dy=b[1]-a[1],L=Math.hypot(dx,dy)||1;apEdge=Math.min(apEdge,Math.abs(dx*(a[1]-cy)-dy*(a[0]-cx))/L)}
 const halfW=apEdge*.66,halfH=apEdge*.82,boxL=cx-halfW,boxT=cy-halfH;
 glass.style.padding=Math.max(6,boxT-minY)+'px '+Math.max(6,maxX-(boxL+halfW*2))+'px '+Math.max(6,maxY-(boxT+halfH*2))+'px '+Math.max(6,boxL-minX)+'px';
 const tint=hexTint[h.sub]||hexTint[0];
 glass.style.background='linear-gradient(180deg, rgba(255,255,255,.62), rgba(255,255,255,.20)), rgb('+tint[0]+','+tint[1]+','+tint[2]+')';
 glass.style.fontSize=Math.max(12.5,Math.min(17,13.2*Math.max(.92,Math.min(1.28,apEdge/170)))).toFixed(2)+'px';
 const heading=glass.querySelector('h3');
 glass.classList.toggle('long-title',(heading&&heading.textContent.length>64)||false)
}
function syncHexGlass(){
 if(mode==='path')return;
 const h=focusId&&hexHits.find(x=>x.id===focusId&&x.depth>.2);
 const ready=!!(h&&h.ap>=detailNeed&&!holdNames);
 if(!ready){if(glass.classList.contains('in-hex'))closeGlass(true);return}
 const same=glassOpen()&&glass.classList.contains('in-hex')&&glass.dataset.topic===h.id;
 if(!same){
  activeDot=h.id;fillGlass(h.id);
  glass.classList.add('in-hex');glass.classList.remove('closing','compact');
  glass.hidden=false;void glass.offsetWidth;glass.classList.add('in')
 }
 placeInHex(h)
}
function openGlass(i){
 if(!D[i]||!glassAllowed())return;cancelHoverClose();clearTimeout(glassTimer);
 const wasOpen=glassOpen(),same=glass.dataset.topic===i;
 activeDot=i;
 clearHexStyle();
 if(!same||!wasOpen)fillGlass(i);
 glass.hidden=false;glass.classList.remove('closing');
 sizeGlass();placeGlass();
 if(!wasOpen||!same){glass.classList.remove('in');void glass.offsetWidth;glass.classList.add('in')}
 refresh()
}
function closeGlass(now){
 if(glass.hidden)return;activeDot=null;clearTimeout(glassTimer);cancelHoverClose();
 const done=()=>{glass.hidden=true;glass.classList.remove('closing','in');clearHexStyle();refresh()};
 if(now){done();return}
 glass.classList.remove('in');glass.classList.add('closing');glassTimer=setTimeout(done,200);refresh()
}
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&glassOpen()&&!$('panel').open){if(glass.classList.contains('in-hex'))holdNames=true;closeGlass()}});
