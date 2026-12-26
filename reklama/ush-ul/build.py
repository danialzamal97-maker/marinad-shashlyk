import json  # осы папкада іске қосыңыз: python3 build.py
W=json.load(open('words.json'))
D=38.6
cuts=[("a",0),("b",1.35),("c",3.28),("d",5.2),("e",6.52),("f",9.15),("g",11.1),("h",13.85),("i",15.2),("j",16.85),("k",18.35),("l",20.42),("m",25.12),("n",26.7),("o",28.75),("p",30.58),("q",32.7),("r",34.22)]
ends=[c[1] for c in cuts[1:]]+[D]
sec="\n".join(f'<section id="s-{k}" class="clip scene" data-start="{a}" data-duration="{round(e-a,2)}" data-track-index="1" data-track-kind="graphics"><svg viewBox="0 0 1080 1920" width="1080" height="1920"><g class="cam" id="cam-{k}"></g></svg></section>' for (k,a),e in zip(cuts,ends))
aud="\n".join(f'<audio id="n{i}" src="assets/voice/n{i}.wav" data-start="{o["at"]}" data-duration="{o["d"]}" data-track-index="3"></audio>' for i,o in enumerate(W))
fx=[("impact-bass-1",0,1.2,.3),("pop",1.4,.6,.35),("whoosh",3.2,.5,.3),("sparkle",5.25,1.25,.4),("whoosh-short",6.45,.5,.35),("error",9.6,1.4,.25),("whoosh",11.02,.5,.3),("impact-bass-1",13.88,1.2,.4),("sparkle",15.75,.9,.25),("whoosh",16.8,.5,.4),("impact-bass-1",18.4,1.4,.4),("pop",20.5,.5,.4),("pop",21.2,.4,.4),("pop",21.62,.35,.4),("pop",21.98,.6,.4),("impact-bass-1",23.42,1.4,.4),("whoosh-short",25.05,.5,.35),("pop",27.22,.6,.4),("sparkle",29.2,1.3,.3),("whoosh-short",30.5,.5,.3),("error",32.72,1.3,.25),("whoosh",34.15,.5,.35),("pop",35.46,.5,.35)]
aud+="\n"+"\n".join(f'<audio id="x{i}" src="assets/sfx/{n}.mp3" data-start="{a}" data-duration="{d}" data-volume="{v}" data-track-index="{4+i%2}"></audio>' for i,(n,a,d,v) in enumerate(fx))
html='''<!doctype html>
<html lang="kk"><head><meta charset="utf-8"><meta name="viewport" content="width=1080,height=1920"><title>Үш ұл және 6 000 теңге</title>
<script src="assets/gsap.min.js"></script><script src="assets/art.js"></script>
<style>
@font-face{font-family:RubikL;font-weight:300 900;src:url(assets/fonts/rubik-cyrillic-ext-wght-normal.woff2) format("woff2");unicode-range:U+0460-052F}
@font-face{font-family:RubikL;font-weight:300 900;src:url(assets/fonts/rubik-cyrillic-wght-normal.woff2) format("woff2");unicode-range:U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1}
@font-face{font-family:RubikL;font-weight:300 900;src:url(assets/fonts/rubik-latin-wght-normal.woff2) format("woff2");unicode-range:U+0000-00FF,U+2000-206F}
body{margin:0;background:#000}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#1a1020;font-family:RubikL;font-weight:900}
.scene{position:absolute;inset:0;overflow:hidden}svg{display:block}text{font-family:RubikL}
#vig{position:absolute;inset:0;z-index:4;background:radial-gradient(ellipse at 50% 42%,#0000 55%,#0a041099 100%)}
#cap{position:absolute;z-index:6;left:120px;width:760px;top:1110px;height:120px;text-align:center;font-size:96px;line-height:120px;letter-spacing:-1px;white-space:nowrap;-webkit-text-stroke:20px #140a10;paint-order:stroke fill}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="%D%" data-width="1080" data-height="1920">
%SEC%
<div id="vig"></div><div id="cap"></div>
%AUD%
</div>
<script>
const WORDS=%W%,CUTS=%C%,DUR=%D%;
const set=(k,s)=>document.getElementById("cam-"+k).innerHTML=s;
const badge=(s,x,y,z,c="#8be31c")=>`<g class="badge" style="transform-box:fill-box;transform-origin:center">${T(s,x,y,z,c,`text-anchor="middle" font-weight="900" stroke="#140a10" stroke-width="24" paint-order="stroke" stroke-linejoin="round"`)}</g>`;
const three=(e={})=>at(200,800,S1({look:[1,0],...e}),.82)+at(880,800,S2({look:[-1,0],...e}),.82)+at(540,880,S3({look:[0,-.6],mouth:"smirk",...e}),.95);
// Қарт пен ақша
set("a",home()+rays(540,560,"#ffe08a",.16)+at(540,820,ATA({mouth:"grin",blush:1,l:[-340,330,-250,170,at(50,-40,cash(5),1,-10)],r:[340,330,250,170,at(50,-40,cash(5),1,190)]}),1.18));
set("b",home()+three({mouth:"open",up:16})+[230,540,850].map((x,i)=>at(x,1010+(i==1?50:0),note("6 000"),1.25,-6+i*6)).join("")+badge("6 000 тг",540,400,150));
set("c",home()+at(520,960,ATA({talk:1,brow:14,look:[0,.2],r:[330,330,270,-20,L("M60 -16H156",INK,46)+L("M60 -16H156","#dd9a6b",31)]}),1.62));
const chest=P("M-330 0H330V280H-330z","#8a4a1c",10)+P("M-330 0C-330 -60 330 -60 330 0z","#ffcf3a",8)+Array.from({length:26},(_,i)=>`<g transform="translate(${-280+(i*97)%560} ${-20-(i*53)%90})"><ellipse rx="44" ry="30" fill="#ffd23e" stroke="${INK}" stroke-width="7"/><ellipse rx="24" ry="15" fill="none" stroke="#c98a12" stroke-width="6"/></g>`).join("")+P("M-346 10H346V70H-346z","#6b3512",9)+P("M-350 -130C-350 -390 350 -390 350 -130L330 -90H-330z","#a35a22",10)+P("M-300 -130C-290 -330 290 -330 300 -130z","#4a200c",8)+P("M-56 10h112v110h-112z","#f0b429",9)+`<circle cy="56" r="16" fill="${INK}"/>`;
set("d",full("#3b1220")+rays(540,760,"#ffd45a",.55)+at(540,790,chest,1.2)+[[250,480],[800,430],[880,980],[190,960],[540,360]].map(([x,y],i)=>`<g class="tw" style="transform-origin:${x}px ${y}px"><path d="M${x} ${y-60}L${x+14} ${y-14}L${x+60} ${y}L${x+14} ${y+14}L${x} ${y+60}L${x-14} ${y+14}L${x-60} ${y}L${x-14} ${y-14}z" fill="#fff6c8"/></g>`).join(""));
// Бірінші ұл
const resto=grad("gr",[[0,"#241036"],[1,"#5c2350"]])+full("url(#gr)")+P("M-100 -100H200C240 300 160 700 40 1100H-100z","#8d1838",9)+P("M1180 -100H880C840 300 920 700 1040 1100H1180z","#8d1838",9)+L("M540 -100V150",INK,12)+P("M380 150H700L620 250H460z","#f0b429",9)+[400,470,540,610,680].map(x=>`<circle cx="${x}" cy="${230+Math.abs(x-540)*-.3+50}" r="22" fill="#fff3b8" stroke="${INK}" stroke-width="6"/>`).join("")+`<circle cx="540" cy="260" r="330" fill="#ffe08a" opacity=".13"/>`;
set("e",resto+at(540,800,S1({mouth:"smile",look:[0,1],op:.7,eye:.75,l:[-330,300,-200,300,L("M60 -30V-190",INK,18)+L("M60 -30V-190M40 -190v-50M60 -190v-50M80 -190v-50","#dfe6ee",8)],r:[330,300,200,300,L("M60 -30V-240",INK,26)+L("M60 -30V-240","#dfe6ee",14)]}),1.12)+P("M-60 1010C200 950 880 950 1140 1010L1180 2020H-100z","#fbf3ea",10)+at(540,1045,`<g class="dish"><ellipse rx="330" ry="86" fill="#fff" stroke="${INK}" stroke-width="10"/><ellipse rx="220" ry="50" fill="#e9eef5"/>${at(0,-14,chunk(0,0,"#c4632b"),.62)}${L("M6 -44q10 -44 44 -46","#4aa03c",10)}</g>`)+[[150,1000],[930,1000]].map(([x,y])=>at(x,y,P("M-50 -200H50C54 -110 30 -80 8 -70V20H40V34H-40V20H-8V-70C-30 -80 -54 -110 -50 -200z","#ffffff55",7)+`<path d="M-44 -150H44C40 -110 20 -88 0 -84C-20 -88 -40 -110 -44 -150z" fill="#b3213f"/>`)).join(""));
const bill=P("M-120 -40H120V900L90 880L60 900L30 880L0 900L-30 880L-60 900L-90 880L-120 900z","#fffdf3",8)+T("ЧЕК",0,40,64,INK,`text-anchor="middle" font-weight="900"`)+Array.from({length:9},(_,i)=>L(`M-84 ${100+i*52}H${20+(i*37)%40}M64 ${100+i*52}H88`,"#9a948a",9)).join("")+T("6 000",0,640,74,"#d8212e",`text-anchor="middle" font-weight="900"`);
set("f",resto+at(400,830,S1({mouth:"shock",look:[1,.5],up:34,brow:-10,l:[-330,260,-170,-150]}),1.25)+`<g class="bill">${at(800,470,bill,1)}</g>`+at(660,690,arm(-150,170,-20,150,60,-10,"#5b2a86","#e9a877","#fff")));
// Екінші ұл
const yard=grad("gy",[[0,"#f08a4b"],[.55,"#f7c676"],[1,"#8fae4e"]])+full("url(#gy)")+`<circle cx="840" cy="330" r="110" fill="#fff0b8"/>`+P("M-100 760Q200 640 520 740T1180 700V2020H-100z","#6f9a3d",9)+Array.from({length:9},(_,i)=>P(`M${-60+i*140} 1000V740l50 -46l50 46V1000z`,"#b8793f",8)).join("")+P("M-100 1000H1180V2020H-100z","#5c8433",9);
const grill=P("M-400 0H400L350 200H-350z","#3a3d44",10)+L("M-300 200L-350 640M300 200L350 640",INK,40)+L("M-300 200L-350 640M300 200L350 640","#555a63",24)+`<path d="M-370 24H370L364 50H-364z" fill="#ff6a1c"/>`;
set("g",yard+at(540,760,S2({mouth:"shock",look:[0,1],up:30,l:[-330,200,-300,-130],r:[330,200,300,-130]}),1.12)+flame(300,1130,1.3)+flame(560,1140,1.75)+flame(810,1130,1.35)+[[250,560,80],[840,520,95],[560,330,110],[380,250,80],[760,240,90]].map(q=>smoke(...q,"#4a4348")).join("")+at(540,1120,grill+[-240,-80,80,240].map(x=>at(x,-20,skewer(1),.62,0)).join("")));
set("h",full("#6b5a55")+rays(540,700,"#8d7a70",.5)+at(400,980,S2({mouth:"flat",soot:1,eye:1,up:18,look:[.9,0],r:[330,260,300,40]}),1.55)+at(860,640,skewer(1),1.15,10)+[[260,330,90],[420,240,110],[640,250,90],[900,250,70]].map(q=>smoke(...q,"#3b3436")).join(""));
// Үшінші ұл
set("i",home()+rays(540,620,"#9dff5a",.22)+at(540,970,S3({mouth:"smirk",eye:.72,look:[.8,0],brow:9}),1.72)+`<g class="tw" style="transform-origin:790px 560px"><path d="M790 490L806 544L860 560L806 576L790 630L774 576L720 560L774 544z" fill="#fff"/></g>`);
set("j",night()+`<circle cx="830" cy="300" r="90" fill="#fff4cf"/><circle cx="868" cy="280" r="80" fill="#151a45"/>`+mounts(900)+P("M-100 1000H1180V2020H-100z","#23233f",10)+`<g class="road">${Array.from({length:14},(_,i)=>`<rect x="${-200+i*260}" y="1150" width="150" height="20" rx="10" fill="#ffe28a"/>`).join("")}</g>`+at(760,740,L("M0 0V330",INK,26)+P("M-215 -110H215V20H-215z","#1f7a45",9)+T("Каскелен",0,-24,76,"#fff",`text-anchor="middle" font-weight="900"`))+`<g class="car">${at(420,1010,car,1.05)}</g>`);
set("k",shop()+at(545,985,S3({mouth:"grin",up:14,blush:1,l:[-330,200,-300,-60],r:[330,200,300,-60]}),.82));
set("l",full("#0f2a17")+rays(540,760,"#8be31c",.28)+badge("«Дос» сеті",500,375,96,"#fff")+P("M70 1000C200 940 880 940 1010 1000L1060 1240H20z","#8a4a1c",10)+P("M110 1010C240 966 840 966 970 1010L1000 1130H80z","#b46a30",7)+`<g class="it" id="l1">${[0,1,2,3,4,5,6,7].map(i=>at(170+i*62,800,skewer(0),.72,-7+i*2)).join("")}${steam(390,560,.8)}</g><g class="it" id="l2">${at(850,850,cola,.85)}</g><g class="it" id="l3">${at(300,1040,bread,.85)+at(450,1070,bread,.85)}</g><g class="it" id="l4">${at(700,1050,sauce,.95)}</g><g class="it" id="l5">${badge("5 490 тг",500,530,150)}</g>`);
set("m",home()+at(170,760,S1({mouth:"grin",happy:1,eye:0,blush:1}),.74)+at(910,760,S2({mouth:"grin",happy:1,eye:0,soot:1}),.74)+at(540,680,ATA({mouth:"grin",happy:1,eye:0,blush:1}),.78)+at(350,860,MOM({mouth:"grin",happy:1,eye:0,blush:1,r:[250,260,110,150,at(56,-60,skewer(0),.6,20)]}),.8)+at(740,870,SIS({mouth:"open",happy:1,eye:0,blush:1,l:[-250,260,-120,150,at(56,-60,skewer(0),.6,160)]}),.8)+P("M-60 1000C200 950 880 950 1140 1000L1180 2020H-100z","#8a4a1c",10)+at(540,1040,`<ellipse rx="380" ry="80" fill="#fff" stroke="${INK}" stroke-width="10"/>`+[-240,-160,-80,0,80,160,240].map((x,i)=>at(x,-30,skewer(0),.42,80+i*3)).join(""))+steam(540,950,1));
set("n",home()+at(420,900,S3({mouth:"grin",happy:1,blush:1,up:14,r:[330,240,290,-30,at(150,-30,note("510","#ffd45a"),1.15,100)]}),1.35)+badge("+510 тг",500,390,170));
set("o",home()+rays(400,620,"#ffe08a",.2)+at(840,960,S3({look:[-1,-.2],mouth:"smile",blush:1}),1.05)+at(390,900,ATA({talk:1,mouth:"smile",tear:1,look:[1,.1],up:22,r:[330,240,330,150]}),1.3));
set("p",home()+at(520,970,S3({talk:1,mouth:"smirk",look:[0,-.2],up:12,l:[-300,300,-110,190],r:[300,330,240,250]}),1.6));
set("q",home()+at(290,860,ATA({mouth:"shock",up:36,look:[1,.2]}),1.16)+at(850,940,S3({mouth:"grin",blush:1,look:[-1,0],l:[-330,260,-240,80]}),1.08)+badge("6 000?!",500,380,150,"#ffe03a"));
set("r",`<g transform="translate(0 -60)">${shop()}</g>`+`<rect y="690" x="-100" width="1280" height="1400" fill="#0b0c0a" opacity=".86"/>`+`<g font-weight="900" fill="#fff"><g class="it" id="r1">${T("Каскелен",120,800,92,"#8be31c")+T("Наурызбай батыр көшесі, 5а",120,866,47,"#fff")+T("Күнде 11:00 – 00:00",120,928,47,"#ffb422")}</g><g class="it" id="r2">${T("WhatsApp",120,1012,47,"#8be31c")+T("+7 705 237 17 52",120,1082,60,"#fff")+T("+7 771 345 24 08",120,1156,60,"#fff")}</g></g>`);
window.__timelines=window.__timelines||{};const tl=gsap.timeline({paused:true});
CUTS.forEach(([k,a],i)=>{const e=i<CUTS.length-1?CUTS[i+1][1]:DUR,z=i%2?[1.09,1.01]:[1,1.08];
 tl.fromTo("#cam-"+k,{scale:z[0],svgOrigin:"540 760"},{scale:z[1],duration:e-a,ease:"none"},a)});
const pop=(id,t)=>tl.fromTo(id,{opacity:0,scale:.5,transformOrigin:"50% 50%"},{opacity:1,scale:1,duration:.28,ease:"back.out(2)"},t);
pop("#l1",20.47);pop("#l2",21.18);pop("#l3",21.6);pop("#l4",21.96);pop("#l5",23.4);
tl.fromTo("#r1",{opacity:0,y:40},{opacity:1,y:0,duration:.25},34.85);tl.fromTo("#r2",{opacity:0,y:40},{opacity:1,y:0,duration:.25},35.45);
tl.fromTo(".car",{x:-560},{x:90,duration:1.5,ease:"power1.out"},16.85);
tl.fromTo(".bill",{y:-760},{y:0,duration:.45,ease:"bounce.out"},9.35);
// Қалған қимылдың бәрі уақыт функциясы
const $$=s=>[...document.querySelectorAll(s)],cap=document.getElementById("cap"),COL=["#5dff2e","#ffffff","#ffee2e","#35ecff"];
const all=WORDS.flatMap((l,i)=>l.w.map((w,j)=>[w[0],j<l.w.length-1?l.w[j+1][0]:w[1]+.25,w[2]]));
const Q={heads:$$(".head"),al:$$(".al"),ar:$$(".ar"),eye:$$(".eye"),mo:$$(".mo"),mc:$$(".mc"),fl:$$(".fl"),smk:$$(".smk"),st:$$(".steam > path"),rays:$$(".rays"),tw:$$(".tw"),wh:$$(".wh"),road:$$(".road"),neon:$$(".neon"),badge:$$(".badge"),tear:$$(".tear"),man:$$(".man")};
const tr=(a,f)=>a.forEach((e,i)=>e.setAttribute("transform",f(i))),S=Math.sin;
let last=-1;
const draw=()=>{const t=tl.time();
 const wi=t>=34.22?-1:all.findIndex(w=>t>=w[0]-.03&&t<w[1]-.03);
 if(wi!==last){last=wi;cap.textContent=wi<0?"":all[wi][2];cap.style.color=COL[Math.max(0,wi)%4]}
 if(wi>=0){const k=Math.min(1,(t-all[wi][0]+.03)/.1);cap.style.transform=`scale(${.8+.2*k})`}
 const sp=WORDS.find(l=>l.k!=="N"&&l.w.some(w=>t>=w[0]&&t<w[1])),open=sp&&S(t*34)>-.35;
 Q.mo.forEach(e=>e.setAttribute("opacity",open?1:0));Q.mc.forEach(e=>e.setAttribute("opacity",open?0:1));
 tr(Q.man,i=>`translate(0 ${S(t*3.4+i*1.7)*5})`);
 Q.heads.forEach((e,i)=>e.style.transform=`rotate(${S(t*(sp?6:2.6)+i*2.1)*(sp?3.4:2.4)}deg) translateY(${S(t*3.4+i)*4}px)`);
 tr(Q.al,i=>`rotate(${S(t*4+i)*2.2} -188 84)`);tr(Q.ar,i=>`rotate(${S(t*4.4+i*1.3)*2.6} 188 84)`);
 Q.eye.forEach((e,i)=>{const b=(t+.5+(i>>1)*.27)%2.6;e.style.transform=`scaleY(${b<.12?.08:1})`});
 tr(Q.fl,i=>`scale(${1+S(t*17+i*2)*.07} ${1+S(t*21+i*3)*.13}) skewX(${S(t*13+i)*6})`);
 tr(Q.smk,i=>`translate(${S(t*1.6+i*2)*34} ${-((t*70+i*40)%120)})`);
 tr(Q.st,i=>`translate(${S(t*2.4+i)*16} ${-((t*50+i*20)%40)})`);
 Q.rays.forEach(e=>e.style.transform=`rotate(${t*9}deg)`);Q.tw.forEach((e,i)=>e.style.transform=`scale(${.65+.45*S(t*7+i*1.9)}) rotate(${t*30}deg)`);
 tr(Q.wh,()=>`rotate(${t*620})`);tr(Q.road,()=>`translate(${-((t*1300)%260)} 0)`);
 Q.neon.forEach(e=>e.setAttribute("opacity",t<18.6&&t>18.35&&S(t*90)>0?.35:1));
 Q.badge.forEach(e=>e.style.transform=`rotate(-3deg) scale(${1+S(t*7)*.035})`);tr(Q.tear,()=>`translate(0 ${(t*60)%44})`)};
tl.eventCallback("onUpdate",draw);tl.to({},{duration:.01},DUR-.01);draw();
window.__timelines["main"]=tl;
</script></body></html>'''
for a,b in {"%D%":str(D),"%SEC%":sec,"%AUD%":aud,"%W%":json.dumps(W,ensure_ascii=False),"%C%":json.dumps(cuts)}.items(): html=html.replace(a,b)
open('index.html','w').write(html)
