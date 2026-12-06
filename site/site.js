/* Piawola draft site: shared script.
   A lightbox for any <button class="zoom" data-src data-cap>: opens the picture full screen,
   zoom with the wheel, the buttons, + and -, or two fingers; drag to move; Esc closes. */
(() => {
  const lb = document.createElement('div');
  lb.className = 'lb'; lb.hidden = true;
  lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true'); lb.setAttribute('aria-label', 'Picture viewer');
  lb.innerHTML = '<div class="stage"><img alt=""></div><div class="bar"><p></p><div class="ctl">' +
    '<button class="btn" data-z="out" type="button" aria-label="Zoom out">−</button>' +
    '<button class="btn" data-z="fit" type="button">Fit</button>' +
    '<button class="btn" data-z="in" type="button" aria-label="Zoom in">+</button>' +
    '<button class="btn" data-z="close" type="button">Close</button></div></div>';
  document.body.appendChild(lb);
  const stage = lb.querySelector('.stage'), img = stage.querySelector('img'), cap = lb.querySelector('p');
  let s = 1, x = 0, y = 0, fit = 1, opener = null;
  const apply = () => { img.style.transform = `translate(${x}px,${y}px) scale(${s})`; };
  const fitTo = () => {
    const W = stage.clientWidth, H = stage.clientHeight, w = img.naturalWidth || 1, h = img.naturalHeight || 1;
    fit = Math.min(W / w, H / h, 1.5); s = fit; x = -w * s / 2; y = -h * s / 2; apply();
  };
  const zoomAt = (f, cx, cy) => {
    const r = stage.getBoundingClientRect();
    const px = (cx ?? r.left + r.width / 2) - r.left - r.width / 2, py = (cy ?? r.top + r.height / 2) - r.top - r.height / 2;
    const ns = Math.min(Math.max(s * f, fit * 0.6), 8);
    x = px - (px - x) * ns / s; y = py - (py - y) * ns / s; s = ns; apply();
  };
  function open(btn) {
    opener = btn; cap.innerHTML = btn.dataset.cap || '';
    img.alt = btn.querySelector('img')?.alt || '';
    img.onload = fitTo; img.src = btn.dataset.src;
    lb.hidden = false; document.body.style.overflow = 'hidden';
    lb.querySelector('[data-z="close"]').focus();
    if (img.complete && img.naturalWidth) fitTo();
  }
  function close() { lb.hidden = true; img.removeAttribute('src'); document.body.style.overflow = ''; opener?.focus(); }
  document.addEventListener('click', e => {
    const b = e.target.closest('button.zoom'); if (b) { open(b); return; }
    const z = e.target.closest('[data-z]'); if (!z || lb.hidden) return;
    ({ in: () => zoomAt(1.4), out: () => zoomAt(1 / 1.4), fit: fitTo, close })[z.dataset.z]();
  });
  document.addEventListener('keydown', e => {
    if (lb.hidden) return;
    if (e.key === 'Escape') close();
    else if (e.key === '+' || e.key === '=') zoomAt(1.4);
    else if (e.key === '-') zoomAt(1 / 1.4);
    else if (e.key === 'Tab') { // keep focus inside the viewer
      const f = [...lb.querySelectorAll('button')]; const i = f.indexOf(document.activeElement);
      e.preventDefault(); f[(i + (e.shiftKey ? f.length - 1 : 1)) % f.length].focus();
    }
  });
  stage.addEventListener('wheel', e => { e.preventDefault(); zoomAt(e.deltaY < 0 ? 1.15 : 1 / 1.15, e.clientX, e.clientY); }, { passive: false });
  const pts = new Map(); let last = null, pinch = null;
  stage.addEventListener('pointerdown', e => { stage.setPointerCapture(e.pointerId); pts.set(e.pointerId, e); last = e; });
  stage.addEventListener('pointermove', e => {
    if (!pts.has(e.pointerId)) return; pts.set(e.pointerId, e);
    if (pts.size === 2) {
      const [a, b] = [...pts.values()]; const d = Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY);
      if (pinch) zoomAt(d / pinch, (a.clientX + b.clientX) / 2, (a.clientY + b.clientY) / 2); pinch = d; return;
    }
    x += e.clientX - last.clientX; y += e.clientY - last.clientY; last = e; apply();
  });
  const up = e => { pts.delete(e.pointerId); pinch = null; last = [...pts.values()][0] || null; };
  stage.addEventListener('pointerup', up); stage.addEventListener('pointercancel', up);
  stage.addEventListener('click', e => { if (e.target === stage) close(); });
  window.addEventListener('resize', () => { if (!lb.hidden) fitTo(); });
})();
