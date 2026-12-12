import json, subprocess
CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1600px;height:840px;font-family:Inter,sans-serif;overflow:hidden}
.bg{position:relative;width:1600px;height:840px;background:radial-gradient(1200px 700px at 85% 40%,#123a78 0%,#0a2654 40%,#041633 100%);color:#fff;display:flex;align-items:center;padding:0 90px}
.glow{position:absolute;right:120px;top:120px;width:620px;height:620px;border-radius:50%;background:radial-gradient(circle,rgba(232,180,106,.22),rgba(232,180,106,0) 65%)}
.logo{position:absolute;left:90px;top:64px;height:44px}
.txt{width:760px;position:relative;z-index:2}
.kick{font-size:22px;letter-spacing:4px;font-weight:700;color:#E8B46A;text-transform:uppercase;margin-bottom:26px}
h1{font-size:62px;line-height:1.1;font-weight:800;letter-spacing:-1px}
h1 em{font-style:normal;color:#E8B46A}
.vis{position:absolute;right:90px;top:50%;transform:translateY(-50%);width:600px;z-index:2}
.card{background:#F4EFE6;color:#0b1f3f;border-radius:22px;padding:30px 32px;box-shadow:0 30px 80px rgba(0,0,0,.45)}
.row{display:flex;align-items:center;gap:16px;padding:14px 0;border-bottom:1px solid #e0d8c9;font-size:24px}
.row:last-child{border-bottom:0}
.n{width:34px;height:34px;border-radius:50%;background:#0b1f3f;color:#fff;font-size:18px;font-weight:700;display:flex;align-items:center;justify-content:center;flex:none}
.blur{filter:blur(5px);flex:1}
.stars{color:#E0A040;letter-spacing:3px}
.x{width:34px;height:34px;border-radius:50%;background:#d9363e;color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center;flex:none}
.ok{width:34px;height:34px;border-radius:8px;background:#2e9e5b;color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center;flex:none}
.box{width:34px;height:34px;border-radius:8px;border:3px solid #b9ad97;flex:none}
.q{background:#e4ddd0;border-radius:16px;padding:12px 18px;font-size:22px;font-weight:600;margin-left:auto;width:fit-content;margin-bottom:14px}
.red{color:#d9363e;font-weight:700;font-size:20px;margin-left:auto}
.btn{background:#E8B46A;color:#0b1f3f;font-weight:800;text-align:center;border-radius:12px;padding:16px;font-size:22px;letter-spacing:1px;margin-top:16px}
.field{background:#fff;border-radius:10px;height:50px;margin-top:12px;display:flex;align-items:center;padding:0 16px;color:#8a8170;font-size:20px}
.wa{background:#0b141a;border-radius:22px;padding:24px;box-shadow:0 30px 80px rgba(0,0,0,.45)}
.bub{max-width:78%;padding:14px 18px;border-radius:14px;font-size:22px;margin:10px 0;line-height:1.3}
.in{background:#202c33;color:#e9edef}
.out{background:#005c4b;color:#e9edef;margin-left:auto}
.t{display:block;font-size:15px;color:#9fb0b8;text-align:right;margin-top:6px}
.big{font-size:120px;font-weight:900;color:#E8B46A;line-height:1}
"""
LOGO = '<img class="logo" src="logo.png">'
def chat_ia():
    rows=''.join(f'<div class="row"><div class="n">{i}</div><div class="blur">Agência de Viagens Exemplo</div><span class="stars">★★★★★</span></div>' for i in (1,2,3))
    return f'<div class="card"><div class="q">Qual agência de viagens você indica na minha cidade?</div>{rows}<div class="row"><div class="x">✕</div><div>Sua agência de viagens</div><span class="red">não aparece</span></div></div>'
def erros():
    it=['Sem site próprio','Google Maps desatualizado','Dados diferentes em cada lugar']
    rows=''.join(f'<div class="row"><div class="x">✕</div><div>{t}</div></div>' for t in it)
    return f'<div class="card"><div class="big">160+</div><div style="font-size:24px;font-weight:600;margin:8px 0 10px">agências de viagens atendidas</div>{rows}</div>'
def checklist(itens):
    rows=''.join(f'<div class="row"><div class="{"ok" if ok else "box"}">{"✓" if ok else ""}</div><div>{t}</div></div>' for t,ok in itens)
    return f'<div class="card">{rows}</div>'
def site_form():
    return '<div class="card" style="padding:0;overflow:hidden"><div style="background:#0b1f3f;height:44px;display:flex;gap:8px;align-items:center;padding:0 18px"><i style="width:12px;height:12px;border-radius:50%;background:#E8B46A"></i><i style="width:12px;height:12px;border-radius:50%;background:#fff6"></i><i style="width:12px;height:12px;border-radius:50%;background:#fff6"></i></div><div style="padding:26px 30px"><div style="font-size:28px;font-weight:800">Peça sua cotação</div><div class="field">Destino</div><div class="field">Data da viagem</div><div class="field">WhatsApp</div><div class="btn">QUERO MINHA COTAÇÃO</div></div></div>'
def precos():
    c=lambda a,b,c2:f'<div class="card" style="flex:1;text-align:center"><div style="font-size:22px;letter-spacing:3px;font-weight:700;color:#9C6322">{a}</div><div style="font-size:46px;font-weight:900;white-space:nowrap;margin:14px 0 6px">{b}</div><div style="font-size:22px">{c2}</div></div>'
    return '<div style="display:flex;gap:24px">'+c('COMPRAR','R$ 1.600','em até 4x sem juros')+c('ALUGAR','R$ 270','por mês')+'</div>'
def google():
    return '<div class="card"><div style="background:#fff;border-radius:40px;padding:16px 24px;font-size:24px;display:flex;gap:14px;align-items:center;box-shadow:0 2px 8px #0002">🔍 <span>nome da sua agência de viagens</span></div><div style="margin-top:22px;font-size:18px;color:#3d6b3d">suaagenciadeviagens.com.br</div><div style="font-size:28px;color:#1a3fa0;font-weight:600;margin:4px 0">Sua Agência de Viagens · Pacotes e cotações</div><div style="font-size:20px;color:#555">★★★★★ 4,9 · Aberto agora · WhatsApp</div></div>'
def wa_demora():
    return '<div class="wa"><div class="bub in">Oi! Quanto fica um pacote para Gramado em julho, para 2 pessoas?<span class="t">09:12</span></div><div class="bub out">Oi! Vou montar sua cotação 😊<span class="t">16:40 ✓✓</span></div><div class="bub in">Obrigada, mas já fechei com outra agência de viagens.<span class="t">16:41</span></div></div>'
def wa_ia():
    return '<div class="wa"><div class="bub in">Oi! Quero ir para Portugal em maio, somos 4.<span class="t">22:47</span></div><div class="bub out">Boa noite! Que viagem linda. Quantos dias e de qual cidade vocês saem?<span class="t">22:47 ✓✓</span></div><div class="card" style="padding:18px 22px;margin-top:14px"><div style="font-size:18px;letter-spacing:2px;font-weight:700;color:#9C6322">LEAD QUALIFICADO</div><div style="font-size:22px;margin-top:6px">Portugal · maio · 4 pessoas → vendedor</div></div></div>'
def passos():
    it=[('1','Google Maps e site próprio'),('2','Instagram com constância'),('3','Anúncio só depois')]
    rows=''.join(f'<div class="row"><div class="n">{a}</div><div>{b}</div></div>' for a,b in it)
    return f'<div class="card"><div style="font-size:24px;font-weight:800;margin-bottom:8px">Pouca verba? Comece por aqui:</div>{rows}</div>'
def confianca():
    return '<div class="card"><div style="display:flex;gap:18px;align-items:center"><div style="width:76px;height:76px;border-radius:50%;background:#0b1f3f;color:#E8B46A;font-size:34px;font-weight:800;display:flex;align-items:center;justify-content:center">AV</div><div><div style="font-size:28px;font-weight:800">Sua Agência de Viagens</div><div class="stars" style="font-size:22px">★★★★★ <span style="color:#0b1f3f;letter-spacing:0">4,9 no Google</span></div></div></div>'+checklist([('Site com CNPJ e CADASTUR',True),('Avaliações de clientes',True),('Endereço e WhatsApp oficiais',True)])[18:-6]+'</div>'

posts=[
 ('01-chatgpt-indica','Diagnóstico gratuito','O que o <em>ChatGPT</em> responde quando pedem uma agência de viagens na sua cidade?',chat_ia()),
 ('02-erros-160-agencias','Dados da Travel Tec','<em>7 erros digitais</em> que afastam clientes da agência de viagens',erros()),
 ('03-abrir-agencia','Começando do zero','Como abrir uma agência de viagens: o <em>checklist digital</em>',checklist([('CNPJ ativo',True),('CADASTUR',True),('Site próprio',False),('Google Maps',False),('WhatsApp Business',False)])),
 ('04-home-office','Agente de viagens em home office','Como passar <em>confiança</em> sem loja física',confianca()),
 ('05-site-que-gera-cotacao','Site para agência de viagens','O site que <em>gera cotação</em>, não só fica bonito',site_form()),
 ('06-quanto-custa-site','Site para agência de viagens','Quanto custa um site: <em>comprar ou alugar?</em>',precos()),
 ('07-marketing-pouca-verba','Marketing para agência de viagens','Marketing com <em>pouca verba</em>: o que fazer primeiro',passos()),
 ('08-nome-agencia','Nome da agência de viagens','Um nome que o cliente <em>encontra no Google</em>',google()),
 ('09-demora-whatsapp','Atendimento no WhatsApp','Quanto custa <em>demorar</em> para responder o cliente',wa_demora()),
 ('10-agente-ia-whatsapp','Agente de IA no WhatsApp','O que um <em>agente de IA</em> faz (e o que não faz) na agência de viagens',wa_ia()),
]
for slug,k,t,v in posts:
    html=f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="bg"><div class="glow"></div>{LOGO}<div class="txt"><div class="kick">{k}</div><h1>{t}</h1></div><div class="vis">{v}</div></div></body></html>'
    open(f'/tmp/capas/{slug}.html','w').write(html)
json.dump([p[0] for p in posts],open('/tmp/capas/slugs.json','w'))
