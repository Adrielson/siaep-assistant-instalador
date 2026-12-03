# SIAEP Assistant — página de instalação

Página pública (GitHub Pages) com as opções de instalação do SIAEP Assistant no Microsoft Edge, Google Chrome e Mozilla Firefox.

Endereço: https://adrielson.github.io/siaep-assistant-instalador/

Visual inspirado em pôsteres com meio-tom, granulado e formas geométricas, na cor verde do SIAEP Assistant. Fonte: Raleway (SIL Open Font License, `fonts/OFL-Raleway.txt`).

Este repositório contém **apenas** a página, imagens com dados fictícios e o arquivo `.xpi` assinado pela Mozilla. O código-fonte da extensão fica em um repositório privado.

## Nova versão para Firefox

1. Assinar a versão na Mozilla (autodistribuição) e baixar o `.xpi`.
2. Salvar como `firefox/siaep-assistant-X.Y.Z.xpi` e copiar também para `firefox/siaep-assistant.xpi`.
3. Em `firefox/updates.json`, acrescentar `{ "version": "X.Y.Z", "update_link": ".../firefox/siaep-assistant-X.Y.Z.xpi" }`.
4. Em `index.html`, atualizar `CONFIG.version` e deixar `CONFIG.firefoxReady: true` (enquanto `false`, o botão do Firefox mostra "Em breve").

Firefox com a extensão a partir da 0.13.3 consulta `firefox/updates.json` e se atualiza sozinho.

## Chrome

Quando a Chrome Web Store aprovar, preencher `CONFIG.chromeUrl` em `index.html`.
