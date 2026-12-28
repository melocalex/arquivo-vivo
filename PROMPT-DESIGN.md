# Prompt para outro agente melhorar o design

Cole daqui para baixo.

---

Preciso que você melhore o **layout e o design** de um site de pesquisa genealógica que já funciona. Não é para recomeçar: é para deixar bonito, moderno e confortável no celular, **sem quebrar nada do que já existe**.

## Onde ficam os arquivos

Pasta: `minha-familia/site/`

- **`index.html`** — a página principal: a árvore da família. **Este arquivo é gerado por um script** (`ferramentas/arvore/monta.py`) a partir de JSON. **Não reescreva o HTML dele.** Para mudar o visual dele, acrescente CSS no fim do arquivo, ou, melhor, altere o gerador. Tem abas Leque, Árvore, Datas e Mapa, filtros por sobrenome, botões "Mostrar irmãos", "Mostrar pistas" e "Esconder vivos", busca com ⌘K e uma barra de navegação no rodapé.
- **`pesquisa.html`** — o painel de pesquisa. **Este é gerado**: a fonte é `app.html` (molde, com `<script>/*DADOS*/</script>`) mais `dados.js` (todo o conteúdo em português). Depois de editar, regere assim:

      python3 - <<'P'
      h=open('app.html').read(); d=open('dados.js').read()
      open('pesquisa.html','w').write(h.replace('<script>/*DADOS*/</script>','<script>'+d+'</script>'))
      P

- **`dados.js`** — conteúdo: pessoas, pistas, documentos, lugares, linha do tempo, método. Mexa aqui para texto, nunca para estilo.
- **`docs/`** — as imagens dos documentos (certidões, jornal, livros de cartório).

## O que o site é

Duas famílias, dois lados: **Melo** (do pai) e **Carvalho** (da mãe). O site serve para a família dividir o trabalho de pesquisa: cada pista tem um campo "quem pegou" e um bloco de anotação, salvos no navegador, com exportar e importar em JSON. Tem ainda galeria de documentos com imagem ampliável, mapa, linha do tempo e uma página de passagem de bastão para outro pesquisador.

## O que já está decidido e **não** deve mudar

- **Nada de laranja, âmbar ou dourado.** A paleta atual é azul (`#1d4ed8`) para o lado Melo, verde-petróleo (`#0f766e`) para o Carvalho, índigo (`#4f46e5`) como destaque, sobre cinza muito claro. Pode refinar, mas sem voltar para tons quentes.
- **Fundo claro.** Nada de tema escuro.
- A árvore de `index.html` é a peça principal e a família gosta dela como está: cores por sobrenome, caixa tracejada para parente de lado, caixa listrada para pista sem documento, ⌄ ligando casal a filho. **Melhore o entorno, não a lógica dela.**
- Tudo tem que funcionar **abrindo o arquivo direto, sem servidor e sem internet**. Nada de framework com build, nada de CDN obrigatório. Se usar biblioteca externa, deixe uma alternativa que funcione offline.
- Português do Brasil em tudo que aparece na tela.

## O que precisa melhorar

1. **Celular em primeiro lugar.** Hoje passa, mas é desconfortável: navegação que rola na horizontal, cartões apertados, a árvore exige muito arrastar. Repense para tela de 375 px: menu que não atrapalhe, alvos de toque grandes, texto legível sem zoom, e uma forma boa de navegar a árvore no dedo — talvez foco numa pessoa por vez, com "subir para os pais" e "ver irmãos".
2. **Hierarquia visual.** Hoje tudo tem o mesmo peso. O que importa é: o que já foi provado, o que falta, e qual é a próxima pista. Isso tem que saltar aos olhos antes do resto.
3. **A galeria de documentos.** As miniaturas são recortes ruins de papéis antigos. Pense em enquadramento, proporção fixa, estado de carregamento, e um visualizador melhor que o atual — com zoom, arrastar e a transcrição ao lado da imagem, não embaixo.
4. **Os cartões de pista.** São a parte interativa mais usada. Precisa ficar claro, num relance, quais estão abertas, quais alguém pegou e quais foram resolvidas — e o ato de pegar uma pista tem que dar gosto.
5. **Impressão e compartilhamento.** A família vai querer imprimir a árvore e mandar print no WhatsApp. Cuide do `@media print` e das proporções de captura.
6. **Acessibilidade.** Contraste, foco visível no teclado, textos alternativos nas imagens dos documentos, e nada que dependa só de cor para dizer o nível de prova.

## Como quero receber

Mexa nos arquivos e me diga, em poucas linhas: o que mudou, por quê, e o que você deixou de fora de propósito. Se mudar `app.html`, regere `pesquisa.html`. Se mudar o visual da árvore, diga se mexeu no `index.html` direto ou no gerador.

Antes de entregar, abra as duas páginas em 375 px e em tela de computador e confira: navegação, árvore, mapa, galeria, uma pista sendo pega e o botão de exportar.
