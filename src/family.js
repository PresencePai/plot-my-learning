const level=$('level'),q=$('q'),hits=$('hits'),out=$('result'),flow=$('flow');
const short={'AC9S2I03':'Making and recording observations','AC9S3U03':'How heat moves between objects','AC9S4U04':'Choosing materials by their properties','AC9S6U03':'Electrical circuits and energy transfer','AC9M3N02':'Unit fractions','AC9M4N03':'Equivalent fractions','AC9M5N05':'Fractions with related denominators','AC9M6N05':'Adding and subtracting fractions','AC9S7U04':'Balanced and unbalanced forces','AC9M7A01':'Using variables in formulas','AC9M7A02':'Writing algebraic expressions','AC9M7A03':'Solving equations with one unknown','AC9S10U05':'Newton’s laws of motion','AC9M8M06':'Pythagoras’ theorem','AC9M10M03':'Right triangles and trigonometry'};
Object.assign(short,{'AC9E3LE05':'Writing imaginative stories','AC9E4LE05':'Developing characters, settings and storylines','AC9S4U02':'The water cycle','AC9S9U03':'Photosynthesis and the carbon cycle','AC9S6U02':'Earth and the solar system','AC9M2N05':'Multiplication and division','AC9M5N04':'Understanding percentages'});
const title=i=>short[D[i][3]]||D[i][0],ref=c=>ids.find(i=>D[i][3].split(' ').includes(c)),starter=[['Fractions','AC9M6N05'],['Newton’s laws','AC9S10U05'],['Water cycle','AC9S4U02']];
let previous=goal,firstHit=null,chosenText='',currentTerm='',searching=false,subject=-1;
goal=null;full=true;
for(let y=1;y<=10;y++)level.append(new Option('Grade / Year '+y,y));
function savePrefs(){try{localStorage.pml62=JSON.stringify({grade:level.value})}catch{}}
try{level.value=JSON.parse(localStorage.pml62||'{}').grade||''}catch{}
startValue=level.value;
function wipe(){q.placeholder='Try fractions, gravity or the water cycle';hits.hidden=true;hits.replaceChildren();out.hidden=false;firstHit=null;searching=false;subject=-1;flow.scrollTop=0}
function setURL(){if(!offline)history.replaceState(null,'',location.pathname+(goal?'#topic-'+goal:''))}
function choose(i,term=''){
 if(!D[i])return;
 wipe();$('panel').close();q.blur();goal=previous=i;mode='path';currentTerm=term;chosenText=mathText(title(i));q.value=chosenText;q.scrollLeft=0;rot=tilt=panX=panY=0;zoom=1;typeof closeGlass==="function"&&closeGlass(true);setURL();save();render()
}
function home(){
 wipe();goal=null;mode='home';q.value=chosenText='';setURL();rot=tilt=panX=panY=0;zoom=1;typeof closeGlass==="function"&&closeGlass(true);render()
}
function browse(k){subject=k;q.value='';q.placeholder='Search '+names[k].toLowerCase();search()}
// SEARCH_MODULE
function search(){
 const query=norm(q.value);
 if(!query&&subject<0){home();return}
 if(mode==='path'){mode='home';rot=tilt=panX=panY=0;zoom=1;typeof closeGlass==="function"&&closeGlass(true);draw()}searching=true;$('pathBar').hidden=true;hits.hidden=false;out.hidden=true;$('quick').hidden=true;hits.replaceChildren();flow.scrollTop=0;
 const {picks,suggested}=ranked(query,subject,level.value===''?null:+level.value);
 const top=el('div','','line');top.append(el('b',subject>=0?names[subject]:'Choose a topic'),button('Cancel',cancelSearch,'link'));hits.append(top);
 if(suggested)hits.append(el('small','Showing results for “'+suggested+'”'));
 if(!picks.length)hits.append(el('p',subject>=0?'No match in this subject. Cancel to search all subjects.':'Try a topic like “adding fractions” or “solar system”.'));
 firstHit=picks[0];let n=0;
 function add(){for(let [i,,inBody] of picks.slice(n,n+4)){
 let b=button('',()=>choose(i,inBody?query:''),'item');b.append(meta(i),el('span',title(i)));if(inBody)b.append(el('small','Mentioned in the topic notes'));hits.append(b)}
 n+=4;if(n<picks.length){let more=button('Show more',()=>{more.remove();add()},'link');hits.append(more)}}
 add()
}
function cancelSearch(){wipe();mode=goal?'path':'home';q.value=chosenText;q.blur();render()}
q.oninput=()=>{search()};q.onclick=()=>{if(goal&&q.value===chosenText)q.select()};
q.onkeydown=e=>{if(e.key==='Escape')cancelSearch()};
$('search').onsubmit=e=>{e.preventDefault();if(searching&&firstHit)choose(firstHit[0],firstHit[2]?norm(q.value):'');else if(!q.value)q.focus();else if(!goal||q.value!==chosenText)search();else q.select()};
level.onchange=()=>{startKind='grade';startValue=level.value;savePrefs();if(searching)search();else render()};

function render(){
 const bar=$('pathBar');bar.replaceChildren();bar.hidden=!goal;
 highlight=null;out.replaceChildren();flow.scrollTop=0;$('quick').hidden=!!goal;
 if(!goal){
 if(previous)out.append(button('Continue with '+title(previous),()=>choose(previous),'link resume'));
 draw();return
 }
 let {seq,all,estimate}=routeFrom(goal,new Set(),true,startKind,startValue);
 routeIDs=[...seq.keys()];baseIDs=[...all.keys()];selectedStart=[...estimate];draw();
 let rows=el('div'),n=routeIDs.length,top=el('div','','line');
 top.append(el('h3',all.size===1?'Your goal':n===1?'One step left':n+' steps to your goal'));
 if(n)top.append(button('Save path',openExport,'primary'));bar.append(top);
 if(n&&all.size===1)out.append(el('p',endYear(goal)===0||D[goal][2]==='Years 7 and 8'&&cat(goal)===3?'This is an entry point in this course. Open the topic to see what to cover.':D[goal][0].toLowerCase().includes('school-developed')?'The school chooses the content for this option. Check its course outline.':'No earlier match found. Check the topic before starting.','muted'));
 else if(n&&E[goal]?.some(e=>e[1].startsWith('grade_')))out.append(el('p',n===1?'Your selected grade places you at this goal.':'Suggested sequence based on your starting point.','muted'));
 else if(n)out.append(el('p',estimate.size?'Earlier grades are assumed familiar. Choose “Not sure yet” to include earlier grades.':'Start with the first topic. Select it to see what to cover.','muted'));
 for(let [j,i] of routeIDs.entries()){
 let row=el('div','','step'),read=button('',()=>inspect(i,i===goal?currentTerm:''),'read');
 let no=el('span',j+1,'no');read.append(no);let label=el('div');label.append(el('small',(i===goal?'GOAL · ':!j?'START HERE · ':'')+D[i][1]+' · '+D[i][2]),el('b',title(i)));read.append(label);row.append(read);
 row.onmouseenter=()=>{highlight=i;refresh()};row.onmouseleave=()=>{highlight=null;refresh()};rows.append(row)
 }
 out.append(rows);
}
$('home').onclick=home;
for(let [name,c] of starter)$('quick').append(button(name,()=>choose(ref(c)),'pill'));
q.disabled=$('go').disabled=false;
let deep=location.hash.slice(7);if(!offline&&Object.hasOwn(D,deep))choose(deep);else home()
