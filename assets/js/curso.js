(() => {
  'use strict';
  // O progresso é um conforto: sem armazenamento, tudo continua funcionando.
  const guarda = {
    ler(k, d) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } },
    gravar(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* navegação privada */ } },
  };
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const calmo = matchMedia('(prefers-reduced-motion: reduce)');
  const feitas = new Set(guarda.ler('curso-feitas', []));

  // Movimento: um botão para a página inteira, que respeita a preferência do sistema.
  const chave = document.querySelector('[data-movimento]');
  const mover = (parar) => {
    document.documentElement.classList.toggle('parado', parar);
    $$('svg').forEach((s) => s.pauseAnimations && (parar ? s.pauseAnimations() : s.unpauseAnimations()));
    chave.setAttribute('aria-pressed', parar);
    chave.textContent = parar ? 'Ligar movimento' : 'Pausar movimento';
  };
  mover(calmo.matches || guarda.ler('curso-parado', false));
  chave.addEventListener('click', () => {
    const parar = !document.documentElement.classList.contains('parado');
    guarda.gravar('curso-parado', parar);
    mover(parar);
  });

  // No celular, desenho largo rola dentro da moldura em vez de encolher a letra.
  $$('.arte svg').forEach((s) => {
    const w = s.viewBox.baseVal.width;
    if (w > 420) { s.classList.add('largo'); s.style.setProperty('--natural', w + 'px'); }
    s.style.maxWidth = '';
    const moldura = s.closest('.arte');
    const dica = document.createElement('p');
    dica.className = 'dica-rolagem';
    dica.textContent = 'Arraste para o lado para ver o desenho inteiro.';
    const conferir = () => { dica.hidden = moldura.scrollWidth <= moldura.clientWidth + 1; };
    moldura.after(dica);
    new ResizeObserver(conferir).observe(moldura);
  });

  // Animação da execução, feita com os passos gravados.
  $$('[data-palco]').forEach((palco) => {
    const passos = JSON.parse(palco.querySelector('script').textContent);
    const linhas = $$('.codigo li', palco);
    const explica = Object.fromEntries($$('.explica li').map((li) => [li.dataset.linha, li.querySelector('strong').textContent]));
    const barra = palco.querySelector('input');
    const [ant, tocar, prox] = $$('.controles button', palco);
    const memoria = palco.querySelector('dl');
    const tela = palco.querySelector('.tela pre');
    const disco = palco.querySelector('.disco ul');
    const cena = document.querySelector('.s-rodar .visual');
    let i = 0, relogio = null;
    barra.max = passos.length;
    const no = (tag, texto, classe) => {
      const el = document.createElement(tag);
      if (texto != null) el.textContent = texto;
      if (classe) el.className = classe;
      return el;
    };
    const mostrar = () => {
      const p = i ? passos[i - 1] : null;
      linhas.forEach((li) => li.classList.toggle('ativa', !!p && +li.dataset.linha === p.linha));
      memoria.replaceChildren(...Object.entries(p ? p.vars : {}).map(([nome, valor]) => {
        const mudou = p.mudou.includes(nome);
        const caixa = no('div', null, mudou ? 'mudou' : '');
        const dd = no('dd');
        if (mudou && p.antes[nome] != null) dd.append(no('s', p.antes[nome]));
        dd.append(valor);
        caixa.append(no('dt', nome), dd);
        return caixa;
      }));
      tela.textContent = (p && p.saida) || ' ';
      if (disco) disco.replaceChildren(...((p && p.arquivos) || []).map((a) => {
        const li = no('li', a.nome + ' ', a.vivo ? '' : 'morto');
        li.append(no('b', a.nome.startsWith('_delta_log') ? '' : a.vivo ? 'na tabela' : 'fora da tabela'));
        return li;
      }));
      // Desenhos ligados à execução mostram o valor real de uma variável.
      if (cena) $$('[data-valor]', cena).forEach((el) => {
        const v = p && p.vars[el.dataset.valor];
        el.textContent = v == null ? (el.dataset.vazio || '') : v.replace(/^'|'$/g, '') + (el.dataset.depois || '');
      });
      const volta = p && p.laco ? (p.laco === 'entra' ? ' O laço entra em mais uma volta.' : ' O laço terminou.') : '';
      palco.querySelector('.agora').textContent = p ? `Linha ${p.linha}. ${explica[p.linha] || ''}${volta}` : 'Nada rodou ainda. A memória está vazia.';
      palco.querySelector('output').textContent = `passo ${i} de ${passos.length}`;
      barra.value = i;
      ant.disabled = i === 0;
      prox.disabled = i === passos.length;
    };
    const parar = () => { clearInterval(relogio); relogio = null; tocar.textContent = '▶ Tocar'; };
    const ir = (n) => { i = Math.max(0, Math.min(passos.length, n)); mostrar(); };
    ant.onclick = () => { parar(); ir(i - 1); };
    prox.onclick = () => { parar(); ir(i + 1); };
    barra.oninput = () => { parar(); ir(+barra.value); };
    tocar.onclick = () => {
      if (relogio) return parar();
      if (i === passos.length) i = 0;
      ir(i + 1);
      tocar.textContent = '❚❚ Pausar';
      relogio = setInterval(() => (i < passos.length ? ir(i + 1) : parar()), 1500);
    };
    mostrar();
  });

  // Linha do código e explicação acendem juntas, com mouse, toque ou teclado.
  $$('.pares').forEach((area) => {
    const acende = (ev) => {
      const li = ev.target.closest('li[data-linha]');
      if (li) $$('li[data-linha]', area).forEach((x) => x.classList.toggle('par', x.dataset.linha === li.dataset.linha));
    };
    ['mouseover', 'focusin', 'click'].forEach((t) => area.addEventListener(t, acende));
  });

  const aula = document.querySelector('.aula');
  const concluir = document.querySelector('[data-concluir]');
  if (concluir) {
    const pintar = () => { concluir.textContent = feitas.has(aula.dataset.aula) ? 'Concluída. Desmarcar' : 'Marcar como concluída'; };
    concluir.onclick = () => {
      const k = aula.dataset.aula;
      feitas.has(k) ? feitas.delete(k) : feitas.add(k);
      guarda.gravar('curso-feitas', [...feitas]);
      pintar();
    };
    pintar();
  }

  const busca = document.getElementById('busca');
  if (busca) {
    const limpo = (t) => t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
    const itens = $$('.aulas li[data-busca]').map((li) => [li, limpo(li.dataset.busca)]);
    const niveis = $$('.nivel');
    const abertos = niveis.map((n) => n.open);
    itens.forEach(([li]) => li.classList.toggle('feita', feitas.has(li.dataset.aula)));
    const p = document.querySelector('.progresso');
    p.textContent = `Você concluiu ${itens.filter(([li]) => li.classList.contains('feita')).length} de ${p.dataset.total} aulas prontas.`;
    busca.oninput = () => {
      const termos = limpo(busca.value).split(/\s+/).filter(Boolean);
      let n = 0;
      itens.forEach(([li, t]) => { const ok = termos.every((x) => t.includes(x)); li.hidden = !ok; n += ok; });
      $$('.aulas .bloco').forEach((b) => { b.hidden = termos.length > 0; });
      niveis.forEach((d, k) => { const tem = $$('li[data-busca]:not([hidden])', d).length > 0; d.hidden = !tem; d.open = termos.length ? tem : abertos[k]; });
      document.querySelector('.achados').textContent = termos.length ? (n ? `${n} aulas encontradas.` : 'Nenhuma aula encontrada. Tente uma palavra mais curta.') : '';
    };
  }
})();
