const phrases=[
 ['fractions|fraction|halves and quarters','AC9M3N02 AC9M4N03 AC9M5N05 AC9M6N05'],
 ['add fractions|adding fractions|subtract fractions|adding and subtracting fractions|fraction addition|fractions with different denominators','AC9M6N05 AC9M5N05 AC9M4N03'],
 ['equivalent fractions|equal fractions','AC9M4N03'],
 ['times tables|times table|multiplication tables|multiplication|multiply|division|divide','AC9M2N05 AC9M4N06'],
 ['percent|percentage|percentages','AC9M5N04 AC9M6N07'],
 ['solve linear equations|algebra|solve for x|linear equations|solve equations','AC9M7A03 AC9M7A01 AC9M7A02'],
 ['quadratic equations|quadratics|parabolas','AC9M9A04'],
 ['trig|trigonometry|sin cos tan','AC9M10M03'],
 ['pythagoras|pythagorean theorem|pythagoras theorem','AC9M8M06'],
 ['electricity|electrical circuits|electric circuits|circuit|circuits|how circuits work','AC9S6U03'],
 ['gravity|forces|gravity works','AC9S7U04 AC9S10U05'],
 ['newton|newtons laws|laws of motion|newtons laws of motion','AC9S10U05'],
 ['planets|solar system|earth orbits the sun','AC9S6U02'],
 ['cells|animal and plant cells|plant cells','AC9S8U01'],
 ['creative writing|writing stories|write a story|story writing|write stories|writing a story','AC9E3LE05 AC9E4LE05'],
 ['persuasive writing|write a persuasive text','AC9E3LY06 AC9E4LY06'],
 ['water cycle|where rain comes from','AC9S4U02'],
 ['photosynthesis|plants make food|plants make their own food|plants make their food','AC9S9U03'],
 ['food chain|food chains|food webs','AC9S4U01']
];
const simplify=s=>norm(s).replace(/[’']/g,'').replace(/[^\p{L}\p{N}]+/gu,' ').trim();
const filler=new Set('a an the to i we my our child children son daughter kid kids he she they wants want like would learn learning about understand help teach teaching how can do does what is are please find get started with basics of for in at on math maths mathematics me need needs know practice'.split(' '));
const terms=s=>simplify(s).split(' ').filter(w=>w&&!filler.has(w));
const phraseKey=s=>terms(s).join(' ');
const aliases=new Map();
for(let [list,codes] of phrases)for(let s of list.split('|'))aliases.set(phraseKey(s),codes.split(' ').map(ref).filter(Boolean));
function nearWord(a,b){
 if(a.length<5||Math.abs(a.length-b.length)>1||a[0]!==b[0])return false;
 let i=0;while(i<a.length&&a[i]===b[i])i++;
 if(a.length===b.length)return a.slice(i+1)===b.slice(i+1)||(a[i]===b[i+1]&&a[i+1]===b[i]&&a.slice(i+2)===b.slice(i+2));
 return a.length>b.length?a.slice(i+1)===b.slice(i):a.slice(i)===b.slice(i+1)
}
const vocab=new Set(aliases.keys());
const searchDocs=index.map(([i,label,body])=>{
 let t=simplify(mathText(title(i))),words=simplify(t+' '+label);
 for(let w of t.split(' '))if(w.length>4)vocab.add(w);
 return [i,t,words,body,norm(D[i][3]).split(' ')]
});
const prefixes=new Set();
for(let v of vocab)for(let n=5;n<v.length;n++)prefixes.add(v.slice(0,n));
const vocabulary=[...vocab].filter(w=>!w.includes(' '));
function ranked(query,subject,grade){
 let ws=terms(query),key=ws.join(' '),literal=simplify(query),suggested='';
 if(!literal&&query)return {picks:[],suggested};
 if(!key&&literal)key=literal;
 if(!aliases.has(key)&&query.length>=5&&ws.length<=8&&!query.match(/\d/)){
  let corrected=ws.map(w=>vocab.has(w)||prefixes.has(w)||w.length<5?w:vocabulary.find(v=>nearWord(w,v))||w);
  if(corrected.join(' ')!==key&&corrected.length){ws=corrected;key=ws.join(' ');suggested=key}
 }
 let preferred=aliases.get(key);
 if(!preferred&&key.length>=5&&!vocab.has(key))preferred=[...aliases].find(([a])=>a.startsWith(key))?.[1];
 preferred=preferred||[];
 const picks=[],notes=[];
 for(let [i,t,words,body,codes] of searchDocs){
  if(subject>=0&&cat(i)!==subject)continue;
  let rank=preferred.indexOf(i),diff=grade===null?0:Math.min(1,Math.abs((endYear(i)??grade)-grade)*.12);
  let score;
  if(!query)score=(short[D[i][3]]?0:1)+diff;
  else if(codes.includes(query))score=-100;
  else if(rank>=0)score=-50+rank;
  else if(preferred.length&&subject<0)continue;
  else if(t===literal||t===key)score=0;
  else if(t.startsWith(key))score=1;
  else if(t.includes(key))score=2;
  else if(words.includes(key))score=3;
  else if(ws.length>1&&ws.every(w=>(' '+words).includes(' '+w)))score=4;
  else if(query.length>=3&&body.includes(query)){notes.push([i,6+diff,true]);continue}
  else continue;
  picks.push([i,score+(query&&score>=0?diff:0),false])
 }
 let found=picks.length?picks:notes;
 found.sort((a,b)=>a[1]-b[1]||title(a[0]).length-title(b[0]).length);
 return {picks:found,suggested:found.length?suggested:''}
}
