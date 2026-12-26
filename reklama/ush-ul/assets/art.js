// Кейіпкерлер мен заттарды салатын функциялар (SVG)
const INK="#24141c";let uid=0;
const P=(d,f,w=8,x="")=>`<path d="${d}" fill="${f}" stroke="${INK}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round" ${x}/>`;
const L=(d,c,w,x="")=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const G=(s,x="")=>`<g ${x}>${s}</g>`;
const at=(x,y,s,k=1,r=0)=>`<g transform="translate(${x} ${y}) scale(${k}) rotate(${r})">${s}</g>`;
const T=(s,x,y,z,f,e="")=>`<text x="${x}" y="${y}" font-size="${z}" fill="${f}" ${e}>${s}</text>`;
// Қол: иықтан алақанға дейін, жең түсі, алақан
function arm(sx,sy,ex,ey,hx,hy,top,skin,trim,hold=""){
 const d=`M${sx} ${sy}Q${ex} ${ey} ${hx} ${hy}`,a=Math.atan2(hy-ey,hx-ex)*57.3;
 return L(d,INK,106)+L(d,top,90)+L(d,"#0002",22,`transform="translate(18 22)"`)+
 at(hx,hy,(trim?P("M-12 -50h30v100h-30z",trim,7):"")+hold+P("M14 -38C44 -52 86 -40 92 -12C98 20 78 44 44 44C24 44 12 36 12 20z",skin,7)+L("M56 -8h30M54 14h30",INK,5)+P("M24 -34C30 -62 58 -66 62 -48C64 -36 46 -26 36 -20",skin,7),1,a)}
function man(o){const id="m"+(++uid),sk=o.skin||"#e9a877",sh=o.shade||"#c97f55",[lx,ly]=o.look||[0,0],b=o.brow||0,op=o.eye??1,W=o.w||1;
 const face="M-104 -262C-112 -160 -104 -92 -62 -44C-36 -16 36 -16 62 -44C104 -92 112 -160 104 -262C96 -330 -96 -330 -104 -262z";
 const old=o.old;
 let t=P(`M${-70*W} -20C${-190*W} 0 ${-222*W} 60 ${-226*W} 150L${-214*W} 1700H${214*W}L${226*W} 150C${222*W} 60 ${190*W} 0 ${70*W} -20z`,o.top);
 t+=`<path d="M${70*W} -10C${190*W} 0 ${222*W} 60 ${226*W} 150L${214*W} 1700H${110*W}L${130*W} 200z" fill="#0003"/>`;
 if(o.kind==="chapan"){t+=P("M-76 -14L-40 1700H40L76 -14C40 40 -40 40 -76 -14z","#f3e3c0",7)+L("M-92 -6L-62 1700M92 -6L62 1700",INK,40)+L("M-92 -6L-62 1700M92 -6L62 1700","#f0b429",27);
  for(let i=0;i<6;i++)for(const s of[-1,1])t+=L(`M${s*(88-i*3)} ${70+i*110}c-16 -22 16 -22 0 0c16 22 -16 22 0 0`,"#9c1f2e",7);t+=L("M-222 520H222",INK,64)+L("M-216 520H216","#9c1f2e",50)+P("M-46 488h92v64h-92z","#f0b429",7)}
 if(o.kind==="jacket")t+=P("M-72 -16L-30 1700H30L72 -16C40 34 -40 34 -72 -16z",o.under||"#fff",7)+P("M-76 -20L-128 60L-60 210L-26 90zM76 -20L128 60L60 210L26 90z",o.trim||o.top,7);
 if(o.kind==="suit")t+=P("M-66 -16L0 300L66 -16C36 24 -36 24 -66 -16z","#fff",7)+P("M-20 28h40l-8 34l22 150l-34 50l-34 -50l22 -150z","#c22a3a",6)+P("M-72 -20L-126 70L-10 330L-30 200zM72 -20L126 70L10 330L30 200z",o.trim,7);
 if(o.kind==="apron")t+=P("M-108 150H108L128 1700H-128z","#f4efe2",7)+L("M-100 156L-78 -6M100 156L78 -6",INK,30)+L("M-100 156L-78 -6M100 156L78 -6","#f4efe2",18)+L("M-70 420h140v110h-140z","#c9bfa8",7);
 const neck=P("M-54 -90V-6C-30 30 30 30 54 -6V-90z",sh);
 const ear=s=>P(`M${s*98} -204C${s*140} -232 ${s*152} -176 ${s*132} -146C${s*122} -128 ${s*104} -132 ${s*96} -140z`,sk,7)+L(`M${s*114} -192q${s*16} 14 ${s*2} 34`,sh,7);
 let h=ear(-1)+ear(1)+P(face,sk)+`<clipPath id="${id}"><path d="${face}"/></clipPath><path clip-path="url(#${id})" d="M34 -330C80 -240 70 -110 6 -20H140V-330z" fill="${sh}" opacity=".42"/>`;
 if(o.blush)h+=`<ellipse cx="-62" cy="-126" rx="24" ry="14" fill="#e8564a" opacity=".4"/><ellipse cx="62" cy="-126" rx="24" ry="14" fill="#e8564a" opacity=".4"/>`;
 // Көз
 for(const s of[-1,1]){const cx=s*46,ry=34*op;h+=op<.12?L(`M${cx-28} -186q28 ${o.happy?-28:18} 56 0`,INK,9):
  `<g class="eye" style="transform-box:fill-box;transform-origin:50% 60%"><ellipse cx="${cx}" cy="-188" rx="30" ry="${ry}" fill="#fff" stroke="${INK}" stroke-width="7"/><circle cx="${cx+lx*13}" cy="${-186+ly*12}" r="14" fill="${INK}"/><circle cx="${cx+lx*13+5}" cy="${-192+ly*12}" r="5" fill="#fff"/></g>`+(op<.8?L(`M${cx-30} ${-188-ry*.5}q30 -14 60 0`,INK,12):"");
  h+=L(`M${cx-34} ${-240-(s<0?-b*.4:b)*1}Q${cx} ${-262-(o.up||0)} ${cx+34} ${-240-(s<0?b:-b*.4)}`,o.browC||o.hair||"#eee",old?20:17)}
 h+=P("M-8 -178C-14 -150 -34 -138 -24 -122C-12 -110 18 -110 26 -122C34 -136 14 -148 10 -176",sk,7);
 if(old)h+=L("M-88 -160q10 12 24 10M88 -160q-10 12 -24 10M-40 -284q40 -12 80 0M-30 -268q30 -8 60 0",sh,6);
 if(o.beard)h+=P("M-106 -156C-116 -60 -88 40 0 84C88 40 116 -60 106 -156C84 -110 50 -108 0 -108C-50 -108 -84 -110 -106 -156z",o.beard)+L("M-60 -30Q-40 24 -10 48M50 -36Q40 14 20 44M0 -10V56","#0002",8);
 const my=o.beard?-72:-78;
 const M={smile:L(`M-42 ${my}Q0 ${my+34} 42 ${my-4}`,INK,9),smirk:L(`M-30 ${my+6}Q14 ${my+18} 48 ${my-20}`,INK,9)+L(`M44 ${my-28}q14 4 14 16`,INK,6),flat:L(`M-30 ${my+4}H30`,INK,9),
  frown:L(`M-38 ${my+16}Q0 ${my-18} 38 ${my+16}`,INK,9),
  grin:P(`M-54 ${my-14}Q0 ${my+4} 54 ${my-14}Q44 ${my+44} 0 ${my+44}Q-44 ${my+44} -54 ${my-14}z`,"#fff",7)+L(`M-46 ${my+14}Q0 ${my+26} 46 ${my+14}`,"#24141c55",4),
  open:P(`M-40 ${my-14}Q0 ${my-24} 40 ${my-14}Q42 ${my+48} 0 ${my+48}Q-42 ${my+48} -40 ${my-14}z`,"#5d1420",7)+`<path d="M-30 ${my-12}Q0 ${my-19} 30 ${my-12}L26 ${my+2}H-26z" fill="#fff"/><ellipse cx="0" cy="${my+34}" rx="22" ry="11" fill="#e2606a"/>`,
  shock:P(`M-34 ${my-16}Q0 ${my-34} 34 ${my-16}Q48 ${my+76} 0 ${my+80}Q-48 ${my+76} -34 ${my-16}z`,"#5d1420",7)+`<ellipse cx="0" cy="${my+58}" rx="22" ry="14" fill="#e2606a"/>`};
 if(o.talk)h+=`<g class="mc">${M[o.mouth||"smile"]}</g><g class="mo" opacity="0">${M.open}</g>`;else h+=M[o.mouth||"smile"];
 if(o.must)h+=P("M0 -112C-30 -128 -84 -112 -104 -70C-70 -84 -34 -80 0 -96C34 -80 70 -84 104 -70C84 -112 30 -128 0 -112z",o.must,7);
 // Шаш
 const H={quiff:"M-112 -196C-134 -300 -104 -366 -20 -372C44 -402 126 -366 118 -290C122 -250 114 -214 108 -196C102 -240 92 -262 72 -278C20 -258 -40 -268 -78 -284C-100 -262 -104 -230 -112 -196z",
  slick:"M-110 -190C-126 -290 -110 -352 0 -354C110 -352 126 -290 110 -190C104 -250 80 -290 26 -302C-34 -300 -98 -272 -110 -190z",
  mess:"M-112 -186C-150 -220 -140 -262 -128 -276C-160 -300 -122 -338 -100 -334C-104 -378 -50 -376 -36 -362C-16 -402 32 -392 40 -364C76 -388 112 -356 104 -328C146 -324 144 -280 128 -264C148 -236 128 -204 110 -186C108 -230 96 -254 78 -272L52 -246L28 -280L0 -250L-26 -282L-52 -248L-78 -274C-98 -250 -106 -226 -112 -186z",
  bob:"M-116 -40C-160 -140 -150 -360 0 -364C150 -360 160 -140 116 -40C92 -60 104 -200 84 -262C40 -244 -20 -250 -60 -286C-104 -220 -92 -60 -116 -40z"};
 if(o.style)h+=P(H[o.style],o.hair)+(o.style!=="bob"?L("M-60 -334Q0 -356 64 -330","#fff4",9):"");
 if(o.hat==="kalpak")h+=P("M-118 -262C-104 -400 -56 -480 0 -500C56 -480 104 -400 118 -262C60 -286 -60 -286 -118 -262z","#f6f0e2")+P("M-140 -246C-130 -296 -60 -318 0 -318C60 -318 130 -296 140 -246C80 -274 -80 -274 -140 -246z","#2c3550")+L("M0 -498V-324",INK,6)+L("M-56 -350c-26 -46 24 -66 18 -30M56 -350c26 -46 -24 -66 -18 -30M0 -400c-26 -30 26 -30 0 0","#2c3550",9)+`<circle cx="0" cy="-502" r="13" fill="#9c1f2e" stroke="${INK}" stroke-width="6"/>`;
 if(o.hat==="scarf")h+=P("M-104 -150C-150 -330 -90 -372 0 -374C90 -372 150 -330 104 -150C120 -60 70 -4 0 20C-70 -4 -120 -60 -104 -150C-94 -70 -50 -22 0 -22C50 -22 94 -70 104 -150C104 -250 70 -290 0 -292C-70 -290 -104 -250 -104 -150z",o.hatC||"#fff");
 if(o.soot)h+=`<g fill="#1c1416" opacity=".72"><path d="M-96 -240Q-60 -280 -30 -230Q-50 -200 -92 -190zM30 -130Q80 -160 96 -110Q70 -60 36 -84zM-70 -100Q-40 -120 -30 -80Q-50 -50 -76 -74zM20 -290Q70 -300 80 -262Q50 -250 24 -264z"/></g>`;
 if(o.tear)h+=`<g class="tear"><path d="M-74 -150c-16 28 -14 42 0 42s16 -14 0 -42zM74 -150c-16 28 -14 42 0 42s16 -14 0 -42z" fill="#8fdcff" stroke="${INK}" stroke-width="5"/></g>`;
 const A=(a,s)=>a?arm(s*188*W,84,a[0],a[1],a[2],a[3],o.sleeve||o.top,sk,o.cuff,a[4]||""):"";
 return G(t+(o.back?"":"")+neck+G(h,`class="head" style="transform-origin:0px -20px"`)+G(A(o.l,-1),`class="al"`)+G(A(o.r,1),`class="ar"`),`class="man ${o.id||""}"`)}
// Кейіпкерлер
const ATA=x=>man({top:"#23569b",kind:"chapan",cuff:"#f0b429",hat:"kalpak",beard:"#f1ede4",must:"#fffdf6",browC:"#fffdf6",hair:"#eee",old:1,skin:"#dd9a6b",shade:"#b06a45",w:1.1,id:"ata",...x});
const S1=x=>man({top:"#5b2a86",trim:"#451c69",kind:"suit",cuff:"#fff",hair:"#1f1a2b",style:"slick",must:"",w:1.12,...x});
const S2=x=>man({top:"#d8662b",kind:"apron",hair:"#6b3517",style:"mess",w:1.05,...x});
const S3=x=>man({top:"#1f7a45",trim:"#17613a",under:"#ffd45a",kind:"jacket",cuff:"#ffd45a",hair:"#1d1716",style:"quiff",...x});
const MOM=x=>man({top:"#a62a4c",hair:"#40231a",hat:"scarf",hatC:"#fff3dc",skin:"#f0b487",w:.9,...x});
const SIS=x=>man({top:"#e2a21c",hair:"#231a22",style:"bob",skin:"#f3bd92",w:.82,...x});
// Заттар
const note=(s="1000",c="#6fc06a")=>P("M-90 -46H90V46H-90z",c,7)+L("M-76 -32H76V32H-76z","#ffffff88",5)+`<circle r="25" fill="#ffffff55"/>`+T(s,0,15,40,INK,`text-anchor="middle" font-weight="900"`);
const cash=(n=6)=>Array.from({length:n},(_,i)=>`<g transform="rotate(${-40+i*80/(n-1)}) translate(0 -120) rotate(90)">${note("1000",i%2?"#6fc06a":"#7fcbd6")}</g>`).join("");
const chunk=(x,y,c,k)=>P(`M${x-46} ${y-30}C${x-30} ${y-50} ${x+30} ${y-46} ${x+44} ${y-26}C${x+54} ${y} ${x+46} ${y+32} ${x+24} ${y+38}C${x-10} ${y+46} ${x-46} ${y+36} ${x-50} ${y+10}z`,c,7)+(k?"":L(`M${x-26} ${y-20}q20 -10 40 0`,"#ffd9a8",7)+L(`M${x-28} ${y+14}l22 -20M${x+2} ${y+20}l22 -20`,"#5a2412",8));
const skewer=(burnt,n=4)=>{const c=burnt?["#231d20","#2e2629","#1b1618","#292124"]:["#c4632b","#a94d1f","#d0722f","#b5561f"];let s=L("M0 -290V250",INK,20)+L("M0 -290V250","#cfd6dc",9)+L("M0 250c-30 24 0 52 14 26",INK,14);for(let i=0;i<n;i++){s+=chunk(0,-215+i*96,c[i%4],burnt);if(!burnt&&i<n-1)s+=P(`M-40 ${-168+i*96}q40 -14 80 0q-40 18 -80 0z`,i%2?"#7ac043":"#f3e6f2",6)}return s};
const steam=(x,y,k=1)=>`<g class="steam" transform="translate(${x} ${y}) scale(${k})">`+[-60,0,60].map(q=>L(`M${q} 0c-40 -50 40 -80 0 -130c-34 -44 24 -70 0 -110`,"#fff",20,`opacity=".42"`)).join("")+"</g>";
const flame=(x,y,k)=>`<g transform="translate(${x} ${y}) scale(${k})"><g class="fl">${P("M0 0C-90 -10 -100 -100 -50 -160C-46 -120 -20 -120 -16 -150C-20 -220 10 -260 40 -300C36 -230 100 -190 100 -100C100 -30 60 0 0 0z","#ff6a1c",8)}<path d="M4 -8C-46 -14 -50 -70 -20 -106C-10 -80 10 -90 14 -130C40 -110 62 -80 58 -50C54 -20 36 -8 4 -8z" fill="#ffd23e"/></g></g>`;
const smoke=(x,y,r,c)=>`<circle class="smk" cx="${x}" cy="${y}" r="${r}" fill="${c}" opacity=".8"/>`;
const cola=P("M-52 -250H52L60 -170C84 -140 88 -100 88 -60V190Q88 214 64 214H-64Q-88 214 -88 190V-60C-88 -100 -84 -140 -60 -170z","#3a1512")+P("M-88 -30H88V110H-88z","#d8212e",7)+P("M-44 -300H44V-250H-44z","#d8212e",7)+T("КОЛА",0,60,54,"#fff",`text-anchor="middle" font-weight="900"`)+L("M-60 -80V-130M-62 140V180","#fff8",14);
const bread=P("M-150 0C-160 -90 -80 -112 0 -112C80 -112 160 -90 150 0C150 60 -150 60 -150 0z","#e0a04c")+P("M-86 -30C-80 -66 80 -66 86 -30C80 4 -80 4 -86 -30z","#c57f30",6)+`<g fill="#fff3d0"><circle cx="-40" cy="-32" r="6"/><circle cx="0" cy="-42" r="6"/><circle cx="42" cy="-30" r="6"/><circle cx="4" cy="-18" r="6"/></g>`;
const sauce=P("M-80 -30H80L62 60Q0 84 -62 60z","#fff",8)+`<ellipse cy="-30" rx="80" ry="26" fill="#c9281c" stroke="${INK}" stroke-width="8"/>`+L("M-40 -36q30 -10 60 0","#ff8d74",7);
// Көріністердің түбі
const grad=(id,a)=>`<linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1">${a.map(([o,c])=>`<stop offset="${o}" stop-color="${c}"/>`).join("")}</linearGradient>`;
const full=f=>`<rect x="-100" y="-100" width="1280" height="2120" fill="${f}"/>`;
const rays=(x,y,c,o=.2)=>`<g class="rays" style="transform-origin:${x}px ${y}px" opacity="${o}">`+Array.from({length:14},(_,i)=>`<path d="M${x} ${y}L${x+2200*Math.cos(i*.4488)} ${y+2200*Math.sin(i*.4488)}L${x+2200*Math.cos(i*.4488+.22)} ${y+2200*Math.sin(i*.4488+.22)}z" fill="${c}"/>`).join("")+"</g>";
const orn=(x,y,k,c)=>at(x,y,L("M0 60V-10C0 -60 -70 -60 -70 -14C-70 20 -30 20 -30 -8M0 -10C0 -60 70 -60 70 -14C70 20 30 20 30 -8M-36 60H36",c,13),k);
const home=()=>grad("gh",[[0,"#4a1626"],[.6,"#8a2f33"],[1,"#5a1d28"]])+full("url(#gh)")+
 P("M130 180H950V1000H130z","#b23a34",10)+P("M170 220H910V960H170z","#d9973a",7)+P("M205 255H875V925H205z","#7d1f33",7)+[[300,380],[540,380],[780,380],[300,620],[780,620],[300,840],[540,840],[780,840]].map(q=>orn(...q,1.05,"#f0c25a")).join("")+
 P("M-100 1250H1180V2020H-100z","#6b3a22",10)+L("M-100 1400H1180M-100 1580H1180M-100 1780H1180","#54290f",8)+
 `<radialGradient id="gl"><stop offset="0" stop-color="#ffcf6b" stop-opacity=".55"/><stop offset="1" stop-color="#ffcf6b" stop-opacity="0"/></radialGradient><circle cx="540" cy="620" r="900" fill="url(#gl)"/>`;
const stars=(n,m)=>Array.from({length:n},(_,i)=>`<circle cx="${(i*397.7)%1080}" cy="${(i*241.3)%m}" r="${2+(i*7)%4}" fill="#fff" opacity="${.35+(i%5)*.13}"/>`).join("");
const night=()=>grad("gn",[[0,"#0c1238"],[.6,"#2b2a68"],[1,"#7a4377"]])+full("url(#gn)")+stars(70,900);
const mounts=y=>P(`M-100 ${y}L120 ${y-240}L230 ${y-130}L420 ${y-380}L600 ${y-170}L760 ${y-310}L960 ${y-120}L1180 ${y-260}V${y+300}H-100z`,"#39406f",8)+`<path d="M420 ${y-374}L345 ${y-272}L395 ${y-285}L430 ${y-245}L470 ${y-285}L505 ${y-275}zM760 ${y-304}L700 ${y-240}L755 ${y-250}L815 ${y-232}zM120 ${y-234}L66 ${y-172}L120 ${y-184}L172 ${y-182}z" fill="#eef2ff"/>`;
const car=P("M-330 40C-340 -40 -300 -60 -210 -66L-130 -170C-110 -196 -90 -200 -40 -200H90C130 -200 150 -188 176 -160L240 -70C310 -60 340 -30 336 40z","#d9302f",10)+P("M-172 -74L-104 -162H-22V-74zM10 -74V-162H92C116 -162 124 -154 140 -134L186 -74z","#9fdcf2",8)+L("M-6 -60V36M-300 -20H320","#8d1a1e",7)+`<path d="M310 -40L900 -120V120L310 20z" fill="#ffe98a" opacity=".35"/>`+P("M296 -44h36v44h-36z","#fff2a8",7)+[-190,200].map(x=>`<g transform="translate(${x} 44)"><g class="wh"><circle r="66" fill="#26222a" stroke="${INK}" stroke-width="8"/><circle r="32" fill="#c9ced6" stroke="${INK}" stroke-width="7"/>${L("M-28 0H28M0 -28V28",INK,7)}</g></g>`).join("");
const shop=()=>night()+P("M-100 460H1180V1240H-100z","#1b1d20",10)+Array.from({length:32},(_,i)=>L(`M${-90+i*40} 700V1240`,"#101214",7)).join("")+P("M-100 400H1180V690H-100z","#0d0f10",10)+
 `<g class="neon">${L("M-100 416H1180M-100 640H1180M-100 672H1180","#36ff3a",26,`opacity=".28"`)+L("M-100 416H1180M-100 640H1180M-100 672H1180","#b6ffa0",8)}
 <g font-weight="900" text-anchor="middle">${T("МАРИНАД",540,535,132,"#8be31c",`stroke="#8be31c55" stroke-width="16" paint-order="stroke"`)+`<text x="540" y="614" font-size="58" fill="#fff">ШАШЛЫК ОТ <tspan fill="#8be31c">300 ТГ</tspan></text>`}</g></g>`+
 P("M70 760H400V1240H70z","#ffe3a0",9)+P("M680 760H1010V1130H680z","#ffe3a0",9)+L("M54 744H416V1240M54 744V1240M664 744H1026V1146H664z","#ffb422",12)+L("M235 760V1240M845 760V1130M70 990H400",INK,9)+
 at(770,1000,skewer(0),.38,20)+at(850,1000,skewer(0),.38,20)+at(930,1000,skewer(0),.38,20)+P("M-100 1240H1180V2020H-100z","#cfd6ea",10)+`<path d="M60 1250H420L560 2020H-160z" fill="#ffd98a" opacity=".6"/>`;
