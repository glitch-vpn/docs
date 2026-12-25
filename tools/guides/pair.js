const canvas=document.querySelector("canvas"), c=canvas.getContext('2d',{alpha:false})
const gold='#ffcc56',green='#98ee9a',snow='#fefef1',dim='#b4b4ac'
const clamp=v=>Math.max(0,Math.min(v,1)), smooth=v=>(v=clamp(v),v*v*(3-2*v))
const S=(t,a,b)=>smooth((t-a)/(b-a)), mix=(a,b,r)=>a+(b-a)*r
function area(x,y,w,h,r=0){c.beginPath();c.roundRect(x,y,w,h,r)}
function rect(x,y,w,h,color,r=0,stroke=0){area(x,y,w,h,r);paint(color,stroke)}
function paint(color,stroke){if(stroke){c.lineWidth=stroke;c.strokeStyle=color;c.stroke()}else{c.fillStyle=color;c.fill()}}
function dot(x,y,r,color,stroke){c.beginPath();c.arc(x,y,r,0,Math.PI*2);paint(color,stroke)}
function line(x,y,a,b,col,n){c.beginPath();c.moveTo(x,y);c.lineTo(a,b);paint(col,n)}
function txt(s,x,y,px,col=snow,bold=500,align='center',font='Arial'){
 c.fillStyle=col;c.font=bold+' '+px+'px '+font;c.textAlign=align;c.textBaseline='middle';c.fillText(s,x,y)
}
function fade(a,fn){if(a<=0)return;c.save();c.globalAlpha*=clamp(a);fn();c.restore()}
function grad(x,y,x1,y1,...colors){const g=c.createLinearGradient(x,y,x1,y1);colors.forEach((a,i)=>g.addColorStop(i/(colors.length-1),a));return g}
function shade(x,y,w,h){c.save();c.translate(x,y);c.scale(w,h);let g=c.createRadialGradient(0,0,0,0,0,1);g.addColorStop(0,'#000b');g.addColorStop(1,'#0000');rect(-1,-1,2,2,g);c.restore()}
function beam(x,y,w,h,t,col=gold){
 c.save();c.translate(x,y)
 let r=18,n=40
 for(const j of [0,1,2,3]){c.save();c.scale(j%2?-1:1,j>1?-1:1);c.beginPath();c.moveTo(-w/2,-h/2+n);c.arcTo(-w/2,-h/2,-w/2+n,-h/2,r);c.lineTo(-w/2+n,-h/2);paint(col,6);c.restore()}
 c.restore()
}
function frame(x,y,w,fn){
 c.save();c.translate(x,y);c.scale(w/1008,w/1008)
 shade(504,644,590,51)
 for(const j of [0,1]){
 c.save();if(j){c.translate(1008,0);c.scale(-1,1)}
 line(157,573,112,636,'#0c0e11',18);line(150,582,111,632,'#939ba1',4)
 line(110,640,166,640,'#090a0c',10);c.restore()
 }
 rect(-14,-14,1036,604,'#07090a',17)
 rect(-14,-14,1036,604,grad(0,-14,0,590,'#cdd6dd','#606c76','#89959f'),3+13,3)
 rect(-5,-5,1018,578,'#34383a',6,2)
 rect(0,0,1008,568,'black')
 dot(504,580,3.7,green)
 c.save();area(0,0,1008,568);c.clip();fn();c.restore();c.restore()
}
function phone(x,y,w,fn){
 c.save();c.translate(x,y);c.scale(w/450,w/450)
 shade(225,938,308,39)
 rect(457,171,14,95,'#a3a8ad',5);rect(457,295,14,68,'#a3a8ad',5)
 rect(-17,-17,484,934,'#050608',44)
 rect(-17,-17,484,934,grad(-12,0,475,800,'#bac5cb','#6d7a83','#f8fcfc','#70787e'),44,5)
 rect(-5,-5,460,910,'#23272c',32,2)
 c.save();fn();c.restore();c.restore()
}
function camera(pic,t,cfg){
 const a=S(t,cfg.take.steps[1].start,cfg.lock-.15)
 const open=S(t,cfg.lock-.1,cfg.lock+.22)
 rect(0,0,450,900,'#0b1015')
 c.save();area(0,79,450,657);c.clip()
 rect(0,79,450,657,'#38404a')
 const [qx,qy,size]=cfg.qr || [.799,.449,.259]
 const zoom=mix(.61,1.14,a)*.259/size
 c.translate(225+154*(1-a),365-78*(1-a))
 c.scale(zoom,zoom);c.translate(-qx*1008,-qy*568)
 rect(-14,-14,1036,604,'#080b0d',12)
 rect(-14,-14,1036,604,'#9da5ad',12,3)
 c.drawImage(pic,0,0,1008,568);c.restore()
 txt('10:00',21,32,18,snow,500,'left');dot(225,32,12,'black')
 rect(384,24,30,14,snow,3,2);rect(387,27,20,8,snow,2)
 beam(225,365,322,322,t,open>.5?green:gold)
 fade((1-open)*a,()=>line(79,224+282*S(t,cfg.lock-.45,cfg.lock),371,224+282*S(t,cfg.lock-.45,cfg.lock),gold,5))
 fade(open,()=>{rect(39,572,372,78,gold,42);txt(cfg.lang==='ru'?'Открыть в Glitch':'Open in Glitch',225,612,32,'#131313',700)})
 dot(225,808,51,snow,4);dot(225,808,42,snow)
 rect(154,885,142,5,snow,4)
}
function pulse(x,y,t,at){
 const v=(t-at+.18)/.58
 if(v<0||v>=1)return
 fade(1-v,()=>{dot(x,y,20+40*v,gold,6);dot(x,y,25,gold+'a0')})
}

function wall(light){
 const g=c.createRadialGradient(490,404,120,490,404,680)
 g.addColorStop(0,light?'#f6fafc':'#506879')
 g.addColorStop(1,light?'#a2b6c7':'#192029')
 rect(0,0,1000,900,g)
 rect(0,715,1000,185,light?grad(0,715,0,900,'#dfe7ef','#a9bac8'):grad(0,715,0,900,'#3c4750','#283139','#20252c'))
 line(0,715,1000,715,'#78828b',1)
}

// Keep the capture's aspect ratio and every pixel of the status and title bars.
function contain(img,w,h){
 const scale=Math.min(w/img.width,h/img.height)
 const width=img.width*scale,height=img.height*scale
 c.drawImage(img,(w-width)/2,(h-height)/2,width,height)
}
function desktop(x,y,w,img,t,cfg){
 const h=cfg.demo?784:800*img.height/img.width
 c.save();c.translate(x,y);c.scale(w/800,w/800)
 shade(400,h+23,530,44)
 rect(-7,-7,814,h+14,'#0c0e10',12)
 rect(-7,-7,814,h+14,grad(0,0,800,h,'#d1dbe3','#737d89','#abb6bd'),12,3)
 if(cfg.demo)windowPreview(img,t,cfg)
 else c.drawImage(img,0,0,800,h)
 c.restore()
}
const images=new Map()
async function get(prefix,index){
 const file=prefix+String(index).padStart(5,'0')+'.jpg'
 if(!images.has(file)){
  const img=new Image();img.src=file
  images.set(file,img)
  if(images.size>24)images.delete(images.keys().next().value)
 }
 const img=images.get(file)
 if(!img.complete)await img.decode()
 return img
}
function sourceTime(t,clock){
 if(!clock)return t
 for(let i=1;i<clock.length;i++){
  const [a,x]=clock[i-1],[b,y]=clock[i]
  if(t<=y)return mix(a,b,(t-x)/(y-x))
 }
 return clock.at(-1)[0]
}
async function draw(cfg,t,light){
 const {win,take,demo}=cfg
 const steps=take.steps,send=steps[win?7:4],add=steps[win?8:5],done=steps[win?9:6]
 const begin=steps[1].start,sendAt=send.press,accept=add.press,finish=done.press
 const clock=sourceTime(t,cfg.clock)
 // The preview TV came from the shorter camera flow. Keep the QR up
 // until the illustrated sender connects, then catch up before Send.
 const tvTime=demo&&win?
  Math.min(clock,mix(5.5,clock,S(t,steps[6].press,sendAt))):clock
 const [tv,sender,qr,home]=await Promise.all([
  get('t',Math.min(cfg.nt-1,Math.round(tvTime*60))),
  get('s',Math.min(cfg.ns-1,Math.round(clock*60))),
  get('t',Math.min(cfg.nt-1,Math.round(sourceTime(begin,cfg.clock)*60))),
  demo?get('h',0):null])
 const lock=cfg.lock??mix(begin,steps[2].start,.48)
 const app=cfg.app??steps[2].start
 const on=win?S(t,begin-.32,steps[1].press-.35):S(t,app-.95,app+.46)
 const off=S(t,sendAt+.42,Math.min(accept-.34,sendAt+1.96))
 const focus=on*(1-off)
 wall(light)
 c.lineCap='round'
 frame(47-11*focus,mix(123,win?211:261,focus),905-(win?490:404)*focus,()=>{
  c.drawImage(tv,0,0,1008,568)
  for(const step of [add,done]){
   const x=1008*step.x/take.screens.tv[0],y=568*step.y/take.screens.tv[1]
   const alpha=S(t,step.start+.06,step.start+.41)*(1-S(t,step.press,step.press+.21))
   fade(alpha,()=>rect(x-72,y-33,144,66,step===done?green:gold,17,5))
   pulse(x,y,t,step.press)
  }
  if(demo)fade(S(t,finish+.1,finish+.46),()=>{
   c.drawImage(home,0,0,1008,568)
   dot(210,289,87,gold,5)
  })
 })
 if(win){
  const width=Math.min(601,720*sender.width/sender.height)
  desktop(mix(87,367,focus),mix(549,110,focus),mix(Math.min(322,310*sender.width/sender.height),width,focus),sender,t,cfg)
  fade(S(t,steps[4].start-.42,steps[4].start+.15)*(1-S(t,steps[6].press-.46,steps[6].press)),()=>{
   const [x,y,w,h]=cfg.details||[.646,.766,.309,.12]
   rect(22,567,340,108,'black',16)
   c.drawImage(qr,x*qr.width,y*qr.height,w*qr.width,h*qr.height,31,583,322,76)
   rect(22,567,340,108,gold,16,3)
  })
 }else{
  const raised=S(t,Math.max(0,begin-.53),lock-.3)
  const x=mix(118,605,raised)-41*on-475*off
  const y=mix(419,100,raised)-36*on+434*off
  phone(x,y,mix(205,322,raised)+62*on-215*off,()=>{
   if(cfg.camera==='draw'){
    camera(qr,t,cfg)
    pulse(225,611,t,cfg.open)
    fade(S(t,cfg.open+.04,app+.06),()=>contain(sender,450,900))
   }else contain(sender,450,900)
  })
 }
 const q=S(t,sendAt,sendAt+1.45)
 fade(S(t,sendAt-.12,sendAt+.14)*(1-S(t,sendAt+1.17,sendAt+1.6)),()=>{
  const x=mix(win?645:763,215,q),y=(win?367:569)-Math.sin(Math.PI*q)*96
  rect(x-130,y-30,260,60,'#a8ffb4',30)
  txt('←  '+(cfg.provider||'Example VPN'),x,y,26,'#0e2214',700)
 })
}
async function encodePair(cfg,light){
 const chunks=[]
 const encoder=new VideoEncoder({
  output:chunk=>{const bytes=new Uint8Array(chunk.byteLength);chunk.copyTo(bytes);chunks.push(bytes)},
  error:error=>{throw error}
 })
 encoder.configure({codec:'avc1.64002a',width:1000,height:900,bitrate:3800000,
  framerate:60,avc:{format:'annexb'},hardwareAcceleration:'prefer-software'})
 for(let i=0;i<Math.round(cfg.take.length*60);i++){
  await draw(cfg,i/60,light)
  const frame=new VideoFrame(canvas,{timestamp:Math.round(i*1000000/60)})
  encoder.encode(frame,{keyFrame:i%60===0});frame.close()
  if(encoder.encodeQueueSize>12)await new Promise(r=>encoder.ondequeue=()=>{encoder.ondequeue=null;r()})
 }
 await encoder.flush();encoder.close()
 return new Promise((resolve,reject)=>{
  const reader=new FileReader()
  reader.onload=()=>resolve(reader.result.split(',')[1])
  reader.onerror=reject
  reader.readAsDataURL(new Blob(chunks))
 })
}
