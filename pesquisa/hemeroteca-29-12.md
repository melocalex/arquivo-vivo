# Varredura na Hemeroteca Digital | 29/12/2026

Feita no navegador do pesquisador, logado. O navegador interno continua recebendo **403** da Hemeroteca.

## O ACHADO: Joaquim Francisco de Sousa em O Piauhy, 1872

**"Joaquim Francisco de Sousa" — 1 ocorrência em todo o Piauí**, no jornal **O Piauhy (1869 a 1873)**.

Localização exata, já apurada:

| | |
|---|---|
| Jornal | **O Piauhy (PI)**, bib **217204** |
| Ano / Edição | **1872**, edição **00220** |
| Página física | **436** |
| Link | `https://memoria.bn.gov.br/DocReader/DocReader.aspx?bib=217204&pesq=%22Joaquim%20Francisco%20de%20Sousa%22&hf=memoria.bn.gov.br&pagfis=436` |

**A Hemeroteca passou a exigir CAPTCHA desde 03/10/2025.** O pesquisador resolveu o desafio em 29/12/2026 e a página abriu.

## O QUE A PÁGINA DIZ

É um **manifesto público**, impresso, encerrado assim:

> *"Deos guarde e felicite a V. S. — **Villa de Valença 19 de maio de 1872**."*

Segue a lista dos que assinaram — os notáveis da vila. Entre eles, **um imediatamente depois do outro**:

> *"**Joaquim Francisco de Sousa**, alferes da guarda nacional."*
> *"**Antonio Pereira dos Santos**, proprietario."*

Também assinam, entre outros: **Raymundo Mendes do Carvalho**, juiz municipal e de órfãos; o **Padre José Bruno Soares Vasconcelos**, vigário encomendado; **José Francisco Dantas**, capitão da guarda nacional e 1.º juiz de paz da freguesia; Elisbão de Castro e Silva, capitão; Faustino da Costa Velloso, major da seção de batalhão de reserva; Justiniano Augusto Leite Pereira, comandante superior interino; e vários Soares da Silva e Costa Velloso.

### Por que isto vale muito

**É o primeiro documento de época, impresso, que nomeia Antônio Pereira dos Santos — o Antoninho do Junco — fora de um registro de cartório.** E o nomeia como **proprietário**, em Valença, em 1872.

E confirma **Joaquim Francisco de Sousa como militar da Guarda Nacional em Valença**: **alferes** em 1872, o que encaixa perfeitamente com o **"Capitão da Guarda Nacional"** da genealogia publicada — alferes é a primeira patente de oficial, e ele teria sido promovido depois. O livro do Manelito já o colocava "do povoado Cedro", em Valença.

Ou seja: **as duas fontes que eu suspeitava poderem estar se copiando descrevem um homem que existe de verdade, com a patente certa, na vila certa, no tempo certo.** A possibilidade de o site ter inventado esse irmão caiu.

E os dois — o cunhado e o marido, segundo as duas fontes — assinam **lado a lado**.

### O que isto NÃO prova

- **Não há filiação no documento.** Ele não diz de quem Joaquim Francisco ou Antônio Pereira eram filhos. **O elo Maria Joaquina → José Francisco de Sousa continua sem papel.**
- Nenhum dos dois nomes é raro. Assinaturas vizinhas numa lista podem só significar que os dois estavam no mesmo lugar na hora de assinar, ou que moravam perto.
- **Não há nenhum "José Francisco de Sousa" nesta lista.** Há um **José Francisco Dantas**, que é outro homem. Se o pai deles estivesse vivo e fosse notável em Valença em 1872, seria de esperar que assinasse também. A ausência não prova nada, mas vale anotar.

### O que fazer com isto
Procurar a **patente de alferes de Joaquim Francisco de Sousa** na Guarda Nacional — os atos de nomeação de oficiais eram publicados e os processos estão no **Arquivo Nacional**. A patente traz filiação. É o caminho mais curto que existe hoje para os pais de Maria Joaquina.

### Por que este achado importa
Joaquim Francisco de Sousa é o **irmão de Maria Joaquina de Sousa** — nomeado pelas duas fontes independentes (o livro do Manelito, "do povoado Cedro", e o site dos descendentes de Valério, "Capitão da Guarda Nacional").

Ele é hoje **o melhor caminho para provar os pais de Maria Joaquina**, que é o único elo sem documento em toda a rota até Portugal. E **1872 é justamente o ano** do casamento de 22/08/1872 no Sítio Buritizinho em que o site diz que José Francisco de Sousa foi testemunha.

**O que procurar na página 436:** patente ou promoção na Guarda Nacional, nomeação, lista de eleitores ou de qualificação, júri. Qualquer um desses costuma trazer a **filiação** ou pelo menos a localidade e a patente, que confirmam a identidade.

## O que NÃO achou

| Busca | Onde | Resultado |
|---|---|---|
| "Candido Pinto de Mello" | Ceará, 289 acervos | **0** na primeira página (os 50 maiores acervos, ~170 mil das 226 mil páginas). Faltam 5 páginas de acervos menores |
| "Joaquim Francisco de Souza" (com z) | Piauí, 89 acervos | **0** |

**"Pinto de Mello"** sem o primeiro nome dá mais de 85 ocorrências no Ceará, espalhadas por O Povo, Pedro II, Correio do Ceará, A Constituição, O Cearense, A Republica e outros. É muito para varrer à mão e quase tudo é de outras famílias — o sobrenome é comum no estado.

## Método, para o repositório

A Hemeroteca não aceita busca por mais de uma expressão ao mesmo tempo, nem combina nome com lugar. O jeito que funciona:

1. Em `memoria.bn.gov.br/hdb/DefaultNew.aspx`, aba **Local**, escolher a UF. Isso cria um **cache de acervos** daquele estado.
2. A busca abre em nova aba com uma URL do tipo `docmulti.aspx?bib=[cache]hem03_NNNNNNN.DocLstX&pesq="TERMO"`.
3. **Esse `bib` de cache pode ser reaproveitado**: trocando só o `pesq=` na URL, roda outra busca no mesmo estado sem refazer o formulário. Economiza muito tempo.
   - Ceará, em 29/12/2026: `[cache]hem03_1448903580438.DocLstX`
   - Piauí, em 29/12/2026: `[cache]hem03_1027006017071.DocLstX`
4. A coluna **Ocorrências** carrega depois da página. **Ler cedo demais mostra zero em tudo** — esperar o número aparecer no topo, ao lado de "Acervos" e "Páginas". Errei isso uma vez nesta sessão.
5. A grade mostra 50 acervos por página, no máximo, e o filtro e a ordenação da coluna Ocorrências não funcionaram.
6. Abrir a página: botão **+** na linha → **"Ir para primeira ocorrência..."**.
7. **Desde 03/10/2025 há CAPTCHA** na abertura da imagem. É trava de porta fechada: anotar bib, edição e `pagfis`, e passar ao pesquisador.
