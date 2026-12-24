# -*- coding: utf-8 -*-
"""Gera os PDFs (1080x1350, padrão dos checklists da Recria). Uso: python3 build.py"""
import base64
import pathlib
import re
import subprocess
import tempfile

import extra
from conteudo import C

AQUI = pathlib.Path(__file__).resolve().parent
SAIDA = AQUI / "pdf"


def b64(p):
    return base64.b64encode((AQUI / p).read_bytes()).decode()


def fontes():
    css = ""
    for arq, fam in (("lora-latin", "Lora"), ("playfair-display-latin", "Playfair Display")):
        for peso in (400, 700):
            for estilo in ("normal", "italic"):
                css += (f"@font-face{{font-family:'{fam}';font-weight:{peso};font-style:{estilo};"
                        f"src:url(data:font/woff2;base64,{b64(f'fonts/{arq}-{peso}-{estilo}.woff2')})}}")
    return css


CSS = """
@page{size:1080px 1350px;margin:0}
*{margin:0;padding:0;box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{width:1080px;font-family:'Lora',serif}
.pg{width:1080px;height:1350px;position:relative;overflow:hidden;padding:190px 90px 0;page-break-after:always}
.dark{background:radial-gradient(ellipse 900px 700px at 10% 0,#2a2215 0,#0b0b0b 70%) #0b0b0b;color:#f4efe6}
.light{background:#f6f2ea;color:#1a1712}
.ic{position:absolute;left:74px;top:46px;width:84px}
.eb{font-size:23px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:#9c7a2e;margin-bottom:14px}
.dark .eb{color:#c9a24e}
h2{font-family:'Playfair Display';font-size:58px;line-height:1.1;margin-bottom:26px}
h1 em,h2 em{color:#9c7a2e}.dark h1 em,.dark h2 em{color:#e4c988}
p{font-size:28px;line-height:1.48;margin-bottom:18px}
.rod{position:absolute;left:90px;right:90px;bottom:40px;display:flex;justify-content:space-between;font-size:19px;color:#a68c55}
.light .item{border-color:#ddd0b4}.light .item b{color:#9c7a2e}
h3{font-family:'Playfair Display';font-size:44px;line-height:1.2;margin:0 0 30px}
.aviso{margin-top:14px;border:2px dashed #c9a24e;padding:10px 20px;font-size:22px;line-height:1.4}
.botao{display:block;margin-top:44px;background:#c9a24e;color:#0b0b0b;text-align:center;font-weight:700;font-size:34px;padding:30px;text-decoration:none}
.sum{display:flex;gap:26px;padding:12px 0;border-bottom:1px solid #3a3222;font-size:27px}.sum b{color:#c9a24e;font-family:'Playfair Display';flex:none}
.passo{display:flex;gap:30px;margin-bottom:34px}.passo>b{flex:none;width:72px;height:72px;border-radius:50%;background:#c9a24e;color:#0b0b0b;text-align:center;line-height:72px;font-size:32px}
.passo strong{display:block;font-family:'Playfair Display';font-size:36px;color:#e4c988}.passo span{font-size:28px}
.sinal{border-left:6px solid #c9a24e;background:#fff;padding:22px 28px;margin-bottom:18px;font-size:28px;line-height:1.4}
.ad{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-bottom:16px}.ad span{padding:20px 22px;font-size:26px;line-height:1.35;border:1px solid #3a3222}
.ad span+span{background:#1b1710;border-color:#c9a24e;color:#e4c988}.ad.topo span{border:0;background:none;font-weight:700;letter-spacing:.1em;text-transform:uppercase;font-size:22px;padding:0 22px;color:#c9a24e}
.mito{padding:22px 0;border-bottom:1px solid #ddd0b4}.mito s{display:block;font-family:'Playfair Display';font-size:32px;color:#9c7a2e;margin-bottom:8px}.mito span{font-size:27px;line-height:1.4}
.perg{margin-bottom:34px}.perg span{font-size:29px;line-height:1.4}.perg u{display:block;height:58px;border-bottom:2px solid #6b5628;text-decoration:none}
img.peca{display:block;width:680px;height:680px;margin:0 auto 26px;border:2px solid #c9a24e}
img.peca.tela{width:460px;height:685px;object-fit:cover;object-position:top}
ul.faz li{font-size:25px;padding:8px 0;border:0}ul.faz li i{width:14px;height:14px;background:#c9a24e;margin-top:11px}
.light .item{border-color:#ddd0b4}
.capa{padding-top:200px}.capa .logo{width:300px;display:block;margin-bottom:50px}
.capa.lista{padding-top:90px}.capa.lista .logo{width:260px;margin-bottom:40px}
h1{font-family:'Playfair Display';font-size:88px;line-height:1.07;margin-bottom:30px}
h1 em{display:block}
.capa .sub{font-size:34px;line-height:1.5;max-width:840px}
.fio{width:180px;height:3px;background:#c9a24e;margin:44px 0 28px}
.arroba a{color:inherit}
.arroba{font-size:23px;color:#e4c988}
.capa .dentro{margin-top:36px;border:1px solid #6b5628;background:#14120e;padding:26px 32px 14px}
.dentro b{display:block;font-family:'Playfair Display';font-size:30px;color:#e4c988;margin-bottom:6px}
.capa .dentro li{font-size:26px;border:0;padding:9px 0}
.dentro li i{width:14px;height:14px;background:#c9a24e;margin-top:11px}
.box{border:1px solid #6b5628;border-left:6px solid #c9a24e;background:#0f0e0c;color:#e4c988;
 font-family:'Playfair Display';font-style:italic;font-size:28px;line-height:1.45;padding:24px 30px;margin-top:22px}
.dark .box{background:#1b1710}
.graf{margin-top:14px}.graf h3{font-family:'Playfair Display';font-size:30px;margin-bottom:20px}
.linha{display:flex;align-items:center;gap:18px;margin-bottom:14px;font-size:24px}
.linha .r{width:250px;font-weight:700}.linha .t{flex:1;display:flex;align-items:center;gap:14px}
.linha .b{height:38px;background:#c9a24e;min-width:8px}.linha .v{font-weight:700;color:#7d6121}
.num{display:flex;align-items:center;gap:30px;border-top:1px solid #dccb9f;padding:14px 0}
.num b{font-family:'Playfair Display';font-size:74px;color:#9c7a2e;min-width:250px;flex:none;white-space:nowrap}
.num span{font-size:26px;line-height:1.4}
.fonte{position:absolute;left:90px;right:90px;bottom:88px;font-size:18px;line-height:1.45;color:#7c735f}
.item{border-bottom:1px solid #2f2a1f;padding:17px 0}
.item b{display:block;font-family:'Playfair Display';font-size:31px;color:#e4c988;margin-bottom:4px}
.item span{font-size:25px;line-height:1.4}
ul{list-style:none}
li{display:flex;gap:20px;font-size:27px;line-height:1.38;padding:13px 0;border-bottom:1px solid #e3d8bd}
li i{flex:none;width:30px;height:30px;border:2px solid #c9a24e;margin-top:3px}
.cam{border:1px solid #6b5628;background:#14120e;padding:20px 28px;margin-bottom:16px}
.cam b{display:block;font-family:'Playfair Display';font-size:31px;color:#e4c988;margin-bottom:4px}
.cam span{font-size:24px;line-height:1.4;display:block}
.contato{background:#c9a24e;color:#14110b;padding:26px 32px;margin-top:22px;font-size:25px;line-height:1.6}
.contato strong{font-family:'Playfair Display';font-size:33px;display:block}
.contato a{color:#14110b;font-weight:700}
"""


def em(t):
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)


def visual(v):
    tipo, titulo, dados = v
    h = f'<div class="graf"><h3>{titulo}</h3>'
    if tipo == "barras":
        maior = max(x for _, x, _ in dados)
        for rot, val, txt in dados:
            h += (f'<div class="linha"><span class="r">{rot}</span><span class="t">'
                  f'<span class="b" style="width:{480 * val / maior:.0f}px"></span><span class="v">{txt}</span></span></div>')
    else:
        for n, d in dados:
            h += f'<div class="num"><b>{n}</b><span>{d}</span></div>'
    return h + "</div>"


QUIZ = {1: "instagram", 2: "instagram-vendas", 3: "site", 4: "site-vendas", 5: "google", 6: "consultoria", 7: "mentoria",
        8: "aprender", 9: "anuncios", 10: "social-media", 11: "atendimento", 12: "base", 13: "esteira"}

SITES = {"site-home": ("O site da Agência Recria", ["Diz logo quem somos e o que fazemos", "Abre bem no celular", "Leva ao contato"]),
         "site-links": ("A nossa página de links", ["Reúne as ofertas em um só endereço", "Cada caminho com um botão", "Serve para a bio do Instagram"]),
         "site-produto": ("Uma página de produto nossa", ["Fala de um assunto por vez", "Mostra o que está incluso", "Tem um botão claro de compra"])}


def cab(eb, tit):
    return f'<div class="eb">{eb}</div><h2>{em(tit)}</h2>'


def lista(itens):
    return "".join(f'<div class="item"><b>{a}</b><span>{b}</span></div>' for a, b in itens)


def exemplo(chave, i):
    if isinstance(chave, int):
        nome, pontos = extra.PECAS[chave]
        eb, cls = "Peça criada pela Agência Recria", "peca"
        arq = f"assets/pecas/{chave:02d}.jpg"
    else:
        nome, pontos = SITES[chave]
        eb, cls = "Exemplo real da Recria", "peca tela"
        arq = f"assets/pecas/{chave}.jpg"
    return (f'<div class="eb">{eb} · exemplo {i} de 4</div><h3>{nome}</h3>'
            f'<img class="{cls}" src="data:image/jpeg;base64,{b64(arq)}">'
            '<ul class="faz">' + "".join(f"<li><i></i><span>{p}</span></li>" for p in pontos) + "</ul>")


AQUI_PRESENTES = pathlib.Path(__file__).resolve().parent.parent / "quiz" / "presentes"
AVISO = ('<div class="aviso">Fique até o final: você ganha mais um presente, um <b>direcional personalizado</b> '
         'para o seu negócio.</div>')


def paginas(c, p2, p3, p4, p5, presente=False):
    e = extra.E[c["n"]]
    sumario = ["Por que isso importa", "O caminho do seu cliente", "Sinais de alerta", "Antes e depois", "Possibilidades",
               "Situações por tipo de negócio", "Exemplos reais da Recria", "Mitos e verdades", "Autoavaliação",
               "Perguntas para pensar", "Dúvidas comuns", "Quem somos"] + ([] if presente else ["Seu presente a mais: o direcional personalizado"])
    pg = [("dark", cab("Neste presente", "O que você *vai ver*")
           + "".join(f'<div class="sum"><b>{i:02d}</b><span>{t}</span></div>' for i, t in enumerate(sumario, 1))),
          ("light", p2),
          ("dark", cab("O caminho do seu cliente", "Como a decisão *acontece*")
           + "".join(f'<div class="passo"><b>{i}</b><div><strong>{a}</strong><span>{t}</span></div></div>' for i, (a, t) in enumerate(e["jornada"], 1))
           + '<div class="box">Em cada uma dessas etapas dá para ganhar ou perder um cliente.</div>'),
          ("light", cab("Sinais de alerta", "Você reconhece *alguma cena?*")
           + "".join(f'<div class="sinal">{t}</div>' for t in e["sinais"])),
          ("dark", cab("Antes e depois", "O que pode *mudar*")
           + '<div class="ad topo"><span>Hoje</span><span>Com estrutura</span></div>'
           + "".join(f'<div class="ad"><span>{a}</span><span>{d}</span></div>' for a, d in e["antes"])),
          ("light", p3),
          ("dark", cab("Situações ilustrativas", "E no *seu tipo* de negócio?") + lista(e["negocios"]))]
    pg += [("light" if i % 2 else "dark", exemplo(ch, i)) for i, ch in enumerate(e["pecas"], 1)]
    pg += [("light", cab("Mitos e verdades", "O que dizem e *o que é*")
            + "".join(f'<div class="mito"><s>{m}</s><span>{v}</span></div>' for m, v in e["mitos"])),
           ("dark", p4) if False else ("light", p4),
           ("dark", cab("Para pensar", "Responda *com sinceridade*")
            + "".join(f'<div class="perg"><span>{q}</span><u></u></div>' for q in e["perguntas"])),
           ("light", cab("Dúvidas comuns", "Antes que você *pergunte*") + lista(e["faq"]))]
    if c.get("vagas"):
        tit, intro, itens, regra, chamada, nota = c["vagas"]
        pg.append(("light", cab("Condição especial", tit) + f"<p>{intro}</p>" + lista(itens)
                   + f'<p style="margin-top:28px">{regra}</p><div class="box">{chamada}</div><div class="fonte">{nota}</div>'))
    url = f"https://www.agenciarecria.com.br/quiz/?c={QUIZ[c['n']]}&utm_source=checklist"
    pg += [("dark", cab("Quem somos", "Marketing com *experiência de verdade*")
            + "<p>Somos a Agência Recria, com Amanda Moraes à frente. São mais de dez anos de experiência em marketing e vendas.</p>"
            + lista([("Estratégia", "Baseada em comportamento do consumidor."), ("Execução", "Tráfego pago, social media e sites."),
                     ("Direção", "Consultoria, mentoria e treinamento comercial."), ("Aprendizado", "E-books, cursos, aulas e o grupo Recriadores.")])
            + '<div class="box">Recriando marketing, simplificando vendas.</div>'),
           *([] if presente else [("light", cab("Um presente a mais", "Seu direcional *personalizado*")
            + "<p>Com base em tudo que você viu até aqui, responda 5 perguntas rápidas e receba um direcional para o momento do seu negócio.</p>"
            + lista([("Do seu jeito", "Considera o seu momento, o que mais pesa hoje, o que você deseja e quanto pode investir."),
                     ("Com presente junto", "No resultado, você ainda recebe outro checklist gratuito.")])
            + f'<a class="botao" href="{url}">Clique aqui e responda</a>')]),
           ("dark", p5)]
    return pg


def html(c, fnt, logo, icone, presente=False):
    rodape = f"Checklist {c['nome']} · Agência Recria"

    def pagina(n, cor, corpo):
        return (f'<section class="pg {cor}"><img class="ic" src="{icone}">{corpo}'
                f'<div class="rod"><span>{rodape}</span><span>{n:02d}</span></div></section>')

    t1, t2, sub = c["capa"]
    dentro = ""
    if c.get("dentro"):
        dentro = ('<div class="dentro"><b>O que você recebe aqui</b><ul>'
                  + "".join(f"<li><i></i><span>{x}</span></li>" for x in c["dentro"] + ([] if presente else [c.get("extra_capa", "No final, um presente a mais: seu direcional personalizado")])) + "</ul></div>")
    capa = (f'<section class="pg dark capa{' lista' if dentro else ''}"><img class="logo" src="{logo}"><div class="eb">Presente Agência Recria</div>'
            f'<h1>{t1}<em>{t2}</em></h1><p class="sub">{sub}</p>{dentro}<div class="fio"></div>'
            f'<div class="arroba">@amandarecria · <a href="https://www.agenciarecria.com.br/links/">https://www.agenciarecria.com.br/links</a></div></section>')

    tit, pars, vis, destaque, fontes_ = c["porque"]
    p2 = (f'<div class="eb">Por que isso importa</div><h2>{em(tit)}</h2>' + "".join(f"<p>{p}</p>" for p in pars)
          + visual(vis) + f'<div class="box">{destaque}</div>'
          + AVISO + f'<div class="fonte">Fonte: {" ".join(fontes_)}</div>')

    if presente:
        p2 = p2.replace(AVISO, "")

    tit, itens, destaque = c["poss"]
    p3 = (f'<div class="eb">Possibilidades</div><h2>{em(tit)}</h2>'
          + "".join(f'<div class="item"><b>{a}</b><span>{b}</span></div>' for a, b in itens)
          + f'<div class="box">{destaque}</div>')

    tit, fecho = c.get("auto", ("Marque o que *já é verdade* hoje",
        "Cada item em branco é um lugar onde pode estar escapando venda. "
        "Quanto mais em branco, mais oportunidade esperando por você."))
    p4 = (f'<div class="eb">Autoavaliação</div><h2>{em(tit)}</h2><ul>'
          + "".join(f"<li><i></i><span>{q}</span></li>" for q in c["check"])
          + f'</ul><div class="box">{fecho}</div>')

    p5 = ('<div class="eb">E agora?</div><h2>Três caminhos <em>com a Recria</em></h2>'
          '<div class="cam"><b>1. Nós fazemos por você</b><span>Tráfego pago e social media para quem quer o marketing rodando '
          'enquanto cuida do negócio. Tem também o Recria EUpresa, por semana e sem contrato.</span></div>'
          '<div class="cam"><b>2. Nós direcionamos você</b><span>Consultoria para achar o gargalo e mentoria para '
          'executar com acompanhamento de perto.</span></div>'
          '<div class="cam"><b>3. Você aprende</b><span>E-books e cursos para estudar e colocar em prática com a sua equipe.</span></div>'
          '<p style="font-size:25px;margin-top:8px">São mais de dez anos de experiência em marketing e vendas. '
          'Quando fizer sentido para o seu momento, vamos conversar e analisar as possibilidades.</p>'
          '<div class="contato"><strong>Amanda Moraes</strong>Agência Recria<br>'
          'E-mail: <a href="mailto:amandarecria@gmail.com">amandarecria@gmail.com</a><br>'
          'Instagram: <a href="https://www.instagram.com/amandarecria">@amandarecria</a><br>'
          'Links: <a href="https://www.agenciarecria.com.br/links/">https://www.agenciarecria.com.br/links</a></div>')

    corpo = capa + "".join(pagina(n, cor, h) for n, (cor, h) in enumerate(paginas(c, p2, p3, p4, p5, presente), 2))
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Checklist {c["nome"]} · Agência Recria</title>'
            f"<style>{fnt}{CSS}</style></head><body>{corpo}</body></html>")


JS = """
const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch(), p=await b.newPage({viewport:{width:1080,height:1350}});
 for(let i=2;i<process.argv.length;i+=2){
  await p.goto('file://'+process.argv[i],{waitUntil:'load'});
  await p.evaluate(()=>document.fonts.ready);
  const ruins=await p.evaluate(()=>[...document.querySelectorAll('.pg')].flatMap((s,n)=>{
   const topo=s.getBoundingClientRect().top, f=s.querySelector('.fonte');
   const limite=f?f.getBoundingClientRect().top-topo-8:1270;
   const fim=Math.max(...[...s.children].filter(e=>!e.matches('.rod,.fonte,.ic')).map(e=>e.getBoundingClientRect().bottom-topo));
   return fim>limite?[`pagina ${n+1}: ${Math.round(fim-limite)}px a mais`]:[];
  }));
  if(ruins.length) console.log(process.argv[i+1]+' -> '+ruins.join('; '));
  await p.pdf({path:process.argv[i+1],width:'1080px',height:'1350px',printBackground:true});
 }
 await b.close();
})();
"""


def main():
    SAIDA.mkdir(exist_ok=True)
    AQUI_PRESENTES.mkdir(exist_ok=True)
    fnt = fontes()
    logo = "data:image/png;base64," + b64("assets/logo.png")
    icone = "data:image/png;base64," + b64("assets/icone.png")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        args = []
        for c in C:
            h = html(c, fnt, logo, icone)
            visivel = re.sub(r"<style>.*?</style>|data:[^\"')]+", "", h, flags=re.S)
            assert not re.search(r"[—–]|\ba gente\b|\bpra\b|\bpro\b", visivel, re.I), c["nome"]
            f = tmp / f"{c['n']:02d}.html"
            f.write_text(h, encoding="utf-8")
            args += [str(f), str(SAIDA / f"Checklist {c['n']:02d} - {c['nome']} - Agencia Recria.pdf")]
        for c in C:
            h = html(c, fnt, logo, icone, presente=True)
            assert "/quiz/" not in h and "direcional personalizado" not in h, c["nome"]
            f = tmp / f"presente-{c['n']:02d}.html"
            f.write_text(h, encoding="utf-8")
            args += [str(f), str(AQUI_PRESENTES / f"checklist-{c['n']:02d}.pdf")]
        (tmp / "pdf.js").write_text(JS)
        subprocess.run(["node", str(tmp / "pdf.js"), *args], check=True)


if __name__ == "__main__":
    main()
