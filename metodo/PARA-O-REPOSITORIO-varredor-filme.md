# Varrer um filme inteiro do FamilySearch por nome, sem virar página

**Situação:** um filme está digitalizado mas **não indexado por nome**, então a busca de registros não acha nada nele e a busca de texto completo não o cobre. O jeito óbvio é abrir imagem por imagem. Num filme de 1.200 páginas isso é inviável.

**Descoberta:** o visualizador de imagens tem um endereço interno que devolve, para cada imagem, **a lista de nomes que a indexação parcial extraiu** — mesmo quando esses nomes não aparecem na busca normal. Dá para chamar esse endereço em laço.

## O endereço

`POST /search/filmdatainfo/image-data`, no mesmo domínio, com sessão iniciada:

```json
{
  "type": "image-data",
  "args": {
    "imageURL": "https://www.familysearch.org/ark:/61903/<ARK>?lang=en&cc=<COLEÇÃO>&groupId=<COLEÇÃO>",
    "locale": "en",
    "state": {"imageOrFilmUrl": "", "selectedImageIndex": -1, "viewMode": "i"}
  }
}
```

**O que manda é o ARK da imagem, não o número dela.** Passar `i=1094` com o ark de outra imagem devolve a outra imagem. Não existe um endereço equivalente que aceite só o número do filme: `film-data` exige um `filmURL` que não consegui montar.

A resposta traz `records`, de onde se extraem os nomes com `/"fullText"\s*:\s*"([^"]{3,70})"/g`.

## Como juntar os ARKs

A tira de miniaturas do visualizador carrega de 120 a 150 ARKs por vez, e eles ficam nos `src` das imagens:

```js
const arks = [...new Set([...document.querySelectorAll('img')]
  .map(i => (i.src.match(/dz\/v1\/(3:1:[^\/]+)\//)||[])[1]).filter(Boolean))];
```

Para cobrir o filme todo, navegue para posições espaçadas (`?i=100`, `?i=250`, `?i=400`...) e junte os ARKs de cada carga. A tira **não rola por script** — o container não é um elemento rolável comum.

## Ritmo

Cerca de **1 segundo por imagem**. 130 imagens levaram pouco mais de dois minutos. Num ambiente com limite de 45 s por script, rode em lotes de 30 a 40 e guarde o resultado numa variável da página.

## O que esperar

Dos nomes que voltam, **a maioria é ruído**: a extração automática erra muito em manuscrito do século XIX. Num teste real, 42 das 130 páginas bateram com o filtro, e quase todas eram homônimos — *Gonçalo* como primeiro nome de outras famílias, um *José Cândido do Amaral* que não tem parentesco com o *Cândido* procurado.

**O valor está em estreitar o alvo**, não em confiar no acerto: de 1.200 páginas para uma dúzia que merecem ser abertas na imagem. **A leitura da imagem continua sendo o que decide.**

## Cuidado

Isto usa a sessão da própria pessoa num endereço interno, não documentado, do visualizador. Vá devagar, não rode em paralelo e pare se o servidor começar a responder 429.
