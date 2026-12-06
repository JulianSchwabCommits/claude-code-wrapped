import {chromium} from 'playwright';
import {spawn,spawnSync} from 'child_process';import {createRequire} from 'module';import fs from 'fs';import path from 'path';
// ffmpeg: use the system one if present, else the bundled static binary (no sudo needed)
let FFMPEG=process.env.FFMPEG_BIN||'ffmpeg';
if(spawnSync(FFMPEG,['-version']).status!==0){FFMPEG=createRequire(import.meta.url)('ffmpeg-static');console.log('using bundled ffmpeg');}
const FPS=30, stamp=new Date().toISOString().replace(/[:T]/g,'-').slice(0,19);
const dir=path.join('out',stamp);fs.mkdirSync(dir,{recursive:true});
const tmp=path.join(dir,'.tmp-claude-wrapped.mp4'), fin=path.join(dir,'claude-wrapped.mp4');
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file://'+process.cwd()+'/claude-wrapped.html#render');await p.waitForFunction(()=>window.__ready);
const total=await p.evaluate(()=>window.TOTAL), N=total*FPS;
const ff=spawn(FFMPEG,['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-',
 '-vf','scale=in_range=full:out_range=tv,format=yuv420p','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-color_range','tv','-r',String(FPS),'-movflags','+faststart','-f','mp4',tmp],{stdio:['pipe','inherit','inherit']});
const done=new Promise((res,rej)=>ff.on('close',c=>c===0?res():rej(new Error('ffmpeg exit '+c))));
for(let i=0;i<N;i++){
 await p.evaluate(t=>seek(t),i/FPS);
 const buf=await p.screenshot({type:'jpeg',quality:92});
 if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));
 if(i%150===0)console.log(`frame ${i}/${N}`);
}
ff.stdin.end();await done;await b.close();
fs.renameSync(tmp,fin);fs.copyFileSync(fin,'claude-wrapped.mp4');console.log('DONE '+fin);
