// Monochrome originals remain visible on paper and without JavaScript.
(() => {
  const home = document.querySelector('#map-image');
  const originals = home ? [home] : [...document.querySelectorAll('main img')].filter(
    img => /\/assets\/(local_group_map|map_\w+)\.svg$/.test(img.src)
  );
  if (!originals.length) return;
  const dialog = document.getElementById('map-dialog') || document.createElement('dialog');
  dialog.className = 'chart-viewer';
  dialog.setAttribute('aria-labelledby', 'chart-name');
  dialog.innerHTML = `<div class="chart-tools">
    <strong id="chart-name"></strong>
    <button aria-label="Zoom out">−</button><button>Fit</button>
    <button aria-label="Zoom in">+</button><a download>Print SVG (B&amp;W)</a>
    <button>Close</button></div>
    <div class="chart-scroll" tabindex="0"><img alt=""></div>`;
  document.body.append(dialog);
  const title = dialog.querySelector('strong');
  const view = dialog.querySelector('img');
  const scroll = view.parentElement;
  const [minus, fit, plus, close] = dialog.querySelectorAll('button');
  let active, scale = 1;
  function zoom(next) {
    const x = scroll.scrollLeft + scroll.clientWidth / 2;
    const y = scroll.scrollTop + scroll.clientHeight / 2;
    const ratio = next / scale;
    scale = next;
    view.style.width = scale * 100 + '%';
    scroll.scrollLeft = x * ratio - scroll.clientWidth / 2;
    scroll.scrollTop = y * ratio - scroll.clientHeight / 2;
    minus.disabled = scale <= 1;
    plus.disabled = scale >= 8;
  }
  minus.onclick = () => zoom(Math.max(1, scale - .5));
  plus.onclick = () => zoom(Math.min(8, scale + .5));
  fit.onclick = () => zoom(1);
  close.onclick = () => dialog.close();
  dialog.onclick = e => { if (e.target === dialog) dialog.close(); };
  const charts = originals.map(print => {
    const screen = document.createElement('img');
    screen.className = 'chart-screen';
    print.classList.add('chart-print');
    let button = home && document.querySelector('#zoom-map');
    if (!button) {
      button = document.createElement('button');
      button.className = 'chart-open';
      button.textContent = 'Enlarge ↗';
      (print.closest('a') || print).after(button);
    }
    button.prepend(screen);
    button.onclick = () => {
      active = screen;
      title.textContent = view.alt = print.alt;
      view.src = screen.src;
      dialog.querySelector('a').href = print.src;
      dialog.showModal();
      zoom(1);
      scroll.scrollTop = scroll.scrollLeft = 0;
    };
    return {print,screen};
  });
  function render() {
    const mode = document.body.classList.contains('quarto-dark') ||
      document.querySelector('html[data-bs-theme="dark"],body[data-bs-theme="dark"]') ? 'dark' : 'light';
    for (const {print, screen} of charts) {
      screen.alt = print.alt;
      screen.onerror = () => { screen.onerror = null; screen.src = print.src; };
      screen.src = print.src.replace('/assets/', '/assets/atlas/' + mode + '/');
      if (active === screen) view.src = screen.src;
    }
  }
  if (home) window.galacticAtlas = {
    select(path, name) { home.src = path; home.alt = name; render(); }
  };
  const observer = new MutationObserver(render);
  for (const node of [document.body, document.documentElement])
    observer.observe(node, {attributeFilter: ['class','data-bs-theme']});
  render();
})();
