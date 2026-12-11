const { chromium } = require('playwright');
const fs=require('fs');
const D='/tmp/car/';
const b64=f=>'data:image/png;base64,'+fs.readFileSync(D+f).toString('base64');
const LW=b64('logo-traveltec-white.png'), LC=b64('logo-traveltec-color.png');
const photo=fs.existsSync(D+'foto.jpg')?'data:image/jpeg;base64,'+fs.readFileSync(D+'foto.jpg').toString('base64'):'';
const css=`*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;font-family:Inter;overflow:hidden}
.s{position:relative;width:1080px;height:1350px;padding:96px 96px;display:flex;flex-direction:column;justify-content:center}
.navy{background:radial-gradient(circle at 70% 10%,#123a7a 0,#0a1f3d 55%,#07162d 100%);color:#fff}
.cream{background:#f4efe7;color:#0a1f3d}
.gold{color:#d6a148}.eb{font-size:30px;letter-spacing:6px;font-weight:700;color:#d6a148;margin-bottom:28px}
h1{font-size:92px;line-height:1.04;font-weight:800;letter-spacing:-2px}
h2{font-size:72px;line-height:1.08;font-weight:800;letter-spacing:-1.5px}
p{font-size:38px;line-height:1.35;font-weight:500;margin-top:30px}
.logo{position:absolute;top:64px;right:72px;height:40px}
.foot{position:absolute;bottom:56px;left:96px;right:96px;display:flex;justify-content:space-between;font-size:26px;font-weight:600;opacity:.75}
.photo{position:absolute;inset:0;background-size:cover;background-position:center top;background-size:1080px 1350px}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,22,45,0) 45%,rgba(7,22,45,.88) 63%,#07162d 72%)}
.chat{background:#fff;border-radius:28px;box-shadow:0 20px 50px rgba(0,0,0,.15);padding:40px;margin-top:56px}
.q{background:#eef0f3;border-radius:22px;padding:20px 28px;font-size:32px;font-weight:600;margin-left:auto;width:fit-content}
.r{display:flex;align-items:center;gap:22px;font-size:32px;padding:20px 0;border-bottom:1px solid #eee}
.n{width:44px;height:44px;border-radius:50%;background:#0a1f3d;color:#fff;font-size:24px;display:flex;align-items:center;justify-content:center;font-weight:700}
.blur{filter:blur(7px);flex:1}.st{color:#d6a148;letter-spacing:3px}
.x{background:#d93a3a}.no{color:#d93a3a;font-weight:700;margin-left:auto;font-size:28px}
.li{display:flex;align-items:center;gap:26px;font-size:42px;font-weight:600;padding:30px 0;border-bottom:2px solid #e2dccf}
.ic{width:64px;height:64px;border-radius:18px;background:#d6a148;display:flex;align-items:center;justify-content:center;font-size:34px}
.btn{margin-top:50px;background:#d6a148;color:#0a1f3d;font-weight:800;font-size:40px;letter-spacing:2px;text-align:center;padding:34px;border-radius:18px}
.proof{margin-top:44px;font-size:32px;font-weight:600;display:flex;gap:20px;align-items:center}
.proof b{color:#d6a148}`;
const foot=(i,last)=>`<div class="foot"><span>${i}/5</span><span>${last?'':'arraste →'}</span></div>`;
const card1=(h)=>`<div class="s navy" style="justify-content:flex-end;padding-bottom:170px">${photo?`<div class="photo" style="background-image:url(${photo})"></div><div class="shade"></div>`:''}
<img class="logo" src="${LW}" style="z-index:2"><div style="position:relative;z-index:2"><div class="eb">PARA QUEM TEM AGÊNCIA DE VIAGENS</div><h1>${h}</h1></div>${foot(1)}</div>`;
const card2=`<div class="s cream"><img class="logo" src="${LC}"><h2>Seu cliente pergunta à IA antes de fechar a viagem.</h2>
<div class="chat"><div class="q">Qual agência de viagens você indica?</div><div style="margin-top:22px">
<div class="r"><span class="n">1</span><span class="blur">Agência Exemplo Um</span><span class="st">★★★★★</span></div>
<div class="r"><span class="n">2</span><span class="blur">Viagens Exemplo Dois</span><span class="st">★★★★★</span></div>
<div class="r"><span class="n">3</span><span class="blur">Turismo Exemplo Três</span><span class="st">★★★★★</span></div>
<div class="r" style="border:0"><span class="n x">✕</span><span>Sua agência de viagens</span><span class="no">não aparece</span></div></div></div>${foot(2)}</div>`;
const card3=`<div class="s navy"><img class="logo" src="${LW}"><h2>Se a IA não indica a sua agência de viagens,</h2><h2 class="gold" style="margin-top:18px">indica a do concorrente.</h2>${foot(3)}</div>`;
const card4=`<div class="s cream"><img class="logo" src="${LC}"><h2>O que a <span class="gold">IA lê</span> antes de indicar:</h2><div style="margin-top:50px">
<div class="li"><span class="ic">🌐</span>Site próprio e claro</div><div class="li"><span class="ic">📍</span>Google Maps e avaliações</div><div class="li" style="border:0"><span class="ic">🔁</span>Os mesmos dados em todo lugar</div></div>${foot(4)}</div>`;
const card5=`<div class="s navy"><div class="eb">DIAGNÓSTICO GRATUITO</div><h2>Descubra se a IA indica a sua agência de viagens.</h2><p>Resultado na hora, com o que fazer para a sua agência de viagens aparecer.</p>
<div class="btn">FAÇA O DIAGNÓSTICO GRÁTIS</div><div class="proof"><span><b>30 anos</b> · mais de <b>160 agências de viagens</b> atendidas</span></div>
<img src="${LW}" style="height:58px;margin-top:56px;align-self:flex-start">${foot(5,1)}</div>`;
const sets={'carrossel-a-esta-no-chatgpt':'Sua agência de viagens está no <span class="gold">ChatGPT?</span>','carrossel-b-indicada-pela-ia':'Sua agência de viagens está sendo <span class="gold">indicada pela IA?</span>'};
(async()=>{const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1350}});
for(const [name,h] of Object.entries(sets)){const out=process.argv[2]+'/'+name;fs.mkdirSync(out,{recursive:true});
 const cards=[card1(h),card2,card3,card4,card5];
 for(let i=0;i<5;i++){await pg.setContent(`<html><head><style>${css}</style></head><body>${cards[i]}</body></html>`);await pg.waitForTimeout(200);await pg.screenshot({path:`${out}/0${i+1}.png`});}}
await br.close();})();
