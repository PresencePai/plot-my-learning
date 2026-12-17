const fs=require('fs'),path=require('path'),assert=require('assert'),os=require('os');
const REL=process.env.PML_RELEASE||path.join(__dirname,'..','release'),SRC=path.join(__dirname,'..','src');
const src=f=>fs.readFileSync(path.join(SRC,f),'utf8');
const [D,E,C,X,G,S,T,A,F]=JSON.parse(fs.readFileSync(path.join(REL,'curriculum.json'),'utf8'));
eval(['math.js','logic.js','planner.js','export.js'].map(src).join('\n')+`
const goal=G[0],known=new Set();startKind='grade';startValue='9';
let p=routeFrom(goal,known,true,startKind,startValue);
routeIDs=[...p.seq.keys()];baseIDs=[...p.all.keys()];
assert.equal(D[goal][3],'AC9S10U05');assert(routeIDs.at(-1)===goal&&baseIDs.length>=routeIDs.length&&!known.size);
let n=0;for(let id of ids){for(let [kind,v] of [['grade','9'],['age','14'],['none','']]){
let r=routeFrom(id,known,true,kind,v);if(!r.seq.has(id))throw Error('missing goal '+id);n++}}
let blocks=makePlan();fs.writeFileSync(path.join(os.tmpdir(),'pml-sample.docx'),word(blocks));
console.log('verify.js ok:',ids.length,'topics,',n,'routes checked; sample path',baseIDs.length,'mapped /',routeIDs.length,'from Year 9')
`)
