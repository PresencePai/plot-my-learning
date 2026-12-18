const AI_TIP='Tip: This is raw curriculum material. Share it with your AI to break down each topic, explain it at your child\u2019s level, and generate tailored examples or practice materials.';
// Plain text for exports: strip formatting tags, decode entities, normalise spaces, then render \\( ... \\) maths as plain text.
function exportDecode(s){return s.replace(/&#(\d+);|&#x([0-9a-f]+);|&[a-z]+;/gi,(m,d,h)=>{const named={'&nbsp;':' ','&amp;':'&','&lt;':'<','&gt;':'>','&quot;':'"','&#39;':"'",'&apos;':"'"};let n=d?+d:h?parseInt(h,16):0;if(n)return n>0&&n<=0x10ffff?String.fromCodePoint(n):m;return named[m.toLowerCase()]??m})}
function exportText(s){return mathText(exportDecode(String(s||'').replace(/<br\s*\/?>/gi,' ').replace(/<\/?p\b[^<>]*>/gi,' ').replace(/<[^<>]*>/g,'')).replace(/\s+/g,' ').trim())}
function makePlan(){
 const rows=[['title','Learning path'],['tip',AI_TIP]];
 if(startValue!=='')rows.push(['p',startLabel()]);
 routeIDs.forEach((i,k)=>{
  const [topic,course,level,reference]=D[i];
  rows.push(['sub',(k+1)+'. '+course+' · '+level+(reference?' · '+reference:'')+(i===goal?' · Goal':'')],['p',mathText(topic)]);
  const ex=(T[i]||[]).map(r=>exportText(r[2])).filter(Boolean);
  if(ex.length){rows.push(['h2','Examples / elaborations:']);ex.forEach(t=>rows.push(['li','•  '+t]))}
 });
 if(routeIDs.length)rows.push(['ref','Topics: © ACARA 2010 to present, Australian Curriculum V9, CC BY 4.0, modified. Suggested path by Plot My Learning. Not endorsed by ACARA.']);
 return rows
}
function zipFiles(files){
 const encode=s=>new TextEncoder().encode(s),bytes=[],catalog=[];
 function put(a,n,len){for(let i=0;i<len;i++)a.push(n>>>(8*i)&255)}
 for(let [name,body] of Object.entries(files)){
 let data=encode(body),path=encode(name),crc=-1;
 for(let v of data){crc^=v;for(let i=0;i<8;i++)crc=(crc>>>1)^((crc&1)?0xedb88320:0)}
 let base=[];for(let n of [20,0,0,0,33])put(base,n,2);for(let n of [~crc,data.length,data.length])put(base,n,4);put(base,path.length,2);put(base,0,2);
 put(catalog,0x02014b50,4);put(catalog,20,2);catalog.push(...base,...Array(10).fill(0));put(catalog,bytes.length,4);catalog.push(...path);
 put(bytes,0x04034b50,4);bytes.push(...base,...path);for(let v of data)bytes.push(v)
 }
 let n=Object.keys(files).length,start=bytes.length;bytes.push(...catalog);put(bytes,0x06054b50,4);for(let val of [0,0,n,n])put(bytes,val,2);put(bytes,catalog.length,4);put(bytes,start,4);put(bytes,0,2);return new Uint8Array(bytes)
}
function word(rows){
 const escape=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
 let doc=rows.map(([tag,s])=>{let bold=['title','h','sub'].includes(tag),size={title:42,h:30,sub:24,h2:21,tip:21,li:21,ref:18,p:22}[tag]||22;
  let ppr=(bold?'<w:keepNext/>':'')+(tag==='h2'?'<w:keepNext/>':'')+'<w:spacing w:before="'+(bold?200:tag==='h2'?80:tag==='tip'?60:0)+'" w:after="'+(tag==='li'?60:tag==='tip'?160:110)+'"/>'+(tag==='li'?'<w:ind w:left="420" w:hanging="300"/>':'')+(tag==='tip'?'<w:shd w:val="clear" w:color="auto" w:fill="EAF3EE"/><w:ind w:left="120" w:right="120"/>':'');
  let rpr='<w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>'+(bold||tag==='h2'?'<w:b/>':'')+(tag==='tip'?'<w:i/>':'')+'<w:color w:val="'+(bold||tag==='h2'?'116353':tag==='ref'||tag==='tip'?'526D76':'21353D')+'"/><w:sz w:val="'+size+'"/>';
  return '<w:p><w:pPr>'+ppr+'</w:pPr><w:r><w:rPr>'+rpr+'</w:rPr><w:t xml:space="preserve">'+escape(s)+'</w:t></w:r></w:p>'}).join('');

 return zipFiles({'[Content_Types].xml':'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>','_rels/.rels':'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>','word/document.xml':'<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>'+doc+'<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1100" w:bottom="1100" w:left="1100" w:right="1100"/></w:sectPr></w:body></w:document>'})
}
function makePDF(rows){
 const c=document.createElement('canvas');c.width=1240;c.height=1754;
 const ctx=c.getContext('2d'),pages=[];let y;
 function page(){ctx.fillStyle='#fff';ctx.fillRect(0,0,c.width,c.height);y=114}
 function finish(){ctx.font='20px Arial';ctx.fillStyle='#42665e';ctx.fillText(String(pages.length+1),95,1680);
 pages.push(atob(c.toDataURL('image/jpeg',.94).split(',')[1]))}
 page();
 for(let [tag,text] of rows){
  let bold=['h','title','sub'].includes(tag),size={h:36,title:52,sub:29,h2:25,tip:25,li:25,ref:21,p:27}[tag]||27,h=Math.ceil(size*1.4);
  const indent=tag==='li'?34:tag==='tip'?18:0,right=tag==='tip'?18:0,width=1050-indent-right;
  if(y+(bold||tag==='h2'?170:h)>1620){finish();page()}
  y+=bold?23:tag==='h2'?10:8;
  const font=(bold||tag==='h2'?'bold ':'')+(tag==='tip'?'italic ':'')+size+'px Arial, sans-serif';
  ctx.font=font;
  const lines=[];let s='';for(let w of text.split(/\s+/)){let next=s?s+' '+w:w;if(s&&ctx.measureText(next).width>width){lines.push(s);s=w}else s=next}if(s)lines.push(s);
  if(tag==='tip'){let top=y-size-6;ctx.fillStyle='#eaf3ee';ctx.fillRect(85,top,1070,lines.length*h+16)}
  for(let [n,t] of lines.entries()){
   if(y+h>1620){finish();page();if(tag==='tip'){ctx.fillStyle='#eaf3ee';ctx.fillRect(85,y-size-6,1070,(lines.length-n)*h+16)}}
   ctx.font=font;ctx.fillStyle=bold||tag==='h2'?'#116353':tag==='ref'||tag==='tip'?'#53716b':'#182f2c';
   ctx.fillText(t,95+indent-(tag==='li'&&n===0?0:0)+(tag==='li'&&n>0?30:0),y,width);y+=h
  }
  if(tag==='tip')y+=12
 }
 finish();
 let pdf='%PDF-1.4\n',offset=[0];
 function obj(t){offset.push(pdf.length);pdf+=(offset.length-1)+' 0 obj\n'+t+'\nendobj\n'}
 obj('<< /Type /Catalog /Pages 2 0 R >>');obj('<< /Type /Pages /Count '+pages.length+' /Kids ['+pages.map((_,i)=>(3+i*3)+' 0 R').join(' ')+'] >>');
 pages.forEach((im,i)=>{let n=3+3*i,cmd='q 595 0 0 842 0 0 cm /PageImage Do Q\n';
 obj('<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /XObject << /PageImage '+(n+2)+' 0 R >> >> /Contents '+(n+1)+' 0 R >>');
 obj('<< /Length '+cmd.length+' >>\nstream\n'+cmd+'endstream');
 obj('<< /Type /XObject /Subtype /Image /Width 1240 /Height 1754 /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length '+im.length+' >>\nstream\n'+im+'\nendstream')});
 let at=pdf.length;pdf+='xref\n0 '+offset.length+'\n0000000000 65535 f \n'+offset.slice(1).map(n=>String(n).padStart(10,'0')+' 00000 n \n').join('')+'trailer\n<< /Size '+offset.length+' /Root 1 0 R >>\nstartxref\n'+at+'\n%%EOF\n';
 return Uint8Array.from(pdf,x=>x.charCodeAt(0))
}

function openExport(){
 const box=el('div'),actions=el('div','','actions'),status=el('p','','muted'),urls=[];
 status.setAttribute('role','status');status.hidden=true;
 box.append(el('h3','Save path'),actions,status);
 const rows=makePlan();
 function notify(message){status.hidden=false;status.textContent=message}
 for(const [name,ext,mime] of [['Word','docx','application/vnd.openxmlformats-officedocument.wordprocessingml.document'],['PDF','pdf','application/pdf']]){
  const a=el('a',name,ext==='docx'?'primary':'pill');a.download='Learning-Path.'+ext;
  try{
   let bytes=ext==='docx'?word(rows):makePDF(rows);
   a.href=URL.createObjectURL(new Blob([bytes],{type:mime}));urls.push(a.href);
   a.onclick=()=>notify('Check Downloads or Files for your learning path.');
  }catch{notify('Could not create the '+name+' file. Please try the other format.');a.setAttribute('aria-disabled','true')}
  actions.append(a)
 }
 panel(box);$('panel').addEventListener('close',()=>setTimeout(()=>urls.forEach(u=>URL.revokeObjectURL(u)),60000),{once:true})
}
