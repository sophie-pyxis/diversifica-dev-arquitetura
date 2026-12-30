// O trabalho de arquitetura: papel do dia, nível da decisão e ficha da semana. Sem isto, a página inteira continua legível.
(() => {
  'use strict';
  const { t, cab, niveis, regra } = JSON.parse(document.getElementById('of-dados').textContent);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const troca = (texto, valor) => texto.replace('{0}', valor);
  const no = (tag, ...filhos) => { const el = document.createElement(tag); el.append(...filhos); return el; };
  $$('[data-js]').forEach((x) => { x.hidden = false; });

  // 1. Um papel por vez.
  const dias = $$('.of-dia'), papeis = $$('input[name=papel]');
  const mostrar = (papel) => dias.forEach((d) => { d.hidden = d.id !== `dia-${papel}`; });
  papeis.forEach((r) => r.addEventListener('change', () => mostrar(r.value)));
  const abrir = () => {
    const pedido = papeis.find((r) => location.hash === `#dia-${r.value}`);
    if (pedido) pedido.checked = true;
    mostrar(papeis.find((r) => r.checked).value);
    if (pedido) document.getElementById(`dia-${pedido.value}`).scrollIntoView();
  };
  addEventListener('hashchange', abrir);
  abrir();

  // 3. O nível sai do alcance e da volta, pela mesma regra da tabela.
  const seletor = document.querySelector('.of-seletor'), resultado = seletor.querySelector('.of-resultado');
  const marcado = (nome) => Number(seletor.querySelector(`input[name=${nome}]:checked`)?.value || 0);
  const calcular = () => {
    const alcance = marcado('alcance'), volta = marcado('volta');
    if (!alcance || !volta) return;
    const n = regra[alcance - 1][volta - 1], [nome, assina, exige] = niveis[n - 1];
    const motivo = n > alcance ? troca(t.subiu, alcance) : volta === 3 ? t.teto : t.pelo_alcance;
    resultado.replaceChildren(no('h4', `${t.nivel} ${n}, ${nome}`), no('p', motivo),
      no('p', no('strong', `${cab[0]}: `), assina), no('p', no('strong', `${cab[1]}: `), exige));
  };
  seletor.addEventListener('change', calcular);
  calcular();

  $$('.of-caso').forEach((caso) => caso.addEventListener('click', (ev) => {
    const n = ev.target.dataset.nivel;
    if (!n) return;
    $$('[data-nivel]', caso).forEach((b) => b.setAttribute('aria-pressed', b === ev.target));
    const certo = n === caso.dataset.certo;
    caso.querySelector('.of-volta').textContent = troca(certo ? t.certo : t.quase, n);
    if (certo) caso.querySelector('details').open = true;
  }));

  // 6. A ficha fica só neste navegador.
  const NOME = 'curso-oficio-ficha', ficha = document.querySelector('.of-ficha'), recado = ficha.querySelector('[role=status]');
  const campos = $$('textarea', ficha);
  let espera = 0;
  try {
    const antes = JSON.parse(localStorage.getItem(NOME)) || {};
    campos.forEach((c) => { if (typeof antes[c.name] === 'string') c.value = antes[c.name]; });
  } catch { /* sem armazenamento, a ficha começa vazia */ }
  const gravar = () => {
    clearTimeout(espera);
    espera = 0;
    try {
      localStorage.setItem(NOME, JSON.stringify(Object.fromEntries(campos.map((c) => [c.name, c.value]))));
      recado.textContent = t.guardado;
    } catch { recado.textContent = t.sem_guarda; }
  };
  ficha.addEventListener('input', () => { recado.textContent = ''; clearTimeout(espera); espera = setTimeout(gravar, 600); });
  addEventListener('pagehide', () => { if (espera) gravar(); });
  ficha.addEventListener('submit', (ev) => ev.preventDefault());
  ficha.querySelector('[data-apagar]').addEventListener('click', () => {
    if (!confirm(t.confirma)) return;
    clearTimeout(espera);
    espera = 0;
    ficha.reset();
    try { localStorage.removeItem(NOME); recado.textContent = t.apagado; } catch { recado.textContent = t.sem_guarda; }
  });
})();
