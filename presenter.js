(() => {
  const chan = new BroadcastChannel('fe-deck');
  const $ = (id) => document.getElementById(id);
  const fcur = $('fcur'), fnext = $('fnext');
  let last = null;
  let frameReady = { cur: false, next: false };
  let running = false, elapsed = 0, tickAt = 0;
  let fontPx = 24;

  const mmss = (sec) => {
    const s = Math.max(0, Math.floor(Math.abs(sec)));
    return String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0');
  };

  // Los iframes de la presentación se actualizan por mensajes (misma página, modo ?embed=1).
  function show(frame, ready, slide, steps, all) {
    if (!ready) return;
    frame.contentWindow.postMessage({ type: 'show', slide, steps, all }, '*');
  }

  function applyState(m) {
    last = m;
    $('nolink').hidden = true;
    $('pos').textContent = `Diapositiva ${m.slide + 1} / ${m.total}`;
    $('ttl').textContent = m.title;
    $('stepinfo').textContent = m.stepTotal
      ? `Elementos revelados: ${m.steps} de ${m.stepTotal}. El texto atenuado aparece al avanzar.`
      : 'Esta diapositiva no tiene elementos por revelar.';
    $('plan').textContent = `planeado ${Math.floor(m.plannedEnd)}:${String(Math.round((m.plannedEnd % 1) * 60)).padStart(2, '0')}`;
    $('nexttitle').textContent = m.next ? `Siguiente: ${m.next}` : 'Última diapositiva';

    const script = $('script');
    const newSlide = script.dataset.slide !== String(m.slide);
    if (newSlide) { script.innerHTML = m.notes || '<em>Sin guion para esta diapositiva.</em>'; script.dataset.slide = String(m.slide); script.scrollTop = 0; }
    const ps = [...script.querySelectorAll('[data-step]')];
    ps.forEach((p) => p.classList.toggle('pending', parseInt(p.dataset.step, 10) > m.steps));
    // Desplaza para que el último párrafo revelado quede a la vista.
    const revealed = ps.filter((p) => !p.classList.contains('pending'));
    if (!newSlide && revealed.length) revealed[revealed.length - 1].scrollIntoView({ block: 'nearest', behavior: 'smooth' });

    show(fcur, frameReady.cur, m.slide, m.steps, false);
    show(fnext, frameReady.next, Math.min(m.slide + 1, m.total - 1), 0, true);
    updateClock();
  }

  function updateClock() {
    const now = Date.now();
    if (running) { elapsed += (now - tickAt) / 1000; tickAt = now; }
    $('real').textContent = mmss(elapsed);
    const d = $('delta');
    if (last && (running || elapsed > 0)) {
      const diff = elapsed - last.plannedEnd * 60; // >0 = retraso
      if (Math.abs(diff) <= 60) { d.textContent = 'a tiempo'; d.className = 'ok'; }
      else if (diff > 0) { d.textContent = `+${mmss(diff)} de retraso`; d.className = 'late'; }
      else { d.textContent = `−${mmss(diff)} adelantado`; d.className = 'early'; }
    } else { d.textContent = ''; d.className = ''; }
  }
  setInterval(updateClock, 500);

  chan.onmessage = (e) => { if (e.data && e.data.type === 'state') applyState(e.data); };
  const hello = () => chan.postMessage({ cmd: 'hello' });

  addEventListener('message', (e) => {
    if (!e.data || e.data.type !== 'embed-ready') return;
    if (e.source === fcur.contentWindow) frameReady.cur = true;
    if (e.source === fnext.contentWindow) frameReady.next = true;
    if (last) applyState(last); else hello();
  });

  // Control remoto de la presentación principal.
  const send = (cmd) => chan.postMessage({ cmd });
  $('next').onclick = () => send('next');
  $('prev').onclick = () => send('prev');
  addEventListener('keydown', (e) => {
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    if (['ArrowRight', 'ArrowDown', 'PageDown', ' ', 'Enter'].includes(e.key)) { e.preventDefault(); send('next'); }
    else if (['ArrowLeft', 'ArrowUp', 'PageUp', 'Backspace'].includes(e.key)) { e.preventDefault(); send('prev'); }
    else if (e.key === '+' || e.key === '=') setFont(fontPx + 2);
    else if (e.key === '-') setFont(fontPx - 2);
  });

  function setFont(px) { fontPx = Math.max(14, Math.min(44, px)); $('script').style.fontSize = fontPx + 'px'; }
  $('fplus').onclick = () => setFont(fontPx + 2);
  $('fminus').onclick = () => setFont(fontPx - 2);

  $('startpause').onclick = () => {
    running = !running; tickAt = Date.now();
    $('startpause').textContent = running ? 'Pausar' : 'Reanudar';
  };
  $('reset').onclick = () => { elapsed = 0; running = false; $('startpause').textContent = 'Iniciar'; updateClock(); };

  $('openmain').onclick = () => { window.open('index.html', 'fe-main'); setTimeout(hello, 1200); };

  // Intenta conectar; si nadie responde en 2 s, muestra el aviso.
  hello();
  setTimeout(() => { if (!last) $('nolink').hidden = false; }, 2000);
})();
