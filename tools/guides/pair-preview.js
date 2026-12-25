function windowPreview(home,t,cfg){
 const tr=(en,ru)=>cfg.lang==="ru"?ru:en
 c.save();c.drawImage(home,0,0,800,784)
 const A=S(t,4.65,4.89),B=S(t,6.02,6.22),D=S(t,8.93,9.24),E=S(t,13.97,14.20),F=S(t,15.56,15.87)
 fade(A,()=>{
 rect(70,43,730,741,'#000')
 txt(tr('Choose a provider','Выбор провайдера'),113,105,32,snow,700,'left')
 rect(103,178,663,94,'#1c1c1c',17)
 txt('Example VPN',136,224,29,snow,600,'left')
 txt('⋮',711,222,45)
 fade(B,()=>{
 rect(375,249,366,311,'#242424',23)
 ;[tr('Account','Аккаунт'),tr('Support','Поддержка'),tr('Details','Подробнее'),tr('Send to TV','Отправить на ТВ'),tr('Delete','Удалить')].forEach((s,i)=>txt(s,406,286+i*59,27,i==4?'#ff809b':snow,500,'left'))
 })
 })
 fade(D,()=>{
 rect(70,43,730,741,'#000')
 txt(tr('←   Send to TV','←   Отправить на ТВ'),110,100,31,snow,700,'left')
 txt('Example VPN',110,185,31,snow,700,'left');txt(tr('4 servers','4 сервера'),110,225,24,dim,400,'left')
 if(E<.5){
 for(const [i,s] of [cfg.address,cfg.code].entries()){
 let top=340+i*142
 txt(i?tr('Code','Код'):tr('Address','Адрес'),110,top-30,24,dim,500,'left')
 rect(110,top,643,76,'#707070',13,2)
 txt(s.slice(0,Math.round(s.length*clamp((t-(i?11.55:9.93))/(i?.78:1.32)))),137,top+40,31,snow,500,'left','Consolas')
 }
 }else{
 txt(F>.5?tr('Sent to Android TV','Отправлено на Android TV'):tr('To Android TV','Кому: Android TV'),110,348,34,F>.5?green:snow,600,'left')
 }
 rect(110,660,643,78,t<12.36?'#353535':snow,16)
 txt(F>.5?tr('Done','Готово'):E>.5?tr('Send','Отправить'):tr('Connect','Подключиться'),432,701,30,t<12.36?'#999':'#111',700)
 })
 const events=[[0,323,615],...cfg.window]
 for(let i=1;i<events.length;i++){
 const [at,px,py]=events[i],prev=events[i-1]
 pulse(px,py,t,at)
 if(t<at+.17||i===events.length-1){
 const k=S(t,prev[0]+.2,Math.min(at-.22,prev[0]+1.1))
 c.save();c.translate(mix(prev[1],px,k),mix(prev[2],py,k))
 c.beginPath();c.moveTo(0,0);for(const [u,v] of [[1,36],[10,28],[19,44],[26,40],[18,24],[31,23],[0,0]])c.lineTo(u,v)
 paint('#000',4);paint('white');c.restore();break
 }
 }
 c.restore()
}
