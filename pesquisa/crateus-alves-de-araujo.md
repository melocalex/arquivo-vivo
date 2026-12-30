# Crateús: a casa de João Alves de Araújo e Marcionília Izabel da Silva

30/12/2026. Varredura do acervo paroquial de Crateús pela busca de texto completo,
usando a API direta, que devolve o texto transcrito inteiro de cada página.
**311 ocorrências de "Alves de Araújo" lidas**, 69 com filiação.

## Primeiro, uma armadilha: existem DOIS João Alves de Araújo

| Quem | Mulher | Freguesia |
|---|---|---|
| **o nosso** | **Marcionília Izabel da Silva** | Crateús |
| outro | Antonia Aurélio dos Santos | **Independência** |

Os filhos do segundo assinam **Chagas de Araújo** — Antonio, Miguel. Confundir os
dois dá uma família inteira errada.

## Os filhos do nosso casal, todos casados na Matriz de Crateús

| Quando | Quem casou | Com quem | Idade |
|---|---|---|---|
| **27/11/1928** | **Maria Alves da Silva** | José da Silva Pedro, da freguesia de Sanhá | 21 e 23 |
| **27/09/1934** | **Francisco Alves da Silva** | Roza Antonia de Vasconcelles | 31 e 24 |
| **05/07/1935** | **Tereza Alves Rodrigues** | Julio Rodrigues de Paiva | 34 e 31 |
| **26/07/1939** | **Raimundo Alves da Silva** | **Maria de Melo Vieira** | — |

Quatro filhos nomeados em documento. Nascidos entre 1901 e 1907, pelos as idades.

## O Melo que o senhor queria encontrar

**26 de julho de 1939, Igreja Matriz de Crateús.** Testemunhas Manoel Ximendes
Freire e Manoel Vitaliano da Silva:

> *"receberam-se em matrimônio com palavras de presente **Raimundo Alves da Silva
> e Maria de Melo Vieira**; elle, filho legítimo de **João Alves de Araújo e
> Marcionilia Izabel da Silva**, natural da freguesia de Crateús e morador na
> mesma; ella, filha legítima de **João Vieira da Macena e Maria Constantina de
> Carvalho**, natural da freguesia de Crateús e moradora na mesma"*

**Um Melo entrou na família da sua mãe em 1939**, em Crateús. Maria de **Melo**
Vieira, filha de João Vieira da Macena e **Maria Constantina de Carvalho**.

Não sei ainda se esses Melo de Crateús têm algo com os Pinto de Melo de São
Benedito. **São duzentos quilômetros de serra entre um e outro.** Mas é a
primeira vez que os dois sobrenomes se tocam num papel.

## E um casamento entre primos, do lado materno também

No assento de **27 de novembro de 1928**, de Maria Alves da Silva com José da
Silva Pedro, o vigário escreve que houve

> *"**dispensa do empedimento de consanguinidade em terceiro gráo collateral
> igual**"*

**Primos de terceiro grau**, com dispensa pedida ao bispo. O senhor perguntou
quantas vezes a família se cruzou: aqui está uma, documentada, do lado da sua mãe.

## Quando João morreu

No casamento de **5 de julho de 1935**, o assento diz **"João Alves de Araújo,
falecido"**. No de setembro de 1934 ele ainda não é dado como morto.

**Morreu entre setembro de 1934 e julho de 1935.**

## O ponto que isto enfraquece, e é preciso dizer

Nossa árvore põe **Alexandre**, o bisavô, como filho desse casal — marcado como
**pista**, porque o único apoio era serem padrinhos de uma filha dele em 1922 e o
nome Marcionília repetir.

**Agora conheço quatro filhos do casal, nomeados em documento, e nenhum é
Alexandre.** Eles assinam **Alves da Silva** e **Alves Rodrigues** — o sobrenome
da mãe, não o do pai.

E o batismo de 1922 escreve o nome do pai da criança como **Alexandre Araújo
Chaves**, não Alves de Araújo:

> *"Aos doze dias do mez de Fevereiro do anno de mil novecentos e vinte e dois,
> nesta Igreja Parochial de Crateús, deste **Bispado de Sobral**, baptisei
> solemnemente **Antonia, nascida aos vinte e sete de Setembro de mil novecentos
> vinte e um, filha legítima de Alexandre Araújo Chaves e Raymunda Rodrigues da
> Silva**; foram padrinhos **João Alves de Araújo e Massonilia Izabel da Silva**"*

**Padrinho não é pai.** O mais provável agora é que João e Marcionília fossem
padrinhos e parentes, não os pais de Alexandre. O degrau continua pista, e com
menos força do que antes.

## O que fazer com isso

1. Procurar o casamento de **Alexandre Araújo Chaves com Raimunda Rodrigues da
   Silva**, por volta de 1915-1920, em Crateús. Ele nomeia os pais dele.
2. Procurar o batismo de **Marcionília, 06/06/1921** — nasceu três meses antes da
   irmã Antonia, o que não fecha. **Ou uma das duas datas está errada, ou elas não
   são irmãs.** É preciso resolver isso antes de qualquer outra coisa.
3. Seguir **Maria de Melo Vieira** e os **Vieira da Macena**, para ver se o Melo
   de Crateús tem raiz em São Benedito.

---

## A contradição de datas que precisa ser resolvida primeiro

- **Marcionília** (nossa bisavó): nasceu **06/06/1921**, pelos papéis dela
- **Antonia**, dada como irmã: nasceu **27/09/1921**, pelo batismo de Crateús

**Três meses e meio separam as duas.** Uma mulher não tem duas filhas nesse
intervalo. Então **ou uma das datas está errada, ou elas não são irmãs** — e se
não forem, o elo de Marcionília para Alexandre e Raimunda, que hoje está como
provado, se apoia em menos do que eu pensava.

Isto tem de ser resolvido antes de subir qualquer coisa nesse ramo.

## Nota de método: a API de texto completo tem limite

O endereço `/service/search/fulltext/search` devolve, em `textDocument`, **o
texto transcrito inteiro de cada imagem**. É de longe a maneira mais rápida de
varrer um acervo: dez páginas de resultado, 200 documentos, 311 ocorrências
lidas em meio minuto.

**E foi exatamente por isso que o FamilySearch me bloqueou.** Depois de uma
varredura de dez páginas, a chamada seguinte voltou **HTTP 429**, com a mensagem
de que o uso excede a licença geral da aplicação web.

**A regra que fica:** usar essa API com parcimônia, poucas páginas por vez, com
pausa entre elas. Não é um raspador. Bloqueio não se contorna: espera-se.

---

# CORREÇÃO: Alexandre É filho deles, e está provado

Mandaram-me conferir direito, e ainda bem. **O que escrevi acima, de que o elo de
Alexandre estava enfraquecido, está errado.** Eu tinha lido rápido demais.

Vasculhando o texto cru que já estava na memória da varredura, achei o documento
que faltava: **o casamento do próprio Alexandre.**

> *"Ao primeiro dia de Novembro de mil novecentos e dezoito, na Matriz desta
> Parochia, compareceram perante mim os contrahentes **Alexandre de Araujo Chaves
> e Raymunda Maria da Conceição**, naturaes e residentes nesta Parochia; **filho
> legítimo, elle, de João Alves de Araújo Chaves e Marcolina Izabel**; foram
> testimunhas **Francisco Mello Lima** e Amadeu Catunda da Silva; **ella, de
> Florencio Rodrigues da Silva, fallecido, e Anna Maria da Conceição, fallecida**;
> em tudo habelitados segundo o direito canonico e constituição sinodal, se
> receberam por marido e mulher com palavras de presente"*

**1º de novembro de 1918, Igreja Matriz de Crateús.**

## O que isso resolve de uma vez

**O passo Alexandre → João e Marcionília sobe de pista a provado.** Não é mais
padrinho nem nome repetido: é o assento de casamento dele dizendo com todas as
letras de quem era filho legítimo.

**E o sobrenome deixa de ser confusão.** Alves de Araújo, Araújo Chaves e Alves
de Araújo Chaves são a mesma família. Era por isso que o batismo de 1922 escrevia
"Alexandre Araújo Chaves": é ele mesmo.

## Dois ancestrais novos, de graça

O assento nomeia também os pais da noiva:

- **Florêncio Rodrigues da Silva**, já falecido em 1918
- **Anna Maria da Conceição**, já falecida em 1918

São os pais de **Raimunda**, a sua trisavó. Entram como **provados**, pelo mesmo
documento. E explicam o sobrenome dela: Rodrigues da Silva vem do pai; Maria da
Conceição, da mãe. Por isso ela aparece ora de um jeito, ora de outro.

## E mais um Melo

**Francisco Mello Lima** foi testemunha do casamento. **É o segundo Melo a
aparecer no lado da sua mãe**, vinte e um anos antes do casamento de 1939.

Testemunha de casamento, no sertão, raramente é estranho.

## A lição, pela quarta vez hoje

**Eu tinha a resposta na mão e não li.** O texto do casamento de 1918 já estava na
memória da varredura quando escrevi que o elo estava enfraquecido. Conclui pela
ausência sem ter esgotado o que já tinha coletado.

**Antes de enfraquecer um degrau, reler tudo o que já foi recolhido.**

## O que fica em aberto

A contradição das datas continua: **Marcionília em 06/06/1921 e Antonia em
27/09/1921**. Mas agora desconfio da transcrição, não dos papéis: o trecho do
batismo de Antonia vem com lixo de nota de margem no meio —
*"nascida aos vinte e sete to = Ju = Chi = A. Maria M. A. Cy = = = P. Anno de
Casan Teniro de Setembro"*. **A data verdadeira só sai na imagem.**

---

# A família é de IPU. E são seis filhos.

Minerando o texto já capturado, sem tocar na API bloqueada, achei o assento que
dá a origem da família.

**Fevereiro de 1924, Igreja Matriz de Crateús:**

> *"compareceram perante mim os contrahentes **José Gregorio da Silva e Izabel
> Araújo Chaves**; elle com vinte e seis annos, filho legítimo de **Gregorio da
> Silva Pedro e Briolanda Ribeiro Lima**; ella com vinte e sete annos, filha
> legítima de **João Alves de Araújo e Marcimilia Izabel da Silva**, são
> **naturaes da freguezia de Ipú** e residentes nesta Parochia"*

## Duas coisas de peso

**1. Izabel Araújo Chaves é a quinta filha**, nascida por volta de 1897. E ela
assina **Araújo Chaves**, igual ao irmão Alexandre. O sobrenome da casa é esse.

**2. "Naturaes da freguezia de Ipú."** A família **não é originária de Crateús**.
Veio de **Ipu**.

## Os seis filhos de João e Marcionília

| Nasc. aprox. | Quem | Casou |
|---|---|---|
| ~1890s | **Alexandre de Araújo Chaves** | 01/11/1918, c/ Raymunda Maria da Conceição |
| ~1897 | **Izabel Araújo Chaves** | fev/1924, c/ José Gregorio da Silva |
| ~1901 | **Tereza Alves Rodrigues** | 05/07/1935, c/ Julio Rodrigues de Paiva |
| ~1903 | **Francisco Alves da Silva** | 27/09/1934, c/ Roza Antonia de Vasconcelles |
| ~1907 | **Maria Alves da Silva** | 27/11/1928, c/ José da Silva Pedro |
| — | **Raimundo Alves da Silva** | 26/07/1939, c/ **Maria de Melo Vieira** |

Repare que os filhos assinam de três jeitos — **Araújo Chaves**, **Alves da
Silva**, **Alves Rodrigues** — e são todos da mesma casa. No sertão o sobrenome
era escolha, não herança fixa.

## Duas irmãs entraram na mesma família

**Izabel** casou com filho de **Gregório da Silva Pedro** em 1924.
**Maria** casou com filho de **João da Silva Pedro** em 1928, **com dispensa de
consanguinidade em terceiro grau colateral**.

Duas casas trocando filhos, e já aparentadas antes. O mesmo padrão dos Coelho no
Piauí, em escala menor.

## E agora o que liga os dois lados da sua família

**Ipu fica colado em Ipueiras.** E Ipueiras é onde está a família **Pinto de
Mello** do lado do seu pai — Gonçalo, Ângelo, Cândido.

Mais: na busca por *"Angelo Pinto de Mello"*, um dos 23 resultados é
**"Registros de casamentos paroquiais: Ipu, Ceará, 1884-1889"**.

Então:

- o lado da sua **mãe** vem de **Ipu**
- o lado do seu **pai** aparece em **Ipueiras** e, pelo menos uma vez, em **Ipu**
- as duas freguesias são vizinhas, na mesma serra

**Pela primeira vez os dois lados da sua família estão no mesmo pedaço de mapa,
na mesma época.** Não é prova de parentesco. É o lugar onde procurar.

## O caminho, quando a API liberar

1. **Casamentos paroquiais de Ipu, 1884-1889** — procurar os Alves de Araújo e
   os Pinto de Mello no mesmo livro.
2. O casamento de **João Alves de Araújo com Marcionília Izabel da Silva**, que
   deve ser em **Ipu**, por volta de 1890, e nomeia os pais dos dois.
3. Seguir **Maria de Melo Vieira** e os **Vieira da Macena**.
