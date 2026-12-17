const cv=$('world'),ctx=cv.getContext('2d'),tau=Math.PI*2,cos=Math.cos,sin=Math.sin,glow=['#62f2d1','#74bfff','#ffab70','#c6a1ff','#f7d275','#ff8fbc','#70def8','#c2ed88'];
let zoom=1,rot=0,tilt=0,drag=null,screenPts=[],frame=0;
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
 const x=w/2,y=h*.485,r=Math.min(w*.382,h*.374)*zoom,c=cos(rot),s=sin(rot),u=cos(tilt),v=sin(tilt);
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
 screenPts=[];
 for(let i of ids){
 let [a,b,z]=dots[i],color=glow[cat(i)],size=(z+1)*.66+.47;
 if(!path&&z>.76&&i.charCodeAt(1)%5===0)haze(a,b,7,color,.46);
 point(a,b,size*Math.min(1.22,r/230+.16),color,(path?.23:1)*(z<0?.19:.44+.52*z));
 if(!path&&z>=0)screenPts.push([a,b,i])
 }
 let boxes=[];
 labels.forEach(b=>b.hidden=true);
 if(!path){
 anchors.map((a,k)=>[...project(a),k]).sort((a,b)=>b[2]-a[2]).forEach(([a,b,z,k])=>{
 let label=labels[k];label.hidden=false;let width=label.offsetWidth,hgt=label.offsetHeight,xx=Math.max(width/2+3,Math.min(w-width/2-(h<330?37:3),x+(a-x)*(h<330?1.34:1.19)+(h<330?Math.sign(a-x)*32:0))),yy=Math.max(w<500?14:36,Math.min(h-(w<500?14:62),y+(b-y)*1.18));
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
  let compact=r/cols<17,radius=compact?Math.max(1.8,r*.30/cols):Math.max(5,Math.min(14,r*.47/cols));
 for(let i of order){
 let [a,b,z]=nodes[i],on=live.has(i),hot=highlight===i,col=i===goal?'#ffd584':on?'#6cf8e1':markers.has(i)?'#add2ed':'#7891a6',q=radius*(hot?1.32:1);
 if(on&&(!compact||hot||i===goal))haze(a,b,q*2.8,col,hot?.96:.65);
 if(i===routeIDs[0]){ctx.globalAlpha=.82;ctx.strokeStyle=col;ctx.beginPath();ctx.arc(a,b,q+7,0,tau);ctx.stroke()}point(a,b,q+(compact?.45:2),col);point(a,b,q,on?col:'#102e43');
 ctx.font='bold '+Math.max(9,q)+'px Arial';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillStyle=on?'#082037':'#dcf6ff';if(!compact)ctx.fillText(on?routeIDs.indexOf(i)+1:'–',a,b);
 screenPts.push([a,b,i])
 }
 $('maptitle').textContent=routeIDs.length?'YOUR PATH   ·   '+routeIDs.length+' REMAINING':'GOAL MARKED AS KNOWN'
 }
 ctx.globalAlpha=1
}
function refresh(){if(!frame)frame=requestAnimationFrame(()=>{frame=0;draw()})}
let tip=el('div','','tip');$('scene').append(tip);tip.hidden=true;
function nearest(e){let best=16,id;for(let [a,b,i] of screenPts){let d=Math.hypot(e.offsetX-a,e.offsetY-b);if(d<best){best=d;id=i}}return id}
cv.onpointerdown=e=>{tip.hidden=true;cv.setPointerCapture(e.pointerId);drag=[e.clientX,e.clientY,rot,tilt]};
cv.onpointermove=e=>{tip.hidden=true;if(drag){rot=drag[2]+(e.clientX-drag[0])*.007;tilt=drag[3]-(e.clientY-drag[1])*.007;if(mode==='path'){rot=Math.max(-.58,Math.min(.58,rot));tilt=Math.max(-.52,Math.min(.52,tilt))}refresh();return}
 let i=nearest(e);if(i&&e.pointerType!=='touch'){tip.replaceChildren(meta(i),el('div',D[i][0]));tip.hidden=false;tip.style.left=Math.max(0,Math.min(cv.clientWidth-245,e.offsetX-120))+'px';tip.style.top=Math.max(0,e.offsetY-115)+'px'}};
cv.onmouseleave=()=>tip.hidden=true;cv.onpointercancel=()=>drag=null;
cv.onpointerup=e=>{if(drag&&Math.hypot(e.clientX-drag[0],e.clientY-drag[1])<5){let i=nearest(e);if(i){if(mode==='home')choose(i);else inspect(i)}}drag=null};
function zoomBy(s){zoom=Math.max(.68,Math.min(mode==='path'?1.16:3,zoom*s));refresh()}
$('plus').onclick=()=>zoomBy(1.23);$('minus').onclick=()=>zoomBy(.82);$('reset').onclick=()=>{zoom=1;rot=tilt=0;refresh()};window.addEventListener('resize',refresh);
