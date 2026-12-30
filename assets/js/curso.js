(() => {
  'use strict';
  // O progresso é um conforto: sem armazenamento, tudo continua funcionando.
  const guarda = {
    ler(k, d) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } },
    gravar(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* navegação privada */ } },
  };
  // Só os textos que mudam durante o uso. O resto já vem escrito na página.
  const en = document.documentElement.lang.startsWith('en');
  const T = en ? {
    ligar: 'Turn motion on', pausar: 'Pause motion', dica: 'Drag sideways to see the whole drawing.',
    entra: ' The loop goes round again.', sai: ' The loop has ended.', linha: 'Line', nada: 'Nothing has run yet. Memory is empty.',
    passo: (i, n) => `step ${i} of ${n}`, tocar: '▶ Play', parar: '❚❚ Pause', dentro: 'in the table', fora: 'out of the table',
    feita: 'Done. Undo', marcar: 'Mark as done', progresso: (a, b) => `You have finished ${a} of ${b} lessons.`,
    respondidas: (a, b) => `${a} of ${b} answered`, faltam: (n) => `${n} questions have no answer yet. Hand in anyway?`, passou: 'You passed', nao: 'Not yet',
    nota: (r, a, b, c) => `${r}: ${a} points out of ${b}. The pass mark is ${c}.`,
    treino: (a, b) => (a === b ? `All ${b} solved. Well done.` : `You have solved ${a} of ${b}.`), resolvi: 'I solved it', desfaz: 'Solved. Undo',
    achou: (n) => (n === 1 ? '1 lesson found.' : `${n} lessons found.`), nenhuma: 'No lessons found. Try a shorter word.',
  } : {
    ligar: 'Ligar movimento', pausar: 'Pausar movimento', dica: 'Arraste para o lado para ver o desenho inteiro.',
    entra: ' O laço entra em mais uma volta.', sai: ' O laço terminou.', linha: 'Linha', nada: 'Nada rodou ainda. A memória está vazia.',
    passo: (i, n) => `passo ${i} de ${n}`, tocar: '▶ Tocar', parar: '❚❚ Pausar', dentro: 'na tabela', fora: 'fora da tabela',
    feita: 'Concluída. Desmarcar', marcar: 'Marcar como concluída', progresso: (a, b) => `Você concluiu ${a} de ${b} aulas.`,
    respondidas: (a, b) => `${a} de ${b} respondidas`, faltam: (n) => `${n} questões ainda sem resposta. Entregar assim mesmo?`, passou: 'Você passou', nao: 'Ainda não',
    nota: (r, a, b, c) => `${r}: ${a} pontos de ${b}. Para passar são ${c}.`,
    treino: (a, b) => (a === b ? `Todos os ${b} resolvidos. Muito bem.` : `Você resolveu ${a} de ${b}.`), resolvi: 'Resolvi', desfaz: 'Resolvido. Desmarcar',
    achou: (n) => (n === 1 ? '1 aula encontrada.' : `${n} aulas encontradas.`), nenhuma: 'Nenhuma aula encontrada. Tente uma palavra mais curta.',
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
    chave.textContent = parar ? T.ligar : T.pausar;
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
    dica.textContent = T.dica;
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
        li.append(no('b', a.nome.startsWith('_delta_log') ? '' : a.vivo ? T.dentro : T.fora));
        return li;
      }));
      // Desenhos ligados à execução mostram o valor real de uma variável.
      if (cena) $$('[data-valor]', cena).forEach((el) => {
        const v = p && p.vars[el.dataset.valor];
        el.textContent = v == null ? (el.dataset.vazio || '') : v.replace(/^'|'$/g, '') + (el.dataset.depois || '');
      });
      const volta = p && p.laco ? (p.laco === 'entra' ? T.entra : T.sai) : '';
      palco.querySelector('.agora').textContent = p ? `${T.linha} ${p.linha}. ${explica[p.linha] || ''}${volta}` : T.nada;
      palco.querySelector('output').textContent = T.passo(i, passos.length);
      barra.value = i;
      ant.disabled = i === 0;
      prox.disabled = i === passos.length;
    };
    const parar = () => { clearInterval(relogio); relogio = null; tocar.textContent = T.tocar; };
    const ir = (n) => { i = Math.max(0, Math.min(passos.length, n)); mostrar(); };
    ant.onclick = () => { parar(); ir(i - 1); };
    prox.onclick = () => { parar(); ir(i + 1); };
    barra.oninput = () => { parar(); ir(+barra.value); };
    tocar.onclick = () => {
      if (relogio) return parar();
      if (i === passos.length) i = 0;
      ir(i + 1);
      tocar.textContent = T.parar;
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
    const pintar = () => { concluir.textContent = feitas.has(aula.dataset.aula) ? T.feita : T.marcar; };
    concluir.onclick = () => {
      const k = aula.dataset.aula;
      feitas.has(k) ? feitas.delete(k) : feitas.add(k);
      guarda.gravar('curso-feitas', [...feitas]);
      pintar();
    };
    pintar();
  }

  // Exercícios resolvidos ficam guardados só neste navegador.
  $$('[data-pratique]').forEach((area) => {
    const nome = `curso-treino-${area.dataset.pratique}`;
    const certos = new Set(guarda.ler(nome, []));
    const placar = area.querySelector('.placar');
    const pintar = () => {
      $$('.treino', area).forEach((d) => d.classList.toggle('feito', certos.has(d.dataset.n)));
      $$('[data-treino]', area).forEach((b) => { b.textContent = certos.has(b.dataset.treino) ? T.desfaz : T.resolvi; });
      placar.textContent = T.treino(certos.size, +placar.dataset.total);
    };
    area.addEventListener('click', (ev) => {
      const n = ev.target.dataset && ev.target.dataset.treino;
      if (!n) return;
      certos.has(n) ? certos.delete(n) : certos.add(n);
      guarda.gravar(nome, [...certos]);
      pintar();
    });
    pintar();
  });

  // Prova: tempo, nota por assunto e correção só depois de entregar.
  $$('form[data-prova]').forEach((prova) => {
    const { minutos, corte, total } = prova.dataset;
    const [comecar, barra, nota, caderno] = ['[data-comecar]', '.barra-prova', '.nota', '.caderno'].map((s) => prova.querySelector(s));
    const questoes = $$('fieldset', prova), relogio = prova.querySelector('.relogio');
    let fim = 0, tique = null;
    const marcada = (q) => q.querySelector('input:checked');
    const contar = () => { prova.querySelector('.respondidas').textContent = T.respondidas(questoes.filter(marcada).length, questoes.length); };
    caderno.hidden = true;
    comecar.hidden = false;
    $$('.gabarito', prova).forEach((g) => { g.hidden = true; });
    const entregar = () => {
      clearInterval(tique);
      const soma = (qs) => qs.reduce((s, q) => s + Number(marcada(q)?.value || 0), 0);
      const pontos = soma(questoes), passou = pontos >= corte, cheio = total / questoes.length;
      nota.querySelector('.lema').textContent = T.nota(passou ? T.passou : T.nao, pontos, total, corte);
      $$('.dominio', nota).forEach((d) => {
        const qs = questoes.filter((q) => q.dataset.dominio === d.dataset.dominio), parte = soma(qs) / (qs.length * cheio);
        d.querySelector('i').style.width = `${parte * 100}%`;
        d.classList.toggle('baixo', parte < corte / total);
        d.querySelector('output').textContent = `${soma(qs)}/${qs.length * cheio}`;
      });
      questoes.forEach((q) => { $$('input', q).forEach((i) => { i.disabled = true; }); const g = q.querySelector('.gabarito'); g.hidden = false; g.open = true; });
      const nome = `curso-prova-${prova.dataset.prova}`, antes = guarda.ler(nome, { pontos: -1 });
      if (pontos > antes.pontos) guarda.gravar(nome, { pontos, passou, dia: new Date().toISOString().slice(0, 10) });
      barra.hidden = true;
      nota.hidden = false;
      nota.focus();
    };
    comecar.onclick = () => {
      comecar.hidden = true; barra.hidden = false; caderno.hidden = false;
      fim = Date.now() + minutos * 60000;
      const pintar = () => {
        const s = Math.max(0, Math.round((fim - Date.now()) / 1000));
        relogio.textContent = `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;
        if (!s) entregar();
      };
      tique = setInterval(pintar, 1000);
      pintar(); contar();
    };
    prova.addEventListener('change', contar);
    prova.addEventListener('submit', (ev) => {
      ev.preventDefault();
      const faltam = questoes.filter((q) => !marcada(q)).length;
      if (!faltam || confirm(T.faltam(faltam))) entregar();
    });
  });

  const busca = document.getElementById('busca');
  if (busca) {
    const limpo = (t) => t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
    const itens = $$('.aulas li[data-busca]').map((li) => [li, limpo(li.dataset.busca)]);
    const niveis = $$('.nivel:not(.provas)');
    const abertos = niveis.map((n) => n.open);
    itens.forEach(([li]) => li.classList.toggle('feita', feitas.has(li.dataset.aula)));
    const p = document.querySelector('.progresso');
    p.textContent = T.progresso(itens.filter(([li]) => li.classList.contains('feita')).length, Number(p.dataset.total).toLocaleString(document.documentElement.lang));
    busca.oninput = () => {
      const termos = limpo(busca.value).split(/\s+/).filter(Boolean);
      let n = 0;
      itens.forEach(([li, t]) => { const ok = termos.every((x) => t.includes(x)); li.hidden = !ok; n += ok; });
      $$('.aulas .bloco').forEach((b) => { b.hidden = termos.length > 0; });
      niveis.forEach((d, k) => { const tem = $$('li[data-busca]:not([hidden])', d).length > 0; d.hidden = !tem; d.open = termos.length ? tem : abertos[k]; });
      document.querySelector('.achados').textContent = termos.length ? (n ? T.achou(n) : T.nenhuma) : '';
    };
  }
})();
