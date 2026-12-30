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
