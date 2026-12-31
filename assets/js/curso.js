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
    parte: (a, b) => `${a} of ${b} finished`, liga: (l) => (l.length ? `Depends on, or supports, modules ${l.join(', ')}.` : ''), continuar: 'Continue the course', parou: (x) => `You stopped at “${x}”.`, fechar: 'Close',
    aqui: 'You were further down.', voltar: 'Go back there', digite: 'Type a word from the title or the subject.', nivel: 'Module', sua: 'Your answer. It stays only on this device.', achar: 'Search for a lesson',
  } : {
    ligar: 'Ligar movimento', pausar: 'Pausar movimento', dica: 'Arraste para o lado para ver o desenho inteiro.',
    entra: ' O laço entra em mais uma volta.', sai: ' O laço terminou.', linha: 'Linha', nada: 'Nada rodou ainda. A memória está vazia.',
    passo: (i, n) => `passo ${i} de ${n}`, tocar: '▶ Tocar', parar: '❚❚ Pausar', dentro: 'na tabela', fora: 'fora da tabela',
    feita: 'Concluída. Desmarcar', marcar: 'Marcar como concluída', progresso: (a, b) => `Você concluiu ${a} de ${b} aulas.`,
    respondidas: (a, b) => `${a} de ${b} respondidas`, faltam: (n) => `${n} questões ainda sem resposta. Entregar assim mesmo?`, passou: 'Você passou', nao: 'Ainda não',
    nota: (r, a, b, c) => `${r}: ${a} pontos de ${b}. Para passar são ${c}.`,
    treino: (a, b) => (a === b ? `Todos os ${b} resolvidos. Muito bem.` : `Você resolveu ${a} de ${b}.`), resolvi: 'Resolvi', desfaz: 'Resolvido. Desmarcar',
    achou: (n) => (n === 1 ? '1 aula encontrada.' : `${n} aulas encontradas.`), nenhuma: 'Nenhuma aula encontrada. Tente uma palavra mais curta.',
    parte: (a, b) => `${a} de ${b} concluídas`, liga: (l) => (l.length ? `Depende dos módulos ${l.join(', ')}, ou sustenta esses módulos.` : ''), continuar: 'Continuar o curso', parou: (x) => `Você parou em “${x}”.`, fechar: 'Fechar',
    aqui: 'Você estava mais adiante.', voltar: 'Voltar para lá', digite: 'Digite uma palavra do título ou do assunto.', nivel: 'Módulo', sua: 'Sua resposta. Ela fica só neste aparelho.', achar: 'Buscar uma aula',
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
      if (feitas.has(k) && !document.documentElement.classList.contains('parado')) concluir.animate([{ boxShadow: '0 0 0 0 #f97316aa' }, { boxShadow: '0 0 0 2.4rem #f9731600' }], { duration: 700, easing: 'ease-out' });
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

  const limpo = (t) => t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const no = (tag, props = {}, ...filhos) => { const el = Object.assign(document.createElement(tag), props); el.append(...filhos); return el; };
  const parado = () => document.documentElement.classList.contains('parado');

  // Início: progresso, busca na própria página e a prancha.
  const busca = document.getElementById('busca');
  if (busca) {
    const itens = $$('.aulas li[data-busca]').map((li) => [li, limpo(li.dataset.busca)]);
    const niveis = $$('.nivel[data-n]');
    itens.forEach(([li]) => li.classList.toggle('feita', feitas.has(li.dataset.aula)));
    const p = document.querySelector('.progresso'), quantas = $$('.feita').length;
    p.textContent = quantas ? T.progresso(quantas, Number(p.dataset.total).toLocaleString(document.documentElement.lang)) : '';
    niveis.forEach((d) => { const c = d.querySelector('.conta'), n = $$('.feita', d).length; if (n) c.textContent = T.parte(n, +c.dataset.total); });
    busca.oninput = () => {
      const termos = limpo(busca.value).split(/\s+/).filter(Boolean);
      let n = 0;
      itens.forEach(([li, t]) => { const ok = termos.every((x) => t.includes(x)); li.hidden = !ok; n += ok; });
      $$('.nivel[data-n] .bloco').forEach((b) => { b.hidden = termos.length > 0; });
      niveis.forEach((d) => { const tem = $$('li[data-busca]:not([hidden])', d).length > 0; d.hidden = !tem; d.open = termos.length > 0 && tem; });
      document.querySelector('.achados').textContent = termos.length ? (n ? T.achou(n) : T.nenhuma) : '';
    };

    const placa = document.querySelector('.prancha'), leitura = document.querySelector('[data-leitura]'), padrao = leitura.textContent;
    const setores = $$('.setor', placa), cordas = $$('.cordas path', placa);
    const nome = Object.fromEntries(niveis.map((d) => [d.dataset.n, d.querySelector('.t strong').textContent]));
    $$('.tracos path', placa).forEach((t) => t.classList.toggle('feito', feitas.has(t.dataset.a)));
    const focar = (n) => {
      placa.classList.toggle('foco', !!n);
      const perto = new Set();
      cordas.forEach((c) => { const liga = n && (c.dataset.de === n || c.dataset.para === n); c.classList.toggle('liga', !!liga); if (liga) perto.add(c.dataset.de === n ? c.dataset.para : c.dataset.de); });
      setores.forEach((s) => { s.classList.toggle('aceso', s.dataset.n === n); s.classList.toggle('vizinho', perto.has(s.dataset.n)); });
      if (n) leitura.replaceChildren(no('b', {}, nome[n]), T.liga([...perto].sort((a, b) => a - b)));
      else leitura.textContent = padrao;
    };
    // Espera um instante antes de trocar: passar o mouse depressa não faz a prancha piscar.
    let espera = 0;
    const daqui = (n) => { clearTimeout(espera); espera = setTimeout(() => focar(n), 90); };
    setores.forEach((s, k) => {
      s.style.setProperty('--i', k);
      s.addEventListener('pointerenter', () => daqui(s.dataset.n));
      s.addEventListener('focus', () => focar(s.dataset.n));
      s.addEventListener('blur', () => focar(''));
    });
    placa.addEventListener('pointerleave', () => daqui(''));
    if (!parado()) placa.classList.add('grava');

    // Escada: um degrau aberto por vez; abre no primeiro que ainda tem aula por concluir.
    const escada = document.querySelector('.escada'), botoes = $$('button', escada), paineis = $$('.degrau');
    const mostrar = (k, entra) => {
      botoes.forEach((b, n) => b.setAttribute('aria-pressed', n === k));
      paineis.forEach((p, n) => { p.hidden = n !== k; p.classList.toggle('entra', entra && n === k); });
      guarda.gravar('curso-degrau', k);
    };
    const partes = botoes.map((b) => { const c = b.dataset.aulas.split(' '); return c.filter((x) => feitas.has(x)).length / c.length; });
    botoes.forEach((b, k) => { b.style.setProperty('--p', `${partes[k] * 100}%`); b.onclick = () => mostrar(k, true); });
    const pedido = /^#degrau-(\d+)$/.exec(location.hash);
    mostrar(pedido ? pedido[1] - 1 : guarda.ler('curso-degrau', 0), false);
    if (!parado()) new IntersectionObserver(([x], o) => { if (x.isIntersecting) { escada.classList.add('sobe'); o.disconnect(); } }, {threshold: .3}).observe(escada);

    const link = Object.fromEntries($$('.aulas li[data-aula]').map((li) => [li.dataset.aula, li.querySelector('a')]));
    const ultima = guarda.ler(`curso-onde-${en ? 'en' : 'pt'}`, null), ir = document.querySelector('[data-continuar]');
    if (ultima && link[ultima]) {
      ir.href = link[ultima].href; ir.textContent = T.continuar;
      document.querySelector('[data-retomar]').textContent = T.parou(link[ultima].lastChild.textContent);
    }
    const abrir = () => { const d = /^#\w+$/.test(location.hash) && document.querySelector(`details${location.hash}`); if (d) { d.open = true; d.scrollIntoView(); } };
    addEventListener('hashchange', abrir);
    document.addEventListener('click', (ev) => { const a = ev.target.closest('a[href^="#n"]'); if (a && a.hash === location.hash) abrir(); });
    abrir();
  }

  // Espelho do degrau: seis respostas viram o degrau do meio e o desenho dos seis eixos. Nada sai do aparelho.
  const espelho = document.querySelector('[data-espelho]');
  if (espelho) {
    const fim = document.querySelector('.resultado'), forma = fim.querySelector('.sai'), radar = fim.querySelector('.radar');
    const ponto = (i, v) => { const a = 2 * Math.PI * i / 6, r = 18 + 122 * v / 9; return `${(200 + r * Math.sin(a)).toFixed(1)},${(178 - r * Math.cos(a)).toFixed(1)}`; };
    espelho.onsubmit = (ev) => {
      ev.preventDefault();
      const notas = [0, 1, 2, 3, 4, 5].map((i) => { const x = espelho.querySelector(`[name=e${i}]:checked`); return x ? +x.value : -1; });
      if (notas.includes(-1)) { espelho.querySelector('[role=status]').textContent = espelho.dataset.falta; return; }
      espelho.querySelector('[role=status]').textContent = '';
      const k = Math.floor((([...notas].sort((a, b) => a - b))[2] + ([...notas].sort((a, b) => a - b))[3]) / 2);
      forma.replaceChildren(); forma.setAttribute('points', notas.map((v, i) => ponto(i, v + 1)).join(' '));
      fim.querySelectorAll('.radar circle').forEach((c, i) => { const [x, y] = ponto(i, notas[i] + 1).split(','); c.setAttribute('cx', x); c.setAttribute('cy', y); });
      fim.querySelector('.chega').setAttribute('points', [0, 1, 2, 3, 4, 5].map((i) => ponto(i, k + 1)).join(' '));
      radar.setAttribute('class', `radar d${k}`);
      fim.querySelectorAll('[data-leitura-do]').forEach((x) => { x.hidden = +x.dataset.leituraDo !== k; });
      fim.hidden = false; guarda.gravar('curso-degrau', k); fim.scrollIntoView({block: 'start'});
    };
  }

  // Aula: posição, partes lidas, quanto ler e volta ao ponto em que parou.
  if (aula) {
    const eu = aula.dataset.aula, partes = $$('.passo'), menu = Object.fromEntries($$('.trilho-aula .indice a').map((a) => [a.hash.slice(1), a]));
    guarda.gravar(`curso-onde-${en ? 'en' : 'pt'}`, eu);
    const lugar = guarda.ler('curso-lugar', {}), antes = lugar[eu];
    let espera = 0;
    const medir = () => {
      espera = 0;
      const alto = document.documentElement.scrollHeight - innerHeight, meio = innerHeight * 0.4;
      document.documentElement.style.setProperty('--lido', alto > 0 ? Math.min(1, scrollY / alto) : 0);
      let atual = 0;
      partes.forEach((s, k) => { if (s.getBoundingClientRect().top < meio) atual = k; });
      const r = partes[atual].getBoundingClientRect(), dentro = Math.max(0, Math.min(1, (meio - r.top) / r.height));
      partes.forEach((s, k) => { const a = menu[s.id]; a.classList.toggle('lida', k < atual); k === atual ? a.setAttribute('aria-current', 'location') : a.removeAttribute('aria-current'); });
      if (scrollY > 900) { lugar[eu] = [partes[atual].id, +dentro.toFixed(3)]; } else delete lugar[eu];
    };
    addEventListener('scroll', () => { espera ||= requestAnimationFrame(medir); }, { passive: true });
    addEventListener('pagehide', () => { const ks = Object.keys(lugar); ks.slice(0, Math.max(0, ks.length - 200)).forEach((k) => delete lugar[k]); guarda.gravar('curso-lugar', lugar); });
    medir();
    const ler = document.querySelector('.ler');
    if (ler) {
      const usar = (v) => { aula.classList.toggle('so-curta', v === 'curta'); guarda.gravar('curso-ler', v); medir(); };
      ler.hidden = false;
      const v = guarda.ler('curso-ler', 'tudo');
      ler.querySelector(`[value="${v}"]`).checked = true;
      usar(v);
      ler.addEventListener('change', (ev) => usar(ev.target.value));
      // Um link para o texto completo precisa abri-lo.
      addEventListener('hashchange', () => { const a = document.getElementById(location.hash.slice(1)); if (a && !a.offsetParent && a.closest('.fundo')) { ler.querySelector('[value="tudo"]').checked = true; usar('tudo'); a.scrollIntoView(); } });
    }
    if (antes && !location.hash && document.getElementById(antes[0])) {
      const faixa = no('div', { className: 'volta-ler', role: 'status' }), some = () => faixa.remove();
      faixa.append(no('p', {}, T.aqui), no('button', { type: 'button', className: 'principal', onclick() { const s = document.getElementById(antes[0]).getBoundingClientRect(); scrollTo({ top: scrollY + s.top + s.height * antes[1] - innerHeight * 0.4 }); some(); } }, T.voltar), no('button', { type: 'button', ariaLabel: T.fechar, onclick: some }, '✕'));
      document.body.append(faixa);
      setTimeout(some, 12000);
    }

    // A citação abre ao lado do texto, sem tirar a pessoa da leitura.
    let balao = null;
    const fecha = () => { if (balao) { balao.remove(); balao = null; } };
    document.addEventListener('click', (ev) => {
      const a = ev.target.closest('.cita a');
      const mesma = balao && a && balao.dataset.de === a.hash + a.id;
      if (!(balao && balao.contains(ev.target))) fecha();
      const fonte = a && document.getElementById(a.hash.slice(1));
      if (!fonte || mesma) return;
      ev.preventDefault();
      balao = no('div', { className: 'balao', role: 'note', tabIndex: -1 });
      balao.dataset.de = a.hash + a.id;
      balao.append(...[...fonte.cloneNode(true).childNodes].filter((x) => !(x.classList && x.classList.contains('voltas'))));
      document.body.append(balao);
      const r = a.getBoundingClientRect();
      balao.style.left = `${Math.max(12, Math.min(r.left, innerWidth - balao.offsetWidth - 12))}px`;
      balao.style.top = `${scrollY + (r.bottom + balao.offsetHeight + 20 > innerHeight ? r.top - balao.offsetHeight - 8 : r.bottom + 8)}px`;
    });
    addEventListener('keydown', (ev) => { if (ev.key === 'Escape') fecha(); });

    // Escrever antes de ver a solução ajuda a lembrar. O texto fica só neste aparelho.
    const notas = guarda.ler(`curso-resp-${eu}`, {});
    $$('.q-exercicio').forEach((q, k) => {
      const area = no('textarea', { id: `resp-${k}`, value: notas[k] || '' });
      area.oninput = () => { area.value ? (notas[k] = area.value) : delete notas[k]; guarda.gravar(`curso-resp-${eu}`, notas); };
      q.append(no('div', { className: 'resposta' }, no('label', { htmlFor: area.id }, T.sua), area));
    });
  }

  // Quadros e desenhos ampliam em uma janela.
  const ampliar = (peca, legenda) => {
    const d = no('dialog', { className: 'amplia', ariaLabel: legenda });
    const copia = peca.cloneNode(true);
    copia.removeAttribute('loading'); copia.removeAttribute('style'); copia.removeAttribute('class');
    d.append(copia, no('p', {}, legenda), no('button', { type: 'button', onclick: () => d.close() }, T.fechar));
    d.addEventListener('click', (ev) => { if (ev.target === d || ev.target === copia) d.close(); });
    d.addEventListener('close', () => d.remove());
    document.body.append(d);
    d.showModal();
  };
  document.addEventListener('click', (ev) => {
    const b = ev.target.closest('[data-amplia]'), arte = ev.target.closest('.arte');
    if (b) ampliar(b.querySelector('img'), b.closest('figure').querySelector('figcaption').innerText);
    else if (arte && ev.target.closest('img')) ampliar(ev.target.closest('img'), arte.closest('figure').querySelector('figcaption')?.innerText || '');
  });

  const filtro = document.getElementById('filtro-nivel');
  if (filtro) filtro.onchange = () => $$('.galeria li').forEach((li) => { li.hidden = !!filtro.value && li.dataset.n !== filtro.value; });

  // Busca em qualquer página: botão do topo ou a tecla "/".
  const chamar = document.querySelector('[data-busca-em]');
  let lista = null;
  const abrirBusca = async () => {
    if (document.querySelector('dialog[open]')) return;
    const d = no('dialog', { className: 'achar', ariaLabel: T.achar }), campo = no('input', { type: 'search', ariaLabel: T.achar, placeholder: T.achar, autocomplete: 'off' });
    const ol = no('ol'), aviso = no('p', { role: 'status' }, T.digite), form = no('form', { method: 'dialog' }, campo, no('button', { type: 'submit' }, T.fechar));
    d.append(form, ol, aviso);
    d.addEventListener('close', () => d.remove());
    d.addEventListener('click', (ev) => { if (ev.target === d) d.close(); });
    document.body.append(d);
    d.showModal();
    lista ||= await fetch(chamar.dataset.buscaEm).then((r) => r.json()).then((l) => l.map((x) => [...x, limpo(`${x[0]} ${x[1]} ${x[2]}`), limpo(x[1])]));
    const raiz = chamar.dataset.raiz;
    const procurar = () => {
      const termos = limpo(campo.value).split(/\s+/).filter(Boolean);
      const achadas = termos.length ? lista.filter((x) => termos.every((t) => x[6].includes(t))) : [];
      const peso = (x) => termos.reduce((s, t) => s + (x[7].startsWith(t) ? 3 : x[7].includes(t) ? 2 : 0), 0);
      ol.replaceChildren(...achadas.sort((a, b) => peso(b) - peso(a) || a[0] - b[0]).slice(0, 12).map((x) => no('li', {}, no('a', { href: raiz + x[4] }, no('img', { src: `${raiz}assets/artigos/${x[5]}.webp`, alt: '', loading: 'lazy' }), no('strong', {}, x[1]), no('small', {}, `${x[2]}. ${T.nivel} ${x[3]}, ${en ? 'lesson' : 'aula'} ${x[0]}`)))));
      aviso.textContent = !termos.length ? T.digite : achadas.length ? T.achou(achadas.length) : T.nenhuma;
    };
    campo.oninput = procurar;
    form.addEventListener('submit', (ev) => { const a = ol.querySelector('a'); if (ev.submitter === null || document.activeElement === campo) { if (a) { ev.preventDefault(); a.click(); } } });
    d.addEventListener('keydown', (ev) => {
      if (!['ArrowDown', 'ArrowUp'].includes(ev.key)) return;
      ev.preventDefault();
      const ls = [campo, ...$$('a', ol)], k = ls.indexOf(document.activeElement);
      ls[(k + (ev.key === 'ArrowDown' ? 1 : -1) + ls.length) % ls.length].focus();
    });
    procurar();
  };
  if (chamar && window.HTMLDialogElement) {
    chamar.addEventListener('click', (ev) => { ev.preventDefault(); abrirBusca(); });
    addEventListener('keydown', (ev) => { if (ev.key === '/' && !ev.ctrlKey && !ev.metaKey && !ev.target.closest('input,textarea,select')) { ev.preventDefault(); abrirBusca(); } });
  }
  document.addEventListener('click', (ev) => { $$('.mais[open]').forEach((m) => { if (!m.contains(ev.target)) m.open = false; }); });
})();
