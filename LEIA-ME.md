# Arquivo Vivo — o site da pesquisa

**Abra o `index.html`.** É um arquivo só, funciona offline, dá para mandar por e-mail ou WhatsApp para quem quiser ajudar.

## O que tem dentro
- **Início** — o trabalho em números, as perguntas abertas e os caminhos já fechados.
- **Melo** e **Carvalho** — um lado por página: árvore desenhada, ficha de cada pessoa com o nível de prova, pistas para pegar, documentos e mapa.
- **Mapa** — por onde a família andou, com as linhas animadas de cada mudança.
- **Linha do tempo** — de 1761 a 2020.
- **Método** — como se pesquisa isto: os endereços de busca que funcionam, os filmes já localizados, as armadilhas.
- **Para agentes** — a página de passagem de bastão: estado da árvore, o que fazer em ordem, o que não adianta tentar, e um botão que copia o briefing inteiro para colar em qualquer IA.

## Como dividir o trabalho
Cada pista tem um campo "quem pegou" e um bloco de anotação. Isso fica salvo **no navegador de quem abriu**. Quando terminar, aperte **Exportar meu progresso**: sai um arquivo pequeno. Quem juntar tudo usa **Importar de alguém** — as anotações se somam, não se apagam.

## Como mexer no conteúdo
Os dados estão em `dados.js`, em português, fáceis de editar: pessoas, pistas, documentos, lugares, linha do tempo. O `index.html` é gerado com esses dados embutidos. Depois de editar `dados.js`, regere assim:

    python3 - <<'P'
    h=open('app.html').read(); d=open('dados.js').read()
    open('index.html','w').write(h.replace('<script>/*DADOS*/</script>','<script>'+d+'</script>'))
    P

`app.html` é o molde; `index.html` é o que se abre e se compartilha.
