"""Galeria local, também disponível num ZIP com nomes simples para uso em aula."""
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path
import sys
from zipfile import ZipFile

from missoes import BASE, TITULOS
from roteiros import ROTEIROS

MOLDE="""<!doctype html>
<html lang="pt-PT">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Madeira · Cinco mundos para explorar</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#f6f3eb;color:#112e39;font:16px/1.45 system-ui,sans-serif}
header{background:#102f3c;color:white;border-bottom:4px solid #e8af58}
header div,main,footer{max-width:1260px;margin:auto;padding:22px 4%}
header div{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
h1,h2,p{margin:0}
h1,h2{font:700 clamp(28px,3vw,42px)/1.07 Georgia,serif;letter-spacing:-.03em}
h2{font-size:clamp(25px,2.4vw,36px);margin:7px 0 12px}
small,.nome{font-size:12px;font-weight:750;letter-spacing:.105em;text-transform:uppercase}
header small{color:#f9cf8c}
main{display:grid;grid-template-columns: minmax(270px,30%) 1fr;gap:clamp(18px,3vw,42px);align-items:start;padding-top:30px}
nav{display:grid;gap:10px}
nav a{display:grid;grid-template-columns:90px 1fr;align-items:center;padding:8px;gap:14px;background:white;border:2px solid transparent;text-decoration:none;line-height:1.28;border-radius:10px;font-weight:650;font-size:15px}
nav a:hover{border-color:#27766c}
nav a[aria-current]{background:#123a46;color:white}
nav small{display:block;color:#12695f;margin-bottom:4px}
nav a[aria-current] small{color:#f9cf8c}
nav img{display:block;width:100%;height:68px;object-fit:cover;border-radius:5px}
a{color:inherit;text-underline-offset:4px}
a:focus-visible,summary:focus-visible{outline:3px solid #bf581a;outline-offset:3px}
section{min-width:0}
article+article{margin-top:42px}
.js article+article{margin-top:0}
video{width:100%;aspect-ratio:16/9;display:block;background:#0d222a;border-radius:12px;margin:17px 0}
.nome{color:#146557}
.escolha{display:flex;gap:5px;margin:15px 0 -7px;flex-wrap:wrap}
.escolha button{border:1px solid #b1c6c5;color:#103444;border-radius:20px;background:none;padding:7px 13px;font:600 14px system-ui;cursor:pointer}
.escolha button[aria-pressed=true]{color:#fff;background:#123a46;border-color:#123a46}
.escolha button:focus-visible{outline:3px solid #bf581a;outline-offset:2px}
.links{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:15px 0}
.links a{font-size:14px;font-weight:650;border-radius:7px;padding:10px 15px;background:white;border:1px solid #cfdbd6;text-decoration:none}
.links a:first-child{color:white;background:#096356;border-color:#096356}
.links a:hover{text-decoration:underline}
details{font-size:15px;margin-top:16px}
summary{cursor:pointer;color:#115e57;font-weight:650}
details p{margin:8px 0}
aside{font-size:15px;padding:16px 3px}
aside p{margin-top:10px}
footer{border-top:1px solid #c6d4d3;font-size:13px;color:#49616a}
@media(max-width:850px){
 main{display:flex;flex-direction:column;align-items:stretch}
 nav{display:flex;overflow-x:auto;padding:5px}
 nav a{min-width:210px;grid-template-columns:63px 1fr;gap:10px;font-size:14px}
 nav img{height:60px}
 aside{padding:0 6px}
 aside p{margin-top:3px}
 aside p:nth-child(4){display:none}
}
</style>
<header><div><h1>Madeira · Cinco mundos</h1><small>Minecraft Education &nbsp; / &nbsp; 4.º ano</small></div></header>
<main>
<div>
<nav aria-label="Escolher o mundo">
@MENU@
</nav>
<aside>
<p><strong>Como começar</strong></p>
<p>Escolhe o teaser para veres o início das tarefas ou só a introdução para as descobrires no jogo. Abre o mundo com o Minecraft Education e escolhe «Começar». Volta a falar com a primeira personagem para escolher o destino.</p>
<p><a href="Cinco-mundos.mp4" target="_blank" rel="noopener"><strong>Ver os cinco mundos num só vídeo</strong></a></p>
<p>Imprime a primeira página para os alunos. A segunda tem as soluções, uma demonstração de três minutos e uma proposta para a família.</p>
<p><a href="Cartoes.pdf" target="_blank" rel="noopener"><strong>Cartões para as equipas · PDF</strong></a></p>
</aside>
</div>
<section aria-label="Mundo em destaque">
@MUNDOS@
</section>
</main>
<footer>Oficina de mundos educativos &nbsp; · &nbsp; Cenários interpretativos em blocos &nbsp; · &nbsp; Locução em português europeu com ElevenLabs</footer>
<script>
const capitulos = Array.from(document.querySelectorAll("article"));
const menu = document.querySelectorAll("nav a");
for (const artigo of capitulos){
  const video=artigo.querySelector("video");
  const opcoes=artigo.querySelectorAll(".escolha button");
  for (const botao of opcoes) botao.addEventListener("click", () => {
    if (botao.getAttribute("aria-pressed")==="true") return;
    video.pause();
    video.src=botao.dataset.filme;
    video.load();
    for (const b of opcoes) b.setAttribute("aria-pressed",String(b===botao));
    artigo.querySelector(".convite").hidden=botao!==opcoes[0];
    artigo.querySelector(".filme").href=botao.dataset.filme;
  });
}
for(const link of document.querySelectorAll('a[href$=".mp4"]')){
  link.addEventListener("click", () => {
    for (const media of document.querySelectorAll("video")) media.pause();
  });
}
function escolher(){
  const atual = capitulos.find(item => "#" + item.id === location.hash) || capitulos[0];
  for (const artigo of capitulos){
    artigo.hidden = artigo !== atual;
    if (artigo.hidden) artigo.querySelector("video").pause();
  }
  for(const a of menu){
    if (a.hash === "#" + atual.id) a.setAttribute("aria-current","page");
    else a.removeAttribute("aria-current");
  }
  document.title = atual.querySelector("h2").textContent + " · Madeira";
}
document.body.classList.add("js");
for (const a of menu) a.addEventListener("click", e => {
  if(e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
  e.preventDefault();
  location.hash = a.hash;
  escolher();
  if (matchMedia("(max-width:850px)").matches)
    document.querySelector("section").scrollIntoView();
  else window.scrollTo(0,0);
});
addEventListener("hashchange",escolher);
escolher();
</script>
</html>"""


def pagina(plana):
    menu,mundos,ficheiros=[],[],{f:BASE/f for f in ('Cartoes.pdf','Cinco-mundos.mp4')}
    for i,(k,(titulo,sub)) in enumerate(TITULOS.items(),1):
        dados=ROTEIROS[k]
        texto=json.loads((BASE/k/'voz.json').read_text())['texto']
        convite=' '.join(json.loads((BASE/k/'convite.json').read_text())['frases'])
        caminhos=[]
        for f in ('capa.jpg','introducao.mp4',k+'.mcworld','guia.pdf','teaser.mp4'):
            p=Path(k)/f
            destino=k+p.suffix if plana else p.as_posix()
            if plana and f=='teaser.mp4':
                destino=k+'-teaser.mp4'
            ficheiros[destino]=BASE/p
            caminhos.append(destino)
        capa,video,mundo,pdf,teaser=caminhos
        menu.append(f'<a href="#{k}"><img src="{capa}" alt=""><span><small>0{i}</small>{titulo}</span></a>')
        mundos.append(f"""<article id="{k}">
<p class="nome">0{i} &nbsp; / &nbsp; {dados['area']}</p>
<h2>{titulo}</h2><p>{dados['pergunta']}</p>
<div class="escolha" role="group" aria-label="Versão do filme">
<button type="button" aria-pressed="true" data-filme="{teaser}">Teaser com jogo</button>
<button type="button" aria-pressed="false" data-filme="{video}">Só introdução</button>
</div>
<video aria-label="{sub}" controls playsinline preload="none" src="{teaser}" poster="{capa}"></video>
<p><strong>{sub}.</strong> {dados['pista']}</p>
<div class="links"><a href="{mundo}" download>Obter mundo</a><a href="{pdf}" target="_blank" rel="noopener">Ficha e guia · PDF</a><a class="filme" href="{teaser}" target="_blank" rel="noopener">Vídeo · MP4</a></div>
<details><summary>Ler a narração</summary><p>{escape(texto)}</p><p class="convite">{escape(convite)}</p></details>
</article>""")
    html=MOLDE.replace('@MENU@','\n'.join(menu)).replace('@MUNDOS@','\n'.join(mundos))

    class Leitor(HTMLParser):
        def handle_starttag(self,tag,attrs):
            for atributo,s in attrs:
                if atributo in ('href','src','poster','data-filme'):
                    if s.startswith('#'):
                        assert s[1:] in TITULOS
                    else:
                        assert s in ficheiros and ficheiros[s].stat().st_size>0
                        referidos.add(s)
    referidos=set()
    Leitor().feed(html)
    assert referidos==set(ficheiros) and len(ficheiros)==5*len(TITULOS)+2
    return html+'\n',ficheiros


def distribuir(caminho):
    html,ficheiros=pagina(True)
    with ZipFile(caminho,'w') as z:
        z.writestr('Comecar.html',html)
        for nome,p in ficheiros.items():
            z.write(p,nome)
    with ZipFile(caminho) as z:
        assert z.testzip() is None
        assert set(z.namelist())==set(ficheiros)|{'Comecar.html'}
        assert z.read('Comecar.html').decode()==html
        assert all(z.read(n)==p.read_bytes() for n,p in ficheiros.items())
    print(caminho,caminho.stat().st_size)


if __name__=='__main__':
    (BASE/'index.html').write_text(pagina(False)[0])
    if len(sys.argv)>1:
        distribuir(Path(sys.argv[1]))
