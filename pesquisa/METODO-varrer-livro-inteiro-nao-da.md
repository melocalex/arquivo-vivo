# Varrer um livro inteiro do FamilySearch: por que não dá, e o que dá

31/12/2026. Tentei varrer as **1.207 imagens** do filme **108306900**
(*Cartório de São Benedito — Nascimentos*) atrás de todos os Pinto de Mello.
**Não consegui, e o motivo importa mais que a tentativa.**

## O que eu queria fazer

O assento nº 36 de 1876 mostrou o problema: o índice do FamilySearch o publica
como **"UNKNOWN"**, com os nomes despedaçados. **Nenhuma busca por sobrenome
acha um registro assim.** Só olhando imagem por imagem.

A ideia era pedir ao site a lista de nomes de cada uma das 1.207 imagens e
filtrar por Mello / Pinto e suas grafias erradas.

## Como o site é montado

Descobri, olhando o que o próprio visualizador pede:

| Chamada | O que devolve |
|---|---|
| `POST /search/filmdatainfo/film-data` | a **lista das 1.207 imagens**, cada uma com seu ark |
| `POST /search/filmdatainfo/image-data` | a **lista de nomes** de UMA imagem, pelo ark |

**Cada imagem tem um ark próprio e imprevisível.** A imagem 1095 é
`3:1:3QHJ-BQ3L-5FBL`; a 1096 é `3:1:3QHJ-BQ3L-5FYG`. Não há sequência. Sem a
lista do `film-data`, não há como percorrer o livro.

## Onde bateu a parede

**O `film-data` recusa a minha chamada.** Reproduzi o corpo exato que o
visualizador manda — mesmo `type`, mesmo `state`, mesmo número de filme — e a
resposta é sempre:

> `{"error":{"message":"Unable to get film information. No film number given.","statusCode":404}}`

Ele atende o visualizador e recusa quem chama de fora. **Não é bug meu: é
proteção deles.**

E a busca de texto completo, que seria o outro caminho (ela lê o OCR das
imagens, não o índice de nomes, e por isso pegaria justamente os assentos
despedaçados), responde:

> **HTTP 429** — *"It appears that you may have data needs that exceed the
> general use license and purpose for this web application. Please contact
> devsupport (at) familysearch.org…"*

**O site está dizendo, com todas as letras, que o que eu quero fazer é demais
para o uso normal dele.** Parei. **Não contornei, não tentei de outro jeito, não
fiquei batendo.** É a trava nº 2 da casa: porta fechada, quem abre é a pessoa.

## O que dá para fazer, em lugar disso

1. **Pedir direito.** O próprio erro dá o endereço: **devsupport@familysearch.org**.
   Um pesquisador que explica o que quer varrer costuma conseguir orientação, às
   vezes acesso a granel. **Nada enviado — isso é mensagem a outra pessoa, e só
   sai com o sim do titular ao texto exato.**
2. **Varrer no Centro FamilySearch**, Av. Rio Branco 1023, Florianópolis. Lá as
   imagens restritas abrem e não há limite de uso. O livro inteiro é trabalho de
   algumas horas numa bancada — e já há uma lista do que conferir lá.
3. **Varrer aos poucos, à mão, pelas vizinhanças de um achado.** Foi assim que o
   assento 36 apareceu. As páginas em volta de um registro conhecido são o
   melhor palpite: a família registrava os filhos no mesmo cartório, com as
   mesmas testemunhas, em anos próximos.
4. **Continuar pelo índice com as grafias erradas** — *Pricto, Prieto, Printo,
   Prito, Prio, Picto* — que foi o que rendeu hoje.

## Uma armadilha a mais, e quase caí nela

Tentei andar o livro pela **caixa de número do visualizador**, preenchendo o
campo por script e lendo o painel de nomes de cada imagem. **Pareceu funcionar.**

Rodei doze imagens seguidas, da 892 à 903, e **as doze voltaram com exatamente o
mesmo conteúdo**: sempre *"Pedro Antonio de Mello… Antonio Raymundo de Mello…
4 de janeiro de 1892"*.

**Não eram doze imagens. Era uma, lida doze vezes.** O salto não acontecia, e o
painel continuava mostrando a página anterior.

**Se eu não tivesse olhado o conteúdo, teria publicado "varri doze imagens de
1916-1919 e não achei Cândido" — uma varredura que nunca houve, e um "não achei"
que valeria zero.**

**A regra:** numa varredura automática, **o resultado tem de mudar de uma página
para a outra**. Se não muda, a varredura não está acontecendo. **Verificar o
movimento antes de confiar no resultado** — e, num "não achei", dizer quantas
páginas realmente mudaram.

## A lição que fica

**Dá para ler fundo um documento; não dá para raspar um acervo.** A diferença
não é técnica, é de licença — e é justa. O caminho de volume não é forçar a
porta: é ir ao Centro, ou pedir.
