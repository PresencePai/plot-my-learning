const fs=require('fs'),path=require('path'),assert=require('assert'),os=require('os');
const REL=process.env.PML_RELEASE||path.join(__dirname,'..','release'),SRC=path.join(__dirname,'..','src');
const src=f=>fs.readFileSync(path.join(SRC,f),'utf8');
const [D,E,C,X,G,S,T,A,F]=JSON.parse(fs.readFileSync(path.join(REL,'curriculum.json'),'utf8'));
eval(['logic','math','planner','export'].map(f=>src(f+'.js')).join('\n')+`
const goal=ids.find(i=>D[i][3]==='AC9M6N05');
startValue='3';routeIDs=[...routeFrom(goal,new Set(),true,'grade','3').seq.keys()];
const rows=makePlan();assert(routeIDs.length>=2);
fs.writeFileSync(path.join(os.tmpdir(),'pml-fractions.docx'),word(rows));
let shown=[];const document={createElement:()=>({getContext:()=>({fillRect(){},fillText(t){shown.push(t)},measureText(t){return {width:t.length*14}}}),toDataURL:()=>'data:image/jpeg;base64,AA=='})};
const pdf=makePDF(rows);const txt=shown.join(' ');
assert(String.fromCharCode(...pdf.slice(0,8))==='%PDF-1.4');
assert(txt.includes(D[goal][0].slice(0,20))||txt.includes('Adding and subtracting'));
assert(/ACARA/.test(txt)&&/CC BY 4.0/.test(txt));
assert(!/NSW|NESA|weeks|lessons|minutes|prompt/i.test(txt));
console.log('export-test.js ok:',routeIDs.length,'steps; wrote',path.join(os.tmpdir(),'pml-fractions.docx'))
`)
