let startKind='grade',startValue='',routeIDs=[],baseIDs=[],selectedStart=[],highlight=null;
function startLabel(){
 if(startKind==='topic'&&D[startValue])return 'Already learned: '+D[startValue][0];
 if(startKind==='none')return 'Include all mapped steps in the selected scope';
 const grade=startKind==='age'?Math.min(10,Math.max(0,+startValue-5)):+startValue;
 return (startKind==='age'?'Estimated level: ':'Current subject level: ')+(grade?'Year / Grade '+grade:'Foundation / Kindergarten')
}
