const cv=$('world'),ctx=cv.getContext('2d'),tau=Math.PI*2,cos=Math.cos,sin=Math.sin;
const glow=['#62f2d1','#ffb15a','#c9a6ff','#74bfff','#ffab70','#f7d275','#ff8fbc','#70def8','#c2ed88','#9ad0ff'];
let zoom=1,rot=0,tilt=0,panX=0,panY=0,drag=null,screenPts=[],frame=0,shown={},activeDot=null,glassHover=false;
let orbit=0,focusPlanet='main',planetHits=[],orbitPaused=false;
const zoomMax=()=>mode==='path'?10:24;
const pts={},anchors=[],labels=[],lines=[],satPts={};
const SATS=[
 {key:0,name:'Mathematics',color:'#62f2d1',phase:-0.95,tilt:-0.28},
 {key:1,name:'Physics',color:'#ffb15a',phase:2.05,tilt:0.30},
 {key:2,name:'Chemistry',color:'#c9a6ff',phase:3.25,tilt:-0.06}
];
const MAIN_KEYS=[3,4,5,6,7,8,9];
function spherePoint(n,total,spin){
 const pole=1-2*(n+.5)/Math.max(1,total),rr=Math.sqrt(Math.max(0,1-pole*pole)),phi=n*2.39996323+spin;
 return [rr*cos(phi),rr*sin(phi),pole]
}
groups.forEach((rows,k)=>{
 let b=button(names[k],()=>{if(k<=2)focusOn(SATS[k].name.toLowerCase());browse(k)}),dot=el('i','','dot');
 dot.style.background=glow[k];b.style.setProperty('--lit',glow[k]);b.prepend(dot);$('labels').append(b);labels.push(b);
 if(k<=2){
  rows.forEach((id,n)=>satPts[id]=spherePoint(n,rows.length,k*0.7));
  anchors.push([0,0,0]);
 }else{
  anchors.push([0,0,0]);
 }
});
const mainIdsOrdered=[];
MAIN_KEYS.forEach(k=>(groups[k]||[]).forEach(id=>mainIdsOrdered.push(id)));
mainIdsOrdered.forEach((id,n)=>{pts[id]=spherePoint(n,mainIdsOrdered.length,.35)});
MAIN_KEYS.forEach(k=>{
 const rows=groups[k]||[];
 if(!rows.length){anchors[k]=[0,1,0];return}
 const mid=pts[rows[Math.floor(rows.length/2)]];
 anchors[k]=[mid[0]*.96,mid[1]*.96,mid[2]*.96]
});
for(let i of ids)for(let j of [...(E[i]||[]).map(r=>r[0]),...(A[i]?.[0]||[])]){let a=pts[i],b=pts[j];if(a&&b&&Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2])<.52)lines.push([i,j])}
function focusOn(name){
 focusPlanet=name;zoom=name==='main'?1.15:2.35;panX=panY=0;closeGlass(true);refresh()
}
function satCenter(sat,r){
 const a=orbit+sat.phase,rad=r*1.62;
 return [rad*cos(a), r*sat.tilt+rad*0.18*sin(a), rad*sin(a)*0.55]
}
function draw(){
 const path=mode==='path',w=cv.clientWidth,h=cv.clientHeight,scale=Math.min(devicePixelRatio||1,2);
 if(!w||!h)return;
 cv.width=w*scale;cv.height=h*scale;ctx.scale(scale,scale);
 cv.dataset.zoom=zoom.toFixed(3);cv.dataset.mode=mode;cv.dataset.focus=focusPlanet;
 const x=w/2+panX,y=h*.50+panY,r=Math.min(w*.27,h*.28)*zoom,c=cos(rot),s=sin(rot),u=cos(tilt),v=sin(tilt);
 function project([a,b,z]){let l=c*z-s*a,depth=l*u+b*v,m=r/(1.075-depth*.075);return [x+(c*a+s*z)*m,y+(u*b-v*l)*m,depth]}
 function point(a,b,rad,col,alpha=1){ctx.globalAlpha=alpha;ctx.fillStyle=col;ctx.beginPath();ctx.arc(a,b,rad,0,tau);ctx.fill()}
 function haze(a,b,rad,col,alpha=1){let g=ctx.createRadialGradient(a,b,0,a,b,rad);g.addColorStop(0,col);g.addColorStop(1,col+'00');point(a,b,rad,g,alpha)}
 function line(a,b,col,opacity,weight=1){ctx.globalAlpha=opacity;ctx.strokeStyle=col;ctx.lineWidth=weight;ctx.beginPath();ctx.moveTo(...a.slice(0,2));ctx.lineTo(...b.slice(0,2));ctx.stroke()}
 for(let i=1;i<390;i++)point(w*((i*.618)%1),h*(sin(i*32)*.49+.5),.35+(i%5)*.13,'#b6e8ff',.13+i%8*.044)
 screenPts=[];shown={};planetHits=[];
 if(!path){
  // faint orbit rings
  ctx.globalAlpha=.22;ctx.strokeStyle='#7aa7c4';ctx.lineWidth=1;
  ctx.beginPath();ctx.ellipse(x,y,r*1.62,r*0.48,tilt*0.3,0,tau);ctx.stroke();
  haze(x,y,r*1.55,'#178eb1',.55);haze(x-r*.36,y-r*.3,r*1.08,'#218785',.40);
  let orb=ctx.createRadialGradient(x-.16*r,y-.22*r,0,x,y,r*.94);orb.addColorStop(0,'#133f52');orb.addColorStop(.78,'#0a2036');orb.addColorStop(.97,'#10354c');orb.addColorStop(1,'#326675');
  point(x,y,r*.935,orb);
  ctx.strokeStyle='#7fdcf3';ctx.lineWidth=.85;
  for(let f of [.943,1.04,1.069]){ctx.globalAlpha=f<1?.62:.19;ctx.beginPath();ctx.arc(x,y,r*f,0,tau);ctx.stroke()}
  for(let j=1;j<8;j++){
   let prev;
   for(let n=0;n<=80;n++){let t=n*tau/80,phi=j*Math.PI/8,p=project([sin(phi)*cos(t),sin(phi)*sin(t),cos(phi)]);if(prev)line(prev,p,'#9ad9ec',.08,.7);prev=p}
  }
  planetHits.push({name:'main',x,y,r:r*.95});
  const mainIds=ids.filter(i=>MAIN_KEYS.includes(cat(i)));
  const dotGrow=Math.min(2.1,Math.pow(Math.max(1,zoom),.3));
  let dots={};for(let i of mainIds)dots[i]=project(pts[i]);
  for(let [i,j] of lines)if(dots[i]&&dots[j])line(dots[i],dots[j],glow[cat(i)],.10*(1+dots[i][2]),.78);
  for(let i of mainIds){
   let [a,b,z]=dots[i],color=glow[cat(i)]||'#9ad0ff',size=(z+1)*.62+.42;
   shown[i]=[a,b];
   if(z>.76&&i.charCodeAt(1)%5===0)haze(a,b,6*dotGrow,color,.40);
   point(a,b,size*Math.min(1.18,r/230+.16)*dotGrow,color,z<0?.18:.42+.50*z);
   if(z>=0)screenPts.push([a,b,i])
  }
  const sats=SATS.map(sat=>{
   const [sx,sy,sz]=satCenter(sat,1);
   const p=project([sx,sy,sz]);
   return {...sat,p,depth:p[2],sr:r*(focusPlanet===sat.name.toLowerCase()?.34:.27)}
  }).sort((a,b)=>a.depth-b.depth);
  for(const sat of sats){
   const [sx,sy]=sat.p,sr=sat.sr,front=sat.depth>=-0.05;
   haze(sx,sy,sr*1.7,sat.color,front?.42:.16);
   let g=ctx.createRadialGradient(sx-sr*.28,sy-sr*.3,0,sx,sy,sr);
   g.addColorStop(0,'#1a3348');g.addColorStop(.75,'#0b1c2c');g.addColorStop(1,sat.color);
   point(sx,sy,sr,g,front?.96:.45);
   ctx.globalAlpha=front?.7:.28;ctx.strokeStyle=sat.color;ctx.lineWidth=1.2;ctx.beginPath();ctx.arc(sx,sy,sr*1.04,0,tau);ctx.stroke();
   planetHits.push({name:sat.name.toLowerCase(),x:sx,y:sy,r:sr*1.15});
   const rows=groups[sat.key]||[];
   rows.forEach(id=>{
    const local=satPts[id];if(!local)return;
    const [a,bv,zv]=local,l=c*zv-s*a,depth=l*u+bv*v,lx=c*a+s*zv,ly=u*bv-v*l;
    if(!front&&depth<0)return;
    const px=sx+lx*sr*.94, py=sy+ly*sr*.94;
    shown[id]=[px,py];
    point(px,py,Math.max(1.15,(depth+1)*.55+.7),sat.color,front?(depth<0?.34:.72+.24*Math.max(0,depth)):.22);
    if(front&&depth>=-0.05)screenPts.push([px,py,id])
   })
  }
  labels.forEach(b=>b.hidden=true);
  // satellite label pills
  sats.forEach(sat=>{
   const label=labels[sat.key];label.hidden=false;
   const [sx,sy]=sat.p;
   label.style.left=Math.max(54,Math.min(w-54,sx))+'px';
   label.style.top=Math.max(18,Math.min(h-28,sy-sat.sr-16))+'px';
   label.style.opacity=sat.depth<-.2?.62:1;
  });
  // main-planet subject labels
  MAIN_KEYS.forEach(k=>{
   const label=labels[k];if(!label)return;
   const a=anchors[k],p=project(a);
   label.hidden=w<520||zoom>2.4||p[2]<-.55;
   label.style.left=(x+(p[0]-x)*1.18)+'px';
   label.style.top=(y+(p[1]-y)*1.16)+'px';
   label.style.opacity=p[2]<0?.5:1;
  });
  $('maptitle').textContent=focusPlanet==='main'?'MAIN PLANET  ·  TAP A SATELLITE TO FOCUS':'FOCUSED  ·  '+focusPlanet.toUpperCase()
 }else{
  const order=routeIDs.length?routeIDs:[goal],live=new Set(routeIDs),nodes={},markers=new Set(selectedStart),n=order.length;
  const cols=n<6?Math.max(1,n):Math.max(4,Math.min(6,Math.ceil(Math.sqrt(n*1.15)))),rows=Math.ceil(n/cols);
  const gapX=0.46,gapY=0.52,places=[];
  order.forEach((id,j)=>{
   const row=Math.floor(j/cols),col=j%cols,len=Math.min(cols,n-row*cols),dir=row%2? -1:1;
   const a=dir*(col-(len-1)/2)*gapX,b=rows===1?0:(row-(rows-1)/2)*gapY;
   places.push([a,b,0]);
   nodes[id]=project([a,b,0])
  });
  ctx.lineCap='round';ctx.lineJoin='round';
  for(let j=1;j<n;j++){
   const a=nodes[order[j-1]],b=nodes[order[j]],sameRow=Math.floor((j-1)/cols)===Math.floor(j/cols);
   ctx.globalAlpha=.72;ctx.strokeStyle='#9fd4e6';ctx.lineWidth=1.5;ctx.beginPath();
   if(sameRow){ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1])}
   else{
    const side=places[j-1][0]>=0?1:-1,bulge=Math.max(18,Math.abs(b[1]-a[1])*.55);
    ctx.moveTo(a[0],a[1]);
    ctx.bezierCurveTo(a[0]+side*bulge,a[1],b[0]+side*bulge,b[1],b[0],b[1])
   }
   ctx.stroke()
  }
  if(highlight&&nodes[highlight])for(let [j,kind] of E[highlight]||[])if(nodes[j]&&(kind.startsWith('grade_')||['suggested','sequence_advice'].includes(kind))){
   ctx.setLineDash([3,6]);line(nodes[highlight],nodes[j],'#ffd584',.8,1.5);ctx.setLineDash([])}
  const radius=Math.max(9,Math.min(13,r*.055))*Math.min(1.35,Math.pow(Math.max(1,zoom),.18));
  for(let i of order){
   const [a,b]=nodes[i],step=routeIDs.indexOf(i)+1,isGoal=i===goal,isNext=i===routeIDs[0],done=!live.has(i)||markers.has(i),hot=highlight===i||activeDot===i;
   const q=radius*(hot?1.08:1);
   ctx.shadowBlur=0;ctx.globalAlpha=1;
   ctx.beginPath();ctx.arc(a,b,q,0,tau);
   ctx.fillStyle=isGoal?'#3a2a12':isNext?'#0f6f62':done?'#10202c':'#0b1926';
   ctx.fill();
   ctx.lineWidth=1.5;ctx.strokeStyle=isGoal?'#e2b15a':isNext?'#7dffe0':done?'#6f8b99':'#8ec9d8';
   ctx.stroke();
   if(isNext||isGoal||hot){ctx.beginPath();ctx.arc(a,b,q+3.2,0,tau);ctx.lineWidth=1.2;ctx.strokeStyle=isGoal?'#f0d7a2':hot?'#ffffff':'#b8fff0';ctx.stroke()}
   ctx.font='600 '+Math.max(10,Math.round(q*.92))+'px Arial';ctx.textAlign='center';ctx.textBaseline='middle';
   ctx.fillStyle=isNext?'#f4fffb':isGoal?'#ffe7b0':'#e7f6fb';
   ctx.fillText(done&&!isGoal?'✓':String(step||''),a,b+.4);
   screenPts.push([a,b,i]);shown[i]=[a,b]
  }
  labels.forEach(b=>b.hidden=true);
  $('maptitle').textContent=routeIDs.length?'YOUR PATH   ·   '+routeIDs.length+' REMAINING':'GOAL MARKED AS KNOWN'
 }
 if(activeDot&&shown[activeDot]&&glassOpen()){
  let [a,b]=shown[activeDot],q=(path?12:6)+3*Math.min(1.6,Math.pow(Math.max(1,zoom),.25));
  ctx.shadowBlur=0;ctx.globalAlpha=.95;ctx.strokeStyle='#ffffff';ctx.lineWidth=1.5;ctx.beginPath();ctx.arc(a,b,q+(path?4:5),0,tau);ctx.stroke();
  if(!path){ctx.globalAlpha=.55;ctx.strokeStyle='#8ff5e4';ctx.lineWidth=1.2;ctx.beginPath();ctx.arc(a,b,q+10,0,tau);ctx.stroke()}
 }
 ctx.globalAlpha=1;
 if(mode!=='path')refresh()
}
function refresh(){if(!frame)frame=requestAnimationFrame(()=>{frame=0;if(mode!=='path'&&!drag&&!orbitPaused&&!glassOpen())orbit+=0.0014;draw()})}
let hoverDot=null,hoverCloseTimer=0,lastPointer='mouse',glassPinned=false,glassOpenedAt=0,pointerCanvas=null;
const GLASS_GRACE_MS=420;
function cancelHoverClose(){clearTimeout(hoverCloseTimer);hoverCloseTimer=0}
function scheduleHoverClose(ms){cancelHoverClose();hoverCloseTimer=setTimeout(()=>{hoverCloseTimer=0;if(glassPinned||glassHover||hoverDot===activeDot)return;if(pointerCanvas&&inSafeCorridor(pointerCanvas[0],pointerCanvas[1]))return;closeGlass()},ms)}
function canvasPoint(e){const r=cv.getBoundingClientRect();return [e.clientX-r.left,e.clientY-r.top]}
function glassRectOnCanvas(){
 const cr=cv.getBoundingClientRect(),gr=glass.getBoundingClientRect();
 return {left:gr.left-cr.left,top:gr.top-cr.top,right:gr.right-cr.left,bottom:gr.bottom-cr.top}
}
function pointInTriangle(px,py,ax,ay,bx,by,cx,cy){
 const s1=(bx-ax)*(py-ay)-(by-ay)*(px-ax),s2=(cx-bx)*(py-by)-(cy-by)*(px-bx),s3=(ax-cx)*(py-cy)-(ay-cy)*(px-cx);
 return !((s1<0||s2<0||s3<0)&&(s1>0||s2>0||s3>0))
}
function inSafeCorridor(px,py){
 if(!glassOpen()||!activeDot||!shown[activeDot])return false;
 const [dx,dy]=shown[activeDot],box=glassRectOnCanvas();
 const corners=[[box.left,box.top],[box.right,box.top],[box.left,box.bottom],[box.right,box.bottom]];
 corners.sort((a,b)=>Math.hypot(a[0]-dx,a[1]-dy)-Math.hypot(b[0]-dx,b[1]-dy));
 const pad=14;
 if(px>=box.left-pad&&px<=box.right+pad&&py>=box.top-pad&&py<=box.bottom+pad)return true;
 return pointInTriangle(px,py,dx,dy,corners[0][0],corners[0][1],corners[1][0],corners[1][1])
  ||pointInTriangle(px,py,dx,dy,corners[0][0],corners[0][1],corners[2][0],corners[2][1]);
}
function glassGraceActive(){return glassOpen()&&performance.now()-glassOpenedAt<GLASS_GRACE_MS}
function holdGlassForPointer(px,py){
 return glassPinned||glassHover||inSafeCorridor(px,py)||glassGraceActive()
}
function nearest(e){let best=16,id;for(let [a,b,i] of screenPts){let d=Math.hypot(e.offsetX-a,e.offsetY-b);if(d<best){best=d;id=i}}return id}
function nearestPlanet(e){let best=null,dist=1e9;for(const p of planetHits){let d=Math.hypot(e.offsetX-p.x,e.offsetY-p.y);if(d<p.r&&d<dist){dist=d;best=p}}return best}
function clampPan(){const w=cv.clientWidth,h=cv.clientHeight,lx=w*(.12+.5*Math.max(0,zoom-.6)),ly=h*(.12+.5*Math.max(0,zoom-.6));panX=Math.max(-lx,Math.min(lx,panX));panY=Math.max(-ly,Math.min(ly,panY))}
function zoomAt(next,px,py){
 const w=cv.clientWidth,h=cv.clientHeight;next=Math.max(.68,Math.min(zoomMax(),next));
 if(px==null){px=w/2;py=h*.485}
 const k=next/zoom;panX=(px-w/2)-(px-w/2-panX)*k;panY=(py-h*.485)-(py-h*.485-panY)*k;zoom=next;
 if(zoom<=1.001&&mode!=='path'){panX*=.5;panY*=.5}
 clampPan();refresh();
 if(glassOpen()&&!glassAllowed())closeGlass();else if(!glass.hidden){sizeGlass();placeGlass()}
}
function zoomBy(s){zoomAt(zoom*s)}
function resetView(){zoom=1;rot=tilt=panX=panY=0;focusPlanet='main';closeGlass();refresh()}
cv.onpointerenter=()=>{orbitPaused=true};cv.onpointerleave=e=>{orbitPaused=false;cv.style.cursor='';hoverDot=null;if(e.pointerType!=='touch'&&glassOpen()&&!glassPinned)scheduleHoverClose(GLASS_GRACE_MS)};
cv.onpointerdown=e=>{lastPointer=e.pointerType;orbitPaused=true;cancelHoverClose();if(e.button!==0&&e.pointerType==='mouse')return;cv.setPointerCapture(e.pointerId);drag=[e.clientX,e.clientY,rot,tilt,panX,panY]};
cv.onpointermove=e=>{if(drag){let dx=e.clientX-drag[0],dy=e.clientY-drag[1];if(Math.hypot(dx,dy)>=5&&glassOpen()&&!glassPinned)closeGlass(true);hoverDot=null;
 if(mode==='path'&&zoom>1.2){panX=drag[4]+dx;panY=drag[5]+dy;clampPan()}
 else{const k=.007/Math.max(1,zoom*.7);rot=drag[2]+dx*k;tilt=drag[3]-dy*k;if(mode==='path'){rot=Math.max(-.58,Math.min(.58,rot));tilt=Math.max(-.52,Math.min(.52,tilt))}}
 refresh();placeGlass();return}
 const [px,py]=canvasPoint(e);pointerCanvas=[px,py];
 let i=nearest(e);cv.style.cursor=i||nearestPlanet(e)?'pointer':'';
 if(e.pointerType==='touch')return;
 if(glassPinned){cancelHoverClose();return}
 if(glassOpen()&&holdGlassForPointer(px,py)&&i!==activeDot){
  hoverDot=activeDot;cancelHoverClose();return
 }
 if(i){hoverDot=i;cancelHoverClose();if(!glassOpen()||activeDot!==i)openGlass(i)}
 else{hoverDot=null;if(glassOpen())scheduleHoverClose(inSafeCorridor(px,py)||glassGraceActive()?GLASS_GRACE_MS:180)}
};
cv.onpointercancel=()=>{drag=null;orbitPaused=false};
cv.onpointerup=e=>{if(drag&&Math.hypot(e.clientX-drag[0],e.clientY-drag[1])<5){let i=nearest(e);if(i){cancelHoverClose();glassPinned=true;openGlass(i)}else if(glassPinned&&glassOpen()&&inSafeCorridor(...canvasPoint(e))){cancelHoverClose()}else{let p=nearestPlanet(e);glassPinned=false;if(p)focusOn(p.name);else closeGlass(true)}}drag=null};
cv.addEventListener('wheel',e=>{e.preventDefault();
 let d=e.deltaY*(e.deltaMode===1?16:e.deltaMode===2?cv.clientHeight:1);d=Math.max(-240,Math.min(240,d));
 zoomAt(zoom*Math.exp(-d*(e.ctrlKey?.01:.0022)),e.offsetX,e.offsetY)},{passive:false});
$('plus').onclick=()=>zoomBy(1.23);$('minus').onclick=()=>zoomBy(.82);$('reset').onclick=resetView;window.addEventListener('resize',()=>{refresh();placeGlass()});

const glass=el('div','','glass');glass.id='glass';glass.hidden=true;glass.setAttribute('role','dialog');glass.setAttribute('aria-labelledby','glassTitle');
const glassHead=el('div','','glass-head'),glassMeta=el('div','','glass-meta'),glassClose=button('×',()=>{closeGlass();cv.focus?.()},'glass-close');
glassClose.setAttribute('aria-label','Close topic card');glassHead.append(glassMeta,glassClose);
const glassBody=el('div','','glass-body');glassBody.tabIndex=0;
const glassFoot=el('div','','glass-foot');glass.append(glassHead,glassBody,glassFoot);$('scene').append(glass);
let glassTimer=0;
function glassOpen(){return !glass.hidden&&!glass.classList.contains('closing')}
glass.addEventListener('pointerenter',e=>{if(e.pointerType==='touch')return;glassHover=true;cancelHoverClose()});
glass.addEventListener('pointerleave',e=>{glassHover=false;if(e.pointerType!=='touch'&&glassOpen()&&!glassPinned)scheduleHoverClose(GLASS_GRACE_MS)});
glassClose.addEventListener('click',()=>{glassHover=false;glassPinned=false;cancelHoverClose()});
for(const t of ['wheel','pointerdown','pointermove','pointerup','touchstart','touchmove','dblclick'])glass.addEventListener(t,e=>e.stopPropagation(),{passive:true});
const plainOf=s=>decodeEntities(String(s||'').replace(/<[^<>]*>/g,' ')).replace(/\s+/g,' ').trim();
function elaborations(i){return (T[i]||[]).filter(r=>plainOf(r[2]).length>0)}
function exampleBlock(t,label){let v=el('div','','glass-example');if(label)v.append(el('small',label));v.append(richText(t));return v}
function fillGlass(i){
 glass.dataset.topic=i;glassMeta.replaceChildren();
 const m=el('small',D[i][1]+'  ·  '+D[i][2],'glass-subject');m.style.color=glow[cat(i)]||'#9ad0ff';glassMeta.append(m);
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
   const toggle=button('Show more examples ('+rest.length+')',()=>{more.hidden=!more.hidden;toggle.textContent=more.hidden?'Show more examples ('+rest.length+')':'Hide extra examples';toggle.setAttribute('aria-expanded',String(!more.hidden));placeGlass()},'glass-pill');
   toggle.setAttribute('aria-expanded','false');ex.append(toggle,more)
  }
  body.push(ex)
 }
 glassBody.replaceChildren(...body);glassBody.scrollTop=0;
 glassFoot.replaceChildren();
 if(i!==goal||mode!=='path')glassFoot.append(button('Make this my goal →',()=>{closeGlass(true);choose(i)},'glass-goal'));
 glassFoot.hidden=!glassFoot.children.length
}
function glassAllowed(){return mode==='path'||zoom>=1.7}
function sizeGlass(){
 const scene=$('scene'),sw=scene.clientWidth,sh=scene.clientHeight;
 let t=mode==='path'?(zoom-1)/3.5:(zoom-1.7)/5.8;t=Math.max(0,Math.min(1,t));t=1-(1-t)*(1-t);
 const lerp=(a,b)=>a+(b-a)*t;
 const w=Math.min(lerp(mode==='path'?245:235,355),sw-28);
 const h=Math.min(lerp(Math.min(sh*.38,210),Math.min(sh*.58,390,sh-76)),sh-76);
 glass.style.width=Math.round(w)+'px';glass.style.maxHeight=Math.round(Math.max(120,h))+'px';
 glass.style.setProperty('--gs',lerp(.86,1).toFixed(3));
 glass.classList.toggle('compact',t<.5);
}
function placeGlass(){
 if(glass.hidden)return;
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
function openGlass(i){
 if(!D[i]||!glassAllowed())return;cancelHoverClose();clearTimeout(glassTimer);
 const wasOpen=glassOpen(),same=glass.dataset.topic===i;
 if(!same||!wasOpen)glassOpenedAt=performance.now();
 activeDot=i;
 if(!same||!wasOpen)fillGlass(i);
 glass.hidden=false;glass.classList.remove('closing');
 sizeGlass();placeGlass();
 if(!wasOpen||!same){glass.classList.remove('in');void glass.offsetWidth;glass.classList.add('in')}
 refresh()
}
function closeGlass(now){
 if(glass.hidden)return;activeDot=null;glassPinned=false;glassHover=false;clearTimeout(glassTimer);cancelHoverClose();
 const done=()=>{glass.hidden=true;glass.classList.remove('closing','in');refresh()};
 if(now){done();return}
 glass.classList.remove('in');glass.classList.add('closing');glassTimer=setTimeout(done,200);refresh()
}
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&glassOpen()&&!$('panel').open){glassPinned=false;closeGlass()}});
refresh();
