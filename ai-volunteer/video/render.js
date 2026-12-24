// node render.js frames <dir> | node render.js look <t,t,...> <out.png>
const {chromium}=require('playwright'),path=require('path'),FPS=30;
(async()=>{const [,,m,a,o]=process.argv,b=await chromium.launch();const open=async s=>{const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+path.join(__dirname,'film.html'));await p.evaluate(async()=>{await Promise.all(['400','600','700','750','800'].map(w=>document.fonts.load(w+' 40px Geologica','Әқа')).concat(['400','500','600'].map(w=>document.fonts.load(w+' 40px "Golos Text"','Әқа'))))});return p};
if(m==='look'){const p=await open();let i=0;for(const t of a.split(',')){await p.evaluate(t=>seek(t),+t);await p.screenshot({path:`${o}_${String(i++).padStart(2,'0')}.png`})}}
else{const N=78*FPS,K=4;await Promise.all([...Array(K).keys()].map(async k=>{const p=await open();for(let f=k;f<N;f+=K){await p.evaluate(t=>seek(t),f/FPS);await p.screenshot({path:`${a}/${String(f).padStart(5,'0')}.jpg`,type:'jpeg',quality:93})}}))}
await b.close()})()
