const names=['Mathematics','Science','English','Languages','Humanities','The Arts','Technology','Health'];
const colors=['#147b68','#3d73b3','#bd633d','#8b62ad','#ba8127','#c85273','#298395','#64873a'];
const symbols=['∑','ν','Aa','文','◎','♪','{ }','♡'];
const subjects={'Mathematics':0,'Science':1,'English':2,'Languages':3,'Humanities and Social Sciences':4,'The Arts':5,'Technologies':6,'Health and Physical Education':7};
const ids=Object.keys(D),cat=i=>subjects[D[i][4]],groups=names.map((_,k)=>ids.filter(i=>cat(i)===k));
function plan(i,skip,full){let draft=[],trail=new Set(),other=new Map();function visit(k,why){if(skip.has(k))return;if(trail.has(k))throw Error('Cycle');trail.add(k);for(let [j,kind] of E[k]||[]){if(kind.startsWith('grade_')){if(k===i&&!skip.has(j))draft.push([j,kind]);continue}if(['suggested','sequence_advice'].includes(kind))visit(j,kind);else other.set(j,kind)}draft.push([k,why]);trail.delete(k)}visit(i,'goal');let seq=new Map();for(let [id,r] of draft)if(!seq.has(id))seq.set(id,r);for(let j of [...seq.keys(),...skip])other.delete(j);return [seq,other,draft]}
function endYear(i){
 let level=D[i][2];
 if(level==='Foundation Year')return 0;
 if(level.startsWith('Years'))return Number(level.split(' ').pop());
 return parseInt(level.slice(5),10)
}
function routeFrom(goal,known,full,kind,value){
 let all=plan(goal,new Set(),full)[0],skip=new Set(known),estimate=new Set();
 let level=kind==='age'?Math.min(10,Math.max(0,Number(value)-5)):Number(value);
 if(kind==='topic'&&all.has(value)&&value!==goal){skip.add(value);estimate.add(value)}
 if(kind==='age'||kind==='grade')for(let i of all.keys()){
 let y=endYear(i);if(i!==goal&&y!==null&&y<level){skip.add(i);estimate.add(i)}
 }
 let [seq,other,draft]=plan(goal,skip,full);return {seq,other,draft,all,estimate,level}
}
