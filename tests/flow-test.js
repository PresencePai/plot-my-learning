const fs=require('fs'),path=require('path'),assert=require('assert'),os=require('os');
const REL=process.env.PML_RELEASE||path.join(__dirname,'..','release'),SRC=path.join(__dirname,'..','src');
const src=f=>fs.readFileSync(path.join(SRC,f),'utf8');
const [D,E,C,X,G,S,T,A,F]=JSON.parse(fs.readFileSync(path.join(REL,'curriculum.json'),'utf8'));
const offline=true;
class Element {
 constructor(){this.value='';this.children=[];this.style={};this.classList={add(){}}}
 append(...v){this.children.push(...v)} prepend(...v){this.children.unshift(...v)}
 replaceChildren(...v){this.children=v}
 showModal(){} close(){} blur(){} select(){} focus(){} setAttribute(){} querySelector(){return null}
}
const elements={},document={getElementById:id=>elements[id]??=new Element(),createElement:()=>new Element()},Option=Element,location={hash:''},localStorage={pml60:JSON.stringify({known:Object.keys(D)})};
let highlight0,tip={},rot,zoom,tilt;
function draw(){}
const app=['logic','math','planner','export','parts','family'].map(f=>src(f+'.js').replace('// SEARCH_MODULE',src('search.js'))).join('\n');
eval(app+`
for (let term of ['circuits','electricity','AC9S6U03','electric circuits','electrical circuits']){
 level.value='2';level.onchange();q.value=term;q.oninput();$('search').onsubmit({preventDefault(){}});
 assert.equal(D[goal][3],'AC9S6U03');
 assert.deepStrictEqual(routeIDs.map(i=>D[i][3]),['AC9S2I03','AC9S3U03','AC9S4U04','AC9S6U03']);
}
let b=makePlan();fs.writeFileSync(path.join(os.tmpdir(),'pml-circuit.docx'),word(b));
for(let [value,n] of [['4',2],['6',1],['',4],['2',4]]){
 level.value=value;level.onchange();assert.equal(routeIDs.length,n);console.log('grade',value||'not sure',routeIDs.map(i=>D[i][3]).join(' > '))}
const withPaths=ids.filter(i=>plan(i,new Set(),true)[0].size>1).length;
console.log('targets with earlier steps:',withPaths);
assert.equal(level.children.length+2,12,'grade picker: Not sure + Foundation + Years 1-10');
`)
eval(app+`
level.value='3';level.onchange();q.value='equivalent fractions';q.oninput();$('search').onsubmit({preventDefault(){}});
assert.equal(D[goal][3],'AC9M4N03');assert.equal(routeIDs.at(-1),goal);
const bar=$('pathBar');
assert(!bar.hidden);assert.equal(bar.children[0].children[1].textContent,'Save path');
assert.equal(bar.children[0].children[1].onclick,openExport);
q.value='fractions';q.oninput();assert(bar.hidden);cancelSearch();assert(!bar.hidden);
home();assert(bar.hidden);
for(let term of ['adding fractions','times tables','solar system','plants','photosynthesis','spelling','creative writing','how do plants make food','how to solve linear equations','pythagoras','trigonometry','water cycle','gravty','fracions','persuasive writing','food chains']){
 let {picks,suggested}=ranked(term,-1,3);
 assert(picks.length,term);
 console.log('search',JSON.stringify(term),'->',picks.length,'hits; top:',title(picks[0][0]).slice(0,40),suggested?'(spelling: '+suggested+')':'')
}
for(let [label,code] of starter)assert(ref(code),'starter '+label);
for(let k in short)assert(ref(k),'short title '+k);
for(let [list,codes] of phrases)for(let c of codes.split(' '))assert(ref(c),'alias target '+c);
console.log('flow-test.js ok')
`)
