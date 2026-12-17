(() => {
  const W = 1280, H = 720;
  const stage = document.getElementById('stage');
  const slides = [...stage.querySelectorAll('.slide')];
  const bar = document.getElementById('bar');
  const counter = document.getElementById('counter');
  const notesEl = document.getElementById('notes');
  const timerEl = document.getElementById('timer');
  const overview = document.getElementById('overview');
  let cur = 0;
  let timerStart = null, timerId = null;

  function fit() {
    const s = Math.min(innerWidth / W, innerHeight / H);
    stage.style.transform = `scale(${s})`;
  }

  const steps = (s) => [...s.querySelectorAll('.step')];

  function render(revealAll = false) {
    slides.forEach((s, i) => s.classList.toggle('active', i === cur));
    const s = slides[cur];
    steps(s).forEach((e) => e.classList.toggle('shown', revealAll));
    bar.style.width = ((cur + 1) / slides.length) * 100 + '%';
    counter.textContent = `${cur + 1} / ${slides.length}`;
    const n = s.querySelector('aside.notes');
    const t = s.dataset.time ? `⏱ ${s.dataset.time} min · ` : '';
    notesEl.innerHTML = `<div class="meta">${t}Diapositiva ${cur + 1}</div>` + (n ? n.innerHTML : '<em>Sin notas.</em>');
    history.replaceState(null, '', '#' + (cur + 1));
  }

  function go(i, revealAll = false) {
    cur = Math.max(0, Math.min(slides.length - 1, i));
    render(revealAll);
  }

  function next() {
    const hidden = steps(slides[cur]).find((e) => !e.classList.contains('shown'));
    if (hidden) hidden.classList.add('shown');
    else if (cur < slides.length - 1) go(cur + 1);
  }
  function prev() {
    const shown = steps(slides[cur]).filter((e) => e.classList.contains('shown'));
    if (shown.length) shown[shown.length - 1].classList.remove('shown');
    else if (cur > 0) go(cur - 1, true);
  }

  function toggleTimer() {
    timerEl.classList.toggle('on');
    if (timerEl.classList.contains('on') && !timerStart) {
      timerStart = Date.now();
      timerId = setInterval(() => {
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
      const empty = () => {
        fig.classList.add('empty');
        fig.innerHTML = `<figcaption><b>images/${name}.jpg</b>${hint}</figcaption>`;
      };
      empty();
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
      const title = (s.querySelector('h1,h2') || {}).textContent || 'Diapositiva';
      b.innerHTML = `<small>${i + 1}</small>${title}`;
      b.onclick = () => { overview.classList.remove('on'); go(i); };
      overview.appendChild(b);
    });
  }

  addEventListener('keydown', (e) => {
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    switch (e.key) {
      case 'ArrowRight': case 'ArrowDown': case 'PageDown': case ' ': case 'Enter': e.preventDefault(); next(); break;
      case 'ArrowLeft': case 'ArrowUp': case 'PageUp': case 'Backspace': e.preventDefault(); prev(); break;
      case 'Home': go(0); break;
      case 'End': go(slides.length - 1); break;
      case 'p': case 'P': document.body.classList.toggle('hide-ph'); break;
      case 'n': case 'N': notesEl.classList.toggle('on'); break;
      case 't': case 'T': toggleTimer(); break;
      case 'o': case 'O': case 'Escape': overview.classList.toggle('on', e.key !== 'Escape' && !overview.classList.contains('on')); break;
      case 'f': case 'F':
        if (document.fullscreenElement) document.exitFullscreen(); else document.documentElement.requestFullscreen?.();
        break;
    }
  });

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
