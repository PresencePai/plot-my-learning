const cv=$('world'),ctx=cv.getContext('2d'),tau=Math.PI*2,cos=Math.cos,sin=Math.sin,glow=['#62f2d1','#74bfff','#ffab70','#c6a1ff','#f7d275','#ff8fbc','#70def8','#c2ed88'];
let zoom=1,rot=0,tilt=0,panX=0,panY=0,drag=null,screenPts=[],frame=0,shown={},activeDot=null,glassHover=false;
const zoomMax=()=>mode==='path'?10:24;
const pts={},anchors=[],labels=[],lines=[],spiral=2.39996323;
groups.forEach((rows,k)=>{
 let t=k*tau/8-1.96,v=k%2?.82:-.24;
 anchors.push([cos(t)*.94,sin(t)*.94,v*.55]);
 let b=button(names[k],()=>browse(k)),dot=el('i','','dot');dot.style.background=glow[k];b.style.setProperty('--lit',glow[k]);b.prepend(dot);$('labels').append(b);labels.push(b);
 rows.forEach((id,n)=>{
 let z=1-2*(n+.5)/rows.length,rr=Math.sqrt(1-z*z),phi=t+((n*.618034)%1-.5)*.77+.4*z;
 pts[id]=[rr*cos(phi),rr*sin(phi),z]
 })
});
for(let i of ids)for(let j of [...(E[i]||[]).map(r=>r[0]),...(A[i]?.[0]||[])]){let a=pts[i],b=pts[j];if(Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2])<.52)lines.push([i,j])}
function draw(){
 
 const path=mode==='path',w=cv.clientWidth,h=cv.clientHeight,scale=Math.min(devicePixelRatio||1,2);
 if(!w||!h)return;
 cv.width=w*scale;cv.height=h*scale;ctx.scale(scale,scale);
 cv.dataset.zoom=zoom.toFixed(3);cv.dataset.mode=mode;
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
 let boxes=[];
 labels.forEach(b=>b.hidden=true);
 if(!path){
 anchors.map((a,k)=>[...project(a),k]).sort((a,b)=>b[2]-a[2]).forEach(([a,b,z,k])=>{
 let label=labels[k];label.hidden=false;if(zoom>2.2){label.hidden=true;return}let width=label.offsetWidth,hgt=label.offsetHeight,xx=Math.max(width/2+3,Math.min(w-width/2-(h<330?37:3),x+(a-x)*(h<330?1.34:1.19)+(h<330?Math.sign(a-x)*32:0))),yy=Math.max(w<500?14:36,Math.min(h-(w<500?14:62),y+(b-y)*1.18));
 if(h<330&&z>-.79){for(let shift of [0,-24,24,-48,48]){let y0=yy+shift;if(y0>10&&y0<h-10&&!boxes.some(([cx,cy,ww])=>Math.abs(cx-xx)<(ww+width)/2+4&&Math.abs(cy-y0)<hgt+3)){yy=y0;break}}}if(z<-.79||boxes.some(([cx,cy,ww])=>Math.abs(cx-xx)<(ww+width)/2+5&&Math.abs(cy-yy)<hgt+3)){label.hidden=true;return}
 boxes.push([xx,yy,width]);label.style.left=xx+'px';label.style.top=yy+'px';label.style.opacity=z<-.35?.56:1;
 line([a,b],[xx,yy],glow[k],.8);haze(a,b,12,glow[k]);point(a,b,3.3,'white')
 })
 $('maptitle').textContent='TAP A SUBJECT TO EXPLORE'
 }else{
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
// The old white hover tooltip is removed; hovering a dot opens the glass card instead.
let hoverDot=null,hoverCloseTimer=0,lastPointer='mouse';
function cancelHoverClose(){clearTimeout(hoverCloseTimer);hoverCloseTimer=0}
function scheduleHoverClose(ms){cancelHoverClose();hoverCloseTimer=setTimeout(()=>{hoverCloseTimer=0;if(!glassHover&&hoverDot!==activeDot)closeGlass()},ms)}
function nearest(e){let best=16,id;for(let [a,b,i] of screenPts){let d=Math.hypot(e.offsetX-a,e.offsetY-b);if(d<best){best=d;id=i}}return id}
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
function resetView(){zoom=1;rot=tilt=panX=panY=0;closeGlass();refresh()}
cv.onpointerdown=e=>{lastPointer=e.pointerType;cancelHoverClose();if(e.button!==0&&e.pointerType==='mouse')return;cv.setPointerCapture(e.pointerId);drag=[e.clientX,e.clientY,rot,tilt,panX,panY]};
cv.onpointermove=e=>{if(drag){let dx=e.clientX-drag[0],dy=e.clientY-drag[1];if(Math.hypot(dx,dy)>=5&&glassOpen())closeGlass(true);hoverDot=null;
 if(mode==='path'&&zoom>1.2){panX=drag[4]+dx;panY=drag[5]+dy;clampPan()}
 else{const k=.007/Math.max(1,zoom*.7);rot=drag[2]+dx*k;tilt=drag[3]-dy*k;if(mode==='path'){rot=Math.max(-.58,Math.min(.58,rot));tilt=Math.max(-.52,Math.min(.52,tilt))}}
 refresh();placeGlass();return}
 let i=nearest(e);cv.style.cursor=i?'pointer':'';
 if(e.pointerType==='touch')return;
 if(i){hoverDot=i;cancelHoverClose();if(!glassOpen()||activeDot!==i)openGlass(i)}
 else{hoverDot=null;if(glassOpen())scheduleHoverClose(300)}
};
cv.onpointerleave=e=>{cv.style.cursor='';hoverDot=null;if(e.pointerType!=='touch'&&glassOpen())scheduleHoverClose(300)};cv.onpointercancel=()=>drag=null;
cv.onpointerup=e=>{if(drag&&Math.hypot(e.clientX-drag[0],e.clientY-drag[1])<5){let i=nearest(e);if(i){cancelHoverClose();openGlass(i)}else closeGlass(true)}drag=null};
cv.addEventListener('wheel',e=>{e.preventDefault();
 let d=e.deltaY*(e.deltaMode===1?16:e.deltaMode===2?cv.clientHeight:1);d=Math.max(-240,Math.min(240,d));
 zoomAt(zoom*Math.exp(-d*(e.ctrlKey?.01:.0022)),e.offsetX,e.offsetY)},{passive:false});
$('plus').onclick=()=>zoomBy(1.23);$('minus').onclick=()=>zoomBy(.82);$('reset').onclick=resetView;window.addEventListener('resize',()=>{refresh();placeGlass()});

// ---- Frosted-glass topic card (opens when a dot is hovered with a mouse, or tapped on touch screens on the 3D globe or the learning path) ----
const glass=el('div','','glass');glass.id='glass';glass.hidden=true;glass.setAttribute('role','dialog');glass.setAttribute('aria-labelledby','glassTitle');
const glassHead=el('div','','glass-head'),glassMeta=el('div','','glass-meta'),glassClose=button('×',()=>{closeGlass();cv.focus?.()},'glass-close');
glassClose.setAttribute('aria-label','Close topic card');glassHead.append(glassMeta,glassClose);
const glassBody=el('div','','glass-body');glassBody.tabIndex=0;
const glassFoot=el('div','','glass-foot');glass.append(glassHead,glassBody,glassFoot);$('scene').append(glass);
let glassTimer=0;
function glassOpen(){return !glass.hidden&&!glass.classList.contains('closing')}
glass.addEventListener('pointerenter',e=>{if(e.pointerType==='touch')return;glassHover=true;cancelHoverClose()});
glass.addEventListener('pointerleave',e=>{glassHover=false;if(e.pointerType!=='touch'&&glassOpen())scheduleHoverClose(240)});
glassClose.addEventListener('click',()=>{glassHover=false;cancelHoverClose()});
// Keep wheel, touch and drag gestures inside the card: they scroll the card and never reach the map.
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
function glassAllowed(){return mode==='path'||zoom>=2.2}
function sizeGlass(){
 const scene=$('scene'),sw=scene.clientWidth,sh=scene.clientHeight;
 let t=mode==='path'?(zoom-1)/3.5:(zoom-2.2)/5.8;t=Math.max(0,Math.min(1,t));t=1-(1-t)*(1-t);
 const lerp=(a,b)=>a+(b-a)*t,narrow=sw<560;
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
 activeDot=i;
 if(!same||!wasOpen)fillGlass(i);
 glass.hidden=false;glass.classList.remove('closing');
 sizeGlass();placeGlass();
 if(!wasOpen||!same){glass.classList.remove('in');void glass.offsetWidth;glass.classList.add('in')}
 refresh()
}
function closeGlass(now){
 if(glass.hidden)return;activeDot=null;clearTimeout(glassTimer);cancelHoverClose();
 const done=()=>{glass.hidden=true;glass.classList.remove('closing','in');refresh()};
 if(now){done();return}
 glass.classList.remove('in');glass.classList.add('closing');glassTimer=setTimeout(done,200);refresh()
}
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&glassOpen()&&!$('panel').open)closeGlass()});
