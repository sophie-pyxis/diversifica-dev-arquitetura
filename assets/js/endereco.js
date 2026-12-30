// Leva um endereço antigo ao novo: a aula é achada pelo nome, sem o número da frente.
(() => {
  'use strict';
  const aulas = JSON.parse(document.getElementById('enderecos').textContent);
  const pedido = decodeURIComponent(location.pathname).match(/^(.*?\/)(lessons|pt\/aulas)\/\d+-(.+)$/);
  if (!pedido) return;
  const [, raiz, pasta, nome] = pedido;
  const nova = (aulas[pasta] || []).find((arquivo) => arquivo.replace(/^\d+-/, '') === nome);
  if (nova) location.replace(raiz + pasta + '/' + nova + location.hash);
})();
