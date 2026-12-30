(() => {
  'use strict';
  // Lê a aula em voz alta: com a gravação, se a página disser que ela existe, ou com a voz do aparelho.
  // Nada toca sozinho, e nada é pedido à rede antes do primeiro toque.
  const area = document.querySelector('[data-ouvir]');
  if (!area) return;
  const T = JSON.parse(area.dataset.textos);
  const $ = (s) => area.querySelector(s);
  const aula = area.closest('.aula');
  const [abre, aviso, barra, estado, onde] = ['.ouvir-abre', '.ouvir-aviso', '.ouvir-barra', '.ouvir-estado', '.ouvir-onde'].map($);
  const [toca, vel, voz] = ['[data-ouvir-toca]', '[data-ouvir-vel]', '[data-ouvir-voz]'].map($);
  const sintese = 'speechSynthesis' in window && 'SpeechSynthesisUtterance' in window ? window.speechSynthesis : null;
  const gravacao = area.dataset.gravacao;

  const NOME = 'curso-ouvir';
  let gosto = {};
  try { gosto = JSON.parse(localStorage.getItem(NOME)) || {}; } catch { /* navegação privada */ }
  const lembrar = (novo) => {
    Object.assign(gosto, novo);
    try { localStorage.setItem(NOME, JSON.stringify(gosto)); } catch { /* idem */ }
  };

  // Do HTML aos trechos ---------------------------------------------------------------
  const PULA = '.trilho,.meta,.capa,.indice,.palco,.codigo,.tela,.navegador,.pares .leitura,.pratique,.fecha,.vizinhas,.dica-rolagem,'
    + '.credito,.cita,.ordem,.s-fontes,.fontes:not(.casos),details,nav,svg,button,script,pre,[data-ouvir],[aria-hidden=true]';
  const BLOCO = 'P,DIV,UL,OL,LI,H1,H2,H3,H4,SECTION,HEADER,FIGURE,FIGCAPTION,SMALL,TABLE,DETAILS,NAV'.split(',');
  const MAXIMO = 150; // no Chrome, uma fala com mais de uns 15 segundos pode ser cortada no meio
  const ABREVIA = /(?:\b(?:e\.g|i\.e|cf|vs|etc|Dr|Mr|Mrs|Ms|Prof|St|Fig|Eq|No|al|pp?|ch|sec|approx)|\b[A-Z])\.$|^\d+\.$/;

  const frases = (texto) => {
    const saida = [];
    let resto = '';
    for (const p of texto.replace(/([.!?…]["'”’)\]]*) (?=["'“‘([]*[A-Z0-9])/g, '$1\n').split('\n')) {
      resto = resto ? `${resto} ${p}` : p;
      if (!ABREVIA.test(resto)) { saida.push(resto); resto = ''; }
    }
    return resto ? [...saida, resto] : saida;
  };
  const cortar = (frase) => {
    const saida = [];
    let f = frase;
    while (f.length > MAXIMO) {
      const janela = f.slice(0, Math.min(MAXIMO, Math.ceil(f.length * 0.65))); // sem deixar uma sobra de uma palavra
      const pausa = Math.max(...[', ', '; ', ': ', ') '].map((x) => janela.lastIndexOf(x)));
      const espaco = janela.lastIndexOf(' ');
      const fim = pausa > 40 ? pausa + 1 : espaco > 0 ? espaco : janela.length;
      saida.push(f.slice(0, fim).trim());
      f = f.slice(fim).trim();
    }
    return f ? [...saida, f] : saida;
  };

  // A gravação cobre a parte principal; o texto longo (.fundo) fica com a voz do aparelho.
  const colher = (principal) => {
    const pula = principal ? `${PULA},.fundo` : PULA;
    const lista = [];
    let frase = 0, titulo = '';
    const por = (el, bruto) => {
      const texto = bruto.replace(/\s+/g, ' ').replace(/(\w)\(\)/g, '$1').replace(/\s+([,.;:!?)])/g, '$1').trim();
      if (!/[\p{L}\p{N}]/u.test(texto)) return;
      const alvo = el.closest('p,li,h1,h2,h3,h4,figcaption,.formula,.rola') || el;
      for (const f of frases(texto)) {
        frase += 1;
        for (const parte of cortar(f)) if (/[\p{L}\p{N}]/u.test(parte)) lista.push({ el: alvo, texto: parte, frase });
      }
    };
    const andar = (el) => {
      let solto = '', formulas = 0;
      const soltar = () => { por(el, solto); solto = ''; formulas = 0; };
      const juntar = (no) => {
        if (no.nodeType === 3) { solto += no.data; return; }
        if (no.nodeType !== 1 || no.matches(pula)) return;
        const nome = no.nodeName.toUpperCase();
        if (nome === 'MATH') {
          // Um símbolo sozinho se lê; fórmula de verdade se olha na página.
          const x = no.textContent.trim();
          solto += /^(?:\p{L}|[\d.,]+)$/u.test(x) ? x : formulas++ ? T.formula_curta : T.formula;
        } else if (nome === 'CODE') solto += no.textContent.replace(/_/g, ' ');
        else if (nome === 'BR') solto += ' ';
        else if (no.matches('.num')) solto += `${T.linha.replace('{n}', no.textContent)} `;
        else if (BLOCO.includes(nome) || no.matches('.como,figcaption>strong')) { soltar(); andar(no); }
        else no.childNodes.forEach(juntar);
      };
      if (el.matches('.formula')) return por(el, `${T.formula[0].toUpperCase()}${T.formula.slice(1)}.`);
      if (el.matches('.rola,table')) {
        return por(el, T.tabela.replace('{titulo}', el.getAttribute('aria-label') || titulo));
      }
      if (el.matches('figcaption')) por(el, T.figura);
      el.childNodes.forEach(juntar);
      if (/^H[1-4]$/.test(el.nodeName)) titulo = solto.replace(/\s+/g, ' ').trim();
      soltar();
    };
    andar(aula);
    return lista;
  };
  // Quem grava usa a mesma lista. A versão muda quando o texto muda, e gravação velha não é tocada.
  const versao = (lista) => {
    let h = 5381;
    for (const c of lista.map((x) => x.texto).join('\n')) h = (Math.imul(h, 33) ^ c.codePointAt(0)) >>> 0;
    return h.toString(16);
  };
  window.sopaOuvir = () => {
    const lista = colher(true);
    return { versao: versao(lista), trechos: lista.map((x) => x.texto), frases: lista.map((x) => x.frase) };
  };

  // Vozes -------------------------------------------------------------------------------
  const BOAS = /serena|kate|stephanie|daniel|oliver|jamie|martha|arthur|sonia|libby|ryan|google uk english female/i;
  const BRINCADEIRA = /^(?:albert|bad news|bahh|bells|boing|bubbles|cellos|eddy|flo|fred|good news|grandma|grandpa|jester|junior|organ|ralph|reed|rocko|sandy|shelley|superstar|trinoids|whisper|wobble|zarvox)\b/i;
  const lingua = (v) => v.lang.replace('_', '-');
  const nota = (v) => (/^en-GB/i.test(lingua(v)) ? 100 : 0) + (v.localService ? 50 : 0)
    + (/premium|enhanced|natural|neural/i.test(v.name) ? 40 : 0) + (BOAS.test(v.name) ? 20 : 0);
  const vozes = () => {
    const inglesas = (sintese ? sintese.getVoices() : []).filter((v) => /^en(?:-|$)/i.test(lingua(v)));
    const serias = inglesas.filter((v) => !BRINCADEIRA.test(v.name));
    return (serias.length ? serias : inglesas).sort((a, b) => nota(b) - nota(a));
  };

  // Estado ------------------------------------------------------------------------------
  let trechos = [], i = 0, tocando = false, fonte = '', lista = [], escolhida = null;
  let vez = 0, fala = null, vigia = 0, seguir = true, marcado = null;
  let audio = null, inicios = null, temGravacao = !!gravacao;

  const dizer = (texto) => { (barra.hidden ? aviso : estado).textContent = texto; };
  const pintar = () => {
    area.classList.toggle('tocando', tocando);
    const nome = tocando ? T.pausar : barra.hidden ? T.ouvir : T.continuar;
    abre.querySelector('span').textContent = nome;
    toca.setAttribute('aria-label', nome);
    onde.textContent = T.lugar.replace('{i}', trechos.length ? trechos[i].frase : 0).replace('{n}', trechos.length ? trechos.at(-1).frase : 0);
  };
  const calmo = () => matchMedia('(prefers-reduced-motion: reduce)').matches || document.documentElement.classList.contains('parado');
  const marcar = () => {
    const el = trechos[i].el;
    if (el !== marcado) {
      if (marcado) marcado.classList.remove('lendo');
      marcado = el;
      el.classList.add('lendo');
    }
    if (seguir) {
      const r = el.getBoundingClientRect(), livre = innerHeight - barra.offsetHeight;
      const topo = document.querySelector('.topo')?.offsetHeight || 0;
      if (r.top < topo || r.bottom > livre - 8) {
        el.scrollIntoView({ block: r.height > livre * 0.6 ? 'start' : 'center', behavior: calmo() ? 'instant' : 'smooth' });
      }
    }
    pintar();
  };
  const calar = () => {
    vez += 1;
    clearInterval(vigia);
    fala = null;
    if (sintese && (sintese.speaking || sintese.pending)) sintese.cancel();
    if (audio) audio.pause();
  };
  const pausar = (texto = '') => { tocando = false; calar(); dizer(texto); pintar(); };
  const terminar = () => {
    pausar(T.fim);
    i = 0;
    if (marcado) marcado.classList.remove('lendo');
    marcado = null;
    pintar();
  };

  // Voz do aparelho: uma fala por trecho. Pausar é parar e voltar ao começo do trecho,
  // porque pause() não funciona em vários celulares.
  const falar = (tentativa = 1) => {
    const ocupada = sintese.speaking || sintese.pending;
    calar();
    const minha = vez;
    marcar();
    const passar = () => {
      if (minha !== vez) return;
      clearInterval(vigia);
      if (i + 1 >= trechos.length) return terminar();
      i += 1;
      falar();
    };
    const travar = () => {
      if (minha !== vez) return;
      if (tentativa < 2) falar(tentativa + 1); else pausar(T.travou);
    };
    const u = new SpeechSynthesisUtterance(trechos[i].texto);
    u.voice = escolhida;
    u.lang = lingua(escolhida);
    u.rate = +vel.value;
    let comecou = 0, quieta = 0;
    const criada = Date.now();
    u.onstart = () => { comecou = comecou || Date.now(); };
    u.onend = passar;
    u.onerror = travar;
    fala = u; // sem esta referência, o navegador pode descartar a fala e o onend se perde
    const pedir = () => { if (minha === vez) sintese.speak(fala); };
    // Depois de cancel(), alguns navegadores engolem um speak() imediato. No primeiro toque não há
    // espera, porque o iPhone só aceita a primeira fala dentro do próprio toque.
    if (ocupada) setTimeout(pedir, 80); else pedir();
    // onend perdido: a síntese ficou quieta depois de começar, ou passou muito do tempo da frase.
    const teto = 6000 + (trechos[i].texto.length * 200) / u.rate;
    vigia = setInterval(() => {
      if (minha !== vez) return;
      const agora = Date.now();
      if (!comecou && sintese.speaking && agora - criada > 1000) comecou = agora;
      if (!comecou) { if (agora - criada > 5000) travar(); return; }
      quieta = sintese.speaking || sintese.pending ? 0 : quieta + 1;
      if (quieta >= 3 || agora - comecou > teto) passar();
    }, 500);
  };

  // Gravação ----------------------------------------------------------------------------
  // Troca a lista de trechos sem perder o lugar: volta ao mesmo elemento, ou ao começo.
  const relistar = () => {
    const onde = trechos[i]?.el;
    trechos = colher(fonte === 'gravacao');
    i = Math.max(0, trechos.findIndex((x) => x.el === onde));
  };
  const cair = () => { // sem arquivo, sem tempos ou com texto diferente: segue com a voz do aparelho
    if (fonte !== 'gravacao') return;
    audio.pause();
    audio = null;
    temGravacao = false;
    const queria = tocando;
    fonte = 'aparelho';
    relistar();
    montarVozes();
    if (!escolhida) return pausar(T.sem_voz);
    if (queria) falar();
  };
  const tocarGravacao = () => {
    if (!audio) {
      audio = new Audio();
      audio.preload = 'none';
      audio.src = `${gravacao}.mp4`;
      audio.onerror = cair;
      audio.onended = terminar;
      audio.ontimeupdate = () => {
        if (!inicios || !tocando || audio.seeking) return;
        let k = i;
        while (k + 1 < inicios.length && inicios[k + 1] <= audio.currentTime + 0.05) k += 1;
        while (k > 0 && inicios[k] > audio.currentTime + 0.05) k -= 1;
        if (k !== i) { i = k; marcar(); }
      };
      const este = audio;
      fetch(`${gravacao}.json`).then((r) => (r.ok ? r.json() : Promise.reject(r.status))).then((d) => {
        if (d.versao !== versao(trechos) || d.inicios.length !== trechos.length) throw new Error('texto mudou');
        inicios = d.inicios;
        if (i && audio === este) audio.currentTime = inicios[i];
      }).catch(() => { if (audio === este) cair(); });
    }
    audio.playbackRate = +vel.value;
    if (inicios && Math.abs(audio.currentTime - inicios[i]) > 0.3 && (inicios[i + 1] <= audio.currentTime || inicios[i] > audio.currentTime)) audio.currentTime = inicios[i];
    marcar();
    const este = audio;
    este.play().catch((erro) => { if (audio === este && tocando && erro.name !== 'AbortError') cair(); });
  };

  // Comandos ----------------------------------------------------------------------------
  const tocar = () => {
    tocando = true;
    seguir = true;
    dizer('');
    if (fonte === 'gravacao') tocarGravacao();
    else if (escolhida) falar();
    else pausar(T.sem_voz);
  };
  const ir = (k) => {
    i = k;
    seguir = true;
    if (audio && inicios) audio.currentTime = inicios[k];
    if (!tocando) return marcar();
    if (fonte === 'gravacao') marcar(); else falar();
  };
  const primeiro = (f) => trechos.findIndex((x) => x.frase === f);
  const pular = (passo) => {
    if (!trechos.length || (fonte === 'gravacao' && !inicios)) return;
    ir(Math.max(0, primeiro(Math.min(trechos.at(-1).frase, Math.max(1, trechos[i].frase + passo)))));
  };
  const montarVozes = () => {
    lista = vozes();
    escolhida = lista.find((v) => v.voiceURI === (escolhida?.voiceURI || gosto.voz)) || lista[0] || null;
    const opcoes = lista.map((v) => new Option(`${v.name}${/^en-GB/i.test(lingua(v)) || /\buk\b/i.test(v.name) ? '' : ` (${lingua(v)})`}${v.localService ? '' : `, ${T.rede}`}`, v.voiceURI));
    if (temGravacao) opcoes.unshift(new Option(T.gravacao, 'gravacao'));
    voz.replaceChildren(...opcoes);
    voz.value = fonte === 'gravacao' ? 'gravacao' : escolhida?.voiceURI || '';
  };
  const semVoz = () => {
    abre.querySelector('span').textContent = T.sem_voz_curto;
    aviso.textContent = T.sem_voz;
  };
  const abrir = () => {
    const temVoz = vozes().length > 0;
    if (!temVoz && !temGravacao) return semVoz();
    fonte = temGravacao && (gosto.fonte !== 'aparelho' || !temVoz) ? 'gravacao' : 'aparelho';
    trechos = colher(fonte === 'gravacao');
    if (!trechos.length) return undefined;
    aviso.textContent = '';
    montarVozes();
    barra.hidden = false;
    document.documentElement.classList.add('ouvindo');
    abre.setAttribute('aria-expanded', 'true');
    tocar();
  };
  const fechar = () => {
    pausar();
    barra.hidden = true;
    document.documentElement.classList.remove('ouvindo');
    abre.setAttribute('aria-expanded', 'false');
    if (marcado) marcado.classList.remove('lendo');
    marcado = null;
    pintar();
    abre.focus();
  };

  let esperando = false;
  abre.addEventListener('click', () => {
    if (!barra.hidden) return tocando ? pausar() : tocar();
    if (esperando) return undefined;
    if (temGravacao || !sintese || sintese.getVoices().length) return abrir();
    // A lista de vozes pode chegar atrasada. Espera um pouco antes de dizer que não há voz.
    esperando = true;
    aviso.textContent = T.procurando;
    const pronto = () => {
      if (!esperando) return;
      esperando = false;
      sintese.removeEventListener?.('voiceschanged', pronto);
      abrir();
    };
    sintese.addEventListener?.('voiceschanged', pronto);
    setTimeout(pronto, 2000);
  });
  toca.addEventListener('click', () => (tocando ? pausar() : tocar()));
  $('[data-ouvir-antes]').addEventListener('click', () => pular(-1));
  $('[data-ouvir-depois]').addEventListener('click', () => pular(1));
  $('[data-ouvir-fecha]').addEventListener('click', fechar);
  vel.addEventListener('change', () => {
    lembrar({ vel: +vel.value });
    if (fonte === 'gravacao') { if (audio) audio.playbackRate = +vel.value; } else if (tocando) falar();
  });
  voz.addEventListener('change', () => {
    const gravada = voz.value === 'gravacao';
    if (gravada) lembrar({ fonte: 'gravacao' });
    else {
      escolhida = lista.find((v) => v.voiceURI === voz.value) || escolhida;
      lembrar({ voz: escolhida.voiceURI, ...(gravacao ? { fonte: 'aparelho' } : {}) });
    }
    calar();
    fonte = gravada ? 'gravacao' : 'aparelho';
    relistar();
    if (audio && inicios && gravada) audio.currentTime = inicios[i];
    if (tocando) tocar(); else pintar();
  });
  barra.addEventListener('keydown', (ev) => { if (ev.key === 'Escape') { ev.preventDefault(); fechar(); } });

  // Quem rola a página por conta própria manda nela, até tocar em um botão do tocador.
  const soltarRolagem = () => { seguir = false; };
  addEventListener('wheel', soltarRolagem, { passive: true });
  addEventListener('touchmove', soltarRolagem, { passive: true });
  addEventListener('pointerdown', (ev) => { if (ev.target === document.documentElement) soltarRolagem(); });
  addEventListener('keydown', (ev) => {
    const teclas = ['PageUp', 'PageDown', 'Home', 'End', 'ArrowUp', 'ArrowDown', 'Tab', ' '];
    if (teclas.includes(ev.key) && !barra.contains(ev.target) && ev.target !== abre) soltarRolagem();
  });
  addEventListener('pagehide', () => { if (!barra.hidden) pausar(); });

  if ([...vel.options].some((o) => +o.value === gosto.vel)) vel.value = String(gosto.vel);
  abre.hidden = false;
  if (!gravacao && (!sintese || (sintese.getVoices().length && !vozes().length))) semVoz();
  // Em alguns navegadores a lista só começa a carregar depois do primeiro pedido, feito na linha acima.
  sintese?.addEventListener?.('voiceschanged', () => {
    if (!barra.hidden) montarVozes();
    else if (vozes().length && !esperando) { aviso.textContent = ''; pintar(); }
  });
})();
