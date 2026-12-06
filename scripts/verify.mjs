import fs from 'fs';import path from 'path';
const root=process.argv[2];let msgs=0,sess=new Set(),tools=0;const best=new Map();
for(const dir of fs.readdirSync(root))for(const f of fs.readdirSync(path.join(root,dir)).filter(x=>x.endsWith('.jsonl'))){
 for(const l of fs.readFileSync(path.join(root,dir,f),'utf8').split('\n')){ if(!l.trim())continue; let d;try{d=JSON.parse(l)}catch{continue}
  if(!['user','assistant'].includes(d.type)||!d.timestamp)continue;const c=d.message?.content;
  if(d.type==='user'&&Array.isArray(c)&&c.length&&c.every(b=>b?.type==='tool_result'))continue;
  msgs++;sess.add(d.sessionId);
  if(d.type==='assistant'){ if(Array.isArray(c))tools+=c.filter(b=>b?.type==='tool_use').length;
   const u=d.message.usage;if(u){const k=(d.message.id??'')+'|'+(d.requestId??d.uuid);const o=u.output_tokens||0;
    if(!best.has(k)||o>=best.get(k).o)best.set(k,{o,i:u.input_tokens||0,r:u.cache_read_input_tokens||0,c:u.cache_creation_input_tokens||0});}}}}
let t={i:0,o:0,r:0,c:0};for(const v of best.values()){t.i+=v.i;t.o+=v.o;t.r+=v.r;t.c+=v.c}
console.log(JSON.stringify({msgs,sessions:sess.size,tools,...t,total:t.i+t.o+t.r+t.c,entries:best.size}));
