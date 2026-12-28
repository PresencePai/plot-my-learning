const $=id=>document.getElementById(id),el=(tag,t='',c='')=>{let e=document.createElement(tag);if(typeof t==='string'&&t.includes('\\('))mathText(t,e);else e.textContent=t;e.className=c;return e},button=(name,fn,c='')=>{let b=el('button',name,c);b.type='button';b.onclick=fn;return b};
let saved={};try{saved=JSON.parse(localStorage.pml60||'{}')||{}}catch{}
let goal=Object.hasOwn(D,saved.goal)?saved.goal:null,full=!!saved.full,active=-1,mode='home';
function save(){try{localStorage.pml60=JSON.stringify({goal,full})}catch{}}
function heading(i){let t=el('h2',D[i][0],D[i][0].length>44?'long':'');return t}
function meta(i){let t=el('small',D[i][1]+'  ·  '+D[i][2]);t.style.color=colors[cat(i)];return t}
function panel(...nodes){$('inside').replaceChildren(...nodes);if(!$('panel').open)$('panel').showModal();$('panel').scrollTop=0}
$('close').onclick=()=>$('panel').close();
const norm=s=>s.toLowerCase().replaceAll('’',"'").replaceAll('–','-').trim();
const index=ids.map(i=>[i,norm(D[i].join(' ')),norm((T[i]||[]).map(r=>r[2]).join('\n'))]);
// Show elaboration text safely: only a fixed set of formatting tags is turned into elements (built with the DOM, never innerHTML);
// every other "<...>" (for example the placeholder "<some goal>") stays visible as plain text. Stored data is unchanged.
const richTag=/<(\/?)(p|em|strong|i|u|bdi|rtl|br)\b[^<>]*>|<(bdi)(?=[^\x00-\x7f])/gi;
const entities={'&nbsp;':'\u00a0','&amp;':'&','&lt;':'<','&gt;':'>','&quot;':'"','&#39;':'\'','&apos;':'\''};
function decodeEntities(s){return s.replace(/&#(\d+);|&#x([0-9a-f]+);|&[a-z]+;/gi,(m,d,h)=>{let n=d?+d:h?parseInt(h,16):0;if(n)return n>0&&n<=0x10ffff?String.fromCodePoint(n):m;return entities[m.toLowerCase()]??m})}
function richText(s){
 const box=document.createElement('div');box.className='rich';const stack=[box];let block=null;
 const top=()=>stack[stack.length-1];
 function target(){if(stack.length>1)return top();if(!block){block=document.createElement('p');box.append(block)}return block}
 function addText(x){x=decodeEntities(x);if(!x)return;let e=target();if(x.includes('\\('))mathText(x,e);else e.append(x)}
 let pos=0;
 for(const m of s.matchAll(richTag)){
  addText(s.slice(pos,m.index));pos=m.index+m[0].length;
  const name=(m[2]||m[3]).toLowerCase(),close=m[1]==='/';
  if(name==='br'){target().append(document.createElement('br'));continue}
  if(name==='p'){
   if(close){while(stack.length>1){let e=stack.pop();if(e.localName==='p'||e.classList.contains('auslan'))break}block=null}
   else{block=null;let gloss=/class="?ausltrans/i.test(m[0])&&!/newline/i.test(m[0]);
    let e=document.createElement(gloss?'span':'p');if(gloss)e.className='auslan';else if(/ausltrans-newline/i.test(m[0]))e.className='auslan-line';
    box.append(e);stack.length=1;stack.push(e)}
   continue
  }
  if(close){for(let k=stack.length-1;k>0;k--)if(stack[k].localName===name||(name==='rtl'&&stack[k].dataset.rtl)){stack.length=k;break}continue}
  let e=document.createElement(name==='rtl'?'span':name);
  if(name==='rtl'){e.dir='rtl';e.dataset.rtl='1'}
  target().append(e);stack.push(e)
 }
 addText(s.slice(pos));
 return box
}
function inspect(i,term=''){
 let a=el('div');a.append(meta(i),heading(i));if(i!==goal||mode!=='path')a.append(button('Make this my goal →',()=>choose(i),'primary'));
 let last='',prev='';
 for(let [r,h,t,n,j] of T[i]||[]){
 if(last!==r&&r!=='example'){a.append(el('h3',r==='Elaboration'?'Elaborations':r));last=r}
 if(h&&prev!==h)a.append(el('b',h));prev=h;
 let v=el('div','',r==='example'?'example':'');if(r==='example')v.append(el('small','Example'));
 v.append(richText(t));
 if(term&&norm(t).includes(term))v.classList.add('match');a.append(v)
 }
 panel(a);a.querySelector('.match')?.scrollIntoView({block:'center'})
}
// Feedback goes to this address through the user's own email app (mailto:). Change it here only.
const FEEDBACK_EMAIL='wzsgrant-asncta+feedback@mail.grokbot.com';
const APP_VERSION='Plot My Learning 6.8 Public Edition';
const MAILTO_LIMIT=1800;
function feedback(){
 let f=el('form'),rating=el('select'),note=el('textarea'),msg=el('p','','muted'),submit=el('button','Send feedback','primary'),extra=el('div');
 const topic=mode==='path'&&goal?goal:null;
 for(let x of ['Helpful','Confusing','Missing a step'])rating.append(new Option(x,x));rating.setAttribute('aria-label','Experience');note.maxLength=800;note.placeholder='What worked? What should we change?';note.setAttribute('aria-label','Your feedback');
 f.append(el('h3','Help improve Plot My Learning'),el('p','Send feedback opens an email to '+FEEDBACK_EMAIL+' in your email app. Nothing is sent until you press Send there. Leave out names and contact details.'),rating,note,submit,msg,extra);
 f.onsubmit=e=>{
  e.preventDefault();
  const name=i=>D[i][3]+' \u2013 '+title(i),gradeText=level.options[level.selectedIndex]?.textContent||'Not sure yet';
  const head=['Rating: '+rating.value,'Topic: '+(topic?name(topic)+' (ID '+topic+')':'No topic selected')];
  if(topic)head.push('Goal: '+name(goal),'Path shown: '+routeIDs.map(i=>D[i][3]).join(' > '));
  head.push('Grade selected: '+gradeText,'App: '+APP_VERSION);
  const subject=('[Plot My Learning feedback] '+rating.value+' \u2013 '+(topic?title(topic):'General')).slice(0,150);
  const make=(n,cutPath)=>{let h=head.slice();if(cutPath&&topic)h[3]='Path shown: '+routeIDs.length+' steps';let text=n<note.value.length?note.value.slice(0,n)+' [...]':note.value;return {text:h.join('\n')+'\n\nNote:\n'+text,href:'mailto:'+FEEDBACK_EMAIL+'?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(h.join('\n')+'\n\nNote:\n'+text)}};
  let n=note.value.length,cutPath=false,m=make(n,cutPath);
  while(m.href.length>MAILTO_LIMIT&&n>0){n=Math.max(0,n-50);m=make(n,cutPath)}
  if(m.href.length>MAILTO_LIMIT){cutPath=true;m=make(n,cutPath)}
  const full=make(note.value.length,false).text+'\n\nSend to: '+FEEDBACK_EMAIL;
  msg.replaceChildren();let open=el('a','Open email again');open.href=m.href;msg.append('Your email app should open with the feedback filled in. If it did not, ',open,'.');
  extra.replaceChildren(el('p','No email app? Copy the feedback and send it to '+FEEDBACK_EMAIL+'.','muted'));
  const copy=button('Copy feedback',async()=>{try{await navigator.clipboard.writeText(full);copy.textContent='Copied'}catch{box.value=full;box.hidden=false;box.select();copy.textContent='Copy the selected text'}},'pill');
  const box=el('textarea');box.readOnly=true;box.hidden=true;box.setAttribute('aria-label','Feedback text');
  extra.append(copy,box);
  location.href=m.href
 };
 panel(f)
}
$('feedback').onclick=feedback;
$('about').onclick=()=>{
 const box=el('div');
 box.append(el('h3','About this curriculum'),el('p','Explore '+ids.length.toLocaleString('en')+' topics from the Australian Curriculum, Version 9.0, Foundation to Year 10. Suggested paths use topic relationships and school levels. They are estimates, not official course requirements, and they do not replace a teacher’s judgement.'),el('p','Each hexagon on the globe is one topic. Colours show subjects. On a learning path, dots and lines show the suggested steps.'));
 const credits=el('details');credits.append(el('summary','Sources & copyright'));
 for(const [label,url,note] of [
  ['ACARA · Copyright and terms of use','https://www.australiancurriculum.edu.au/copyright-and-terms-of-use/','© Australian Curriculum, Assessment and Reporting Authority (ACARA) 2010 to present, unless otherwise indicated. This material was downloaded from the Australian Curriculum website (accessed 17 December 2026) and was modified (topics are shown with suggested links, short display titles and learning paths). The material is licensed under CC BY 4.0. Version updates are tracked in the ‘Curriculum version history’ section on the ‘About the Australian Curriculum’ page of the Australian Curriculum website.'],
  ['CC BY 4.0 licence','https://creativecommons.org/licenses/by/4.0/','ACARA does not endorse any product that uses the Australian Curriculum or make any representations as to the quality of such products. This tool is not affiliated with ACARA and does not have the sponsorship or approval of ACARA. Suggested links and paths are by Plot My Learning, not ACARA.']
 ]){let a=el('a',label);a.href=url;a.target='_blank';a.rel='noopener';credits.append(el('p',note),a)}
 box.append(credits);panel(box)
};
