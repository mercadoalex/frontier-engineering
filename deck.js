(() => {
  const W = 1280, H = 720;
  const params = new URLSearchParams(location.search);
  const embed = params.has('embed'); // modo incrustado: lo usa la vista del presentador
  if (embed) document.body.classList.add('embed');

  const stage = document.getElementById('stage');
  const slides = [...stage.querySelectorAll('.slide')];
  const bar = document.getElementById('bar');
  const counter = document.getElementById('counter');
  const notesEl = document.getElementById('notes');
  const timerEl = document.getElementById('timer');
  const overview = document.getElementById('overview');
  let cur = 0;
  let timerStart = null;
  let presenterWin = null;

  const chan = !embed && 'BroadcastChannel' in window ? new BroadcastChannel('fe-deck') : null;

  // Minutos planeados acumulados por diapositiva (data-time).
  const cum = [];
  slides.reduce((acc, s, i) => { acc += parseFloat(s.dataset.time || '0'); cum[i] = acc; return acc; }, 0);
  const totalPlanned = cum[cum.length - 1] || 0;

  function fit() {
    const s = Math.min(innerWidth / W, innerHeight / H);
    stage.style.transform = `scale(${s})`;
  }

  const steps = (s) => [...s.querySelectorAll('.step')];
  const shownCount = () => steps(slides[cur]).filter((e) => e.classList.contains('shown')).length;
  const titleOf = (s) => ((s && s.querySelector('h1,h2')) || {}).textContent || 'Diapositiva';
  const notesOf = (s) => { const n = s.querySelector('aside.notes'); return n ? n.innerHTML : ''; };

  function state() {
    const s = slides[cur];
    return {
      type: 'state', slide: cur, steps: shownCount(), stepTotal: steps(s).length, total: slides.length,
      title: titleOf(s), notes: notesOf(s), time: parseFloat(s.dataset.time || '0'),
      plannedEnd: cum[cur], plannedStart: cum[cur] - parseFloat(s.dataset.time || '0'), totalPlanned,
      next: cur < slides.length - 1 ? titleOf(slides[cur + 1]) : null,
    };
  }
  const broadcast = () => { if (chan) chan.postMessage(state()); };

  // Notas dentro de la ventana (tecla N): los párrafos con data-step se atenúan hasta que se revelan.
  function renderNotes() {
    const s = slides[cur];
    const k = shownCount();
    const t = s.dataset.time ? `${s.dataset.time} min · ` : '';
    notesEl.innerHTML = `<div class="meta">${t}Diapositiva ${cur + 1} / ${slides.length}</div><div class="nb">${notesOf(s) || '<em>Sin notas.</em>'}</div>`;
    notesEl.querySelectorAll('[data-step]').forEach((p) => p.classList.toggle('pending', parseInt(p.dataset.step, 10) > k));
  }

  function render(revealAll = false) {
    slides.forEach((s, i) => s.classList.toggle('active', i === cur));
    steps(slides[cur]).forEach((e) => e.classList.toggle('shown', revealAll));
    bar.style.width = ((cur + 1) / slides.length) * 100 + '%';
    counter.textContent = `${cur + 1} / ${slides.length}`;
    renderNotes();
    if (!embed) history.replaceState(null, '', '#' + (cur + 1));
    broadcast();
  }

  function go(i, revealAll = false) {
    cur = Math.max(0, Math.min(slides.length - 1, i));
    render(revealAll);
  }

  function next() {
    const hidden = steps(slides[cur]).find((e) => !e.classList.contains('shown'));
    if (hidden) { hidden.classList.add('shown'); renderNotes(); broadcast(); }
    else if (cur < slides.length - 1) go(cur + 1);
  }
  function prev() {
    const shown = steps(slides[cur]).filter((e) => e.classList.contains('shown'));
    if (shown.length) { shown[shown.length - 1].classList.remove('shown'); renderNotes(); broadcast(); }
    else if (cur > 0) go(cur - 1, true);
  }

  function toggleTimer() {
    timerEl.classList.toggle('on');
    if (timerEl.classList.contains('on') && !timerStart) {
      timerStart = Date.now();
      setInterval(() => {
        const sec = Math.floor((Date.now() - timerStart) / 1000);
        timerEl.textContent = String(Math.floor(sec / 60)).padStart(2, '0') + ':' + String(sec % 60).padStart(2, '0');
      }, 500);
      timerEl.textContent = '00:00';
    }
  }

  // Imágenes: busca images/<nombre>.(jpg|png|webp|svg|jpeg); si no existe, muestra un recuadro vacío.
  function initImages() {
    const exts = ['jpg', 'png', 'webp', 'svg', 'jpeg'];
    document.querySelectorAll('figure.ph').forEach((fig) => {
      const name = fig.dataset.name;
      const hint = fig.dataset.hint || '';
      const show = (src) => { fig.classList.remove('empty'); fig.innerHTML = `<img src="${src}" alt="${hint}">`; };
      fig.classList.add('empty');
      fig.innerHTML = `<figcaption><b>images/${name}.jpg</b>${hint}</figcaption>`;
      let i = 0;
      const tryNext = () => {
        if (i >= exts.length) return;
        const src = `images/${name}.${exts[i++]}`;
        const im = new Image();
        im.onload = () => show(src);
        im.onerror = tryNext;
        im.src = src;
      };
      tryNext();
    });
  }

  function buildOverview() {
    overview.innerHTML = '';
    slides.forEach((s, i) => {
      const b = document.createElement('button');
      b.innerHTML = `<small>${i + 1}</small>${titleOf(s)}`;
      b.onclick = () => { overview.classList.remove('on'); go(i); };
      overview.appendChild(b);
    });
  }

  function openPresenter() {
    presenterWin = window.open('presenter.html', 'fe-presenter', 'width=1400,height=860');
  }

  if (embed) {
    // La vista del presentador controla este iframe por mensajes.
    addEventListener('message', (e) => {
      const m = e.data;
      if (!m || m.type !== 'show') return;
      cur = Math.max(0, Math.min(slides.length - 1, m.slide));
      slides.forEach((s, i) => s.classList.toggle('active', i === cur));
      steps(slides[cur]).forEach((el, i) => el.classList.toggle('shown', m.all ? true : i < (m.steps || 0)));
    });
    initImages();
    addEventListener('resize', fit);
    fit();
    slides.forEach((s, i) => s.classList.toggle('active', i === 0));
    parent.postMessage({ type: 'embed-ready' }, '*');
    return;
  }

  addEventListener('keydown', (e) => {
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    switch (e.key) {
      case 'ArrowRight': case 'ArrowDown': case 'PageDown': case ' ': case 'Enter': e.preventDefault(); next(); break;
      case 'ArrowLeft': case 'ArrowUp': case 'PageUp': case 'Backspace': e.preventDefault(); prev(); break;
      case 'Home': go(0); break;
      case 'End': go(slides.length - 1); break;
      case 'n': case 'N': notesEl.classList.toggle('on'); break;
      case 's': case 'S': openPresenter(); break;
      case 'p': case 'P': document.body.classList.toggle('hide-ph'); break;
      case 't': case 'T': toggleTimer(); break;
      case 'o': case 'O': case 'Escape': overview.classList.toggle('on', e.key !== 'Escape' && !overview.classList.contains('on')); break;
      case 'f': case 'F':
        if (document.fullscreenElement) document.exitFullscreen(); else document.documentElement.requestFullscreen?.();
        break;
    }
  });

  // La vista del presentador puede pedir estado y mandar comandos.
  if (chan) {
    chan.onmessage = (e) => {
      const m = e.data || {};
      if (m.cmd === 'hello') broadcast();
      else if (m.cmd === 'next') next();
      else if (m.cmd === 'prev') prev();
      else if (m.cmd === 'goto') go(m.slide, !!m.all);
    };
  }

  let tx = null;
  addEventListener('touchstart', (e) => { tx = e.touches[0].clientX; }, { passive: true });
  addEventListener('touchend', (e) => {
    if (tx === null) return;
    const dx = e.changedTouches[0].clientX - tx;
    if (Math.abs(dx) > 50) (dx < 0 ? next : prev)();
    tx = null;
  });
  addEventListener('click', (e) => {
    if (e.target.closest('a,button,#notes,#overview')) return;
    (e.clientX < innerWidth * 0.2 ? prev : next)();
  });
  addEventListener('resize', fit);
  addEventListener('hashchange', () => {
    const n = parseInt(location.hash.slice(1), 10);
    if (!isNaN(n) && n - 1 !== cur) go(n - 1, true);
  });

  initImages();
  buildOverview();
  fit();
  const start = parseInt(location.hash.slice(1), 10);
  cur = !isNaN(start) ? Math.max(0, Math.min(slides.length - 1, start - 1)) : 0;
  render(!isNaN(start));
})();
