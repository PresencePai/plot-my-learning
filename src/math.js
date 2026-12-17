function mathText(s,node){
 const symbols={times:'×',space:' ',square:'□',rightarrow:'→',div:'÷',leq:'≤',geq:'≥',pi:'π',bigtriangleup:'△',mathrm:''};
 function clean(t){
  return t.replace(/\\overset\\_(\d)/g,'$1\u0305').replace(/\\sqrt\s*(?:\{([^}]+)\}|(.))/g,(_,a,b)=>'√'+(a&&a.includes(' ')?'('+a+')':a||b))
   .replace(/\\([a-z]+)/gi,(m,k)=>symbols[k]??m).replace(/\\[;,]/g,' ').replace(/\\\$/g,'$')
   .replace(/\^\{?(-?\d+)\}?/g,(_,v)=>[...v].map(c=>c==='-'?'⁻':'⁰¹²³⁴⁵⁶⁷⁸⁹'[c]).join('')).replace(/[{}]/g,'')
 }
 let result='';
 function add(t){result+=t;if(node)node.append(t)}
 let pos=0;
 for(let m of s.matchAll(/\\\(([\s\S]*?)\\\)/g)){
  add(s.slice(pos,m.index));pos=m.index+m[0].length;
  let text=m[1],p=0;
  for(let f of text.matchAll(/\\frac\s*(?:\{([^}]*)\}|(.))\s*(?:\{([^}]*)\}|(.))/g)){
   add(clean(text.slice(p,f.index)));p=f.index+f[0].length;
   let a=clean(f[1]||f[2]),b=clean(f[3]||f[4]),wrap=v=>/^[0-9]+$|^[a-z]$/i.test(v)?v:'('+v+')';
   let flat=wrap(a)+'/'+wrap(b);
   result+=(/\d$/.test(result)?' ':'')+flat;
   if(node){let z=document.createElement('span');z.className='ratio';z.setAttribute('aria-label',a+' over '+b);
    for(let v of [a,b]){let part=document.createElement('span');part.textContent=v;z.append(part)}node.append(z)}
  }
  add(clean(text.slice(p)))
 }
 add(s.slice(pos));return result
}
