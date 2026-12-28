/* The native SVG links remain usable when dialog support or JavaScript is absent. */
(() => {
  const dialog = document.querySelector('.zr-dialog');
  if (!dialog || typeof dialog.showModal !== 'function') return;
  const figures = Array.from(document.querySelectorAll('.zr-plate'));
  const title = dialog.querySelector('#zr-dialog-title');
  const large = dialog.querySelector('.zr-zoom-panel img');
  const detail = dialog.querySelector('.zr-explain');
  const position = dialog.querySelector('.zr-index');
  let index = 0;
  function display(next) {
    index = (next + figures.length) % figures.length;
    const plate = figures[index];
    const img = plate.querySelector('img');
    title.textContent = '图 ' + (index + 1) + '　' + plate.querySelector('.zr-diagram').dataset.caption;
    large.src = img.currentSrc || img.src;
    large.alt = img.alt;
    detail.textContent = img.alt;
    position.textContent = (index + 1) + ' / ' + figures.length;
    dialog.scrollTop = 0;
  }
  figures.forEach((figure, i) => {
    figure.querySelectorAll('a').forEach(link => {
      link.setAttribute('aria-haspopup', 'dialog');
      link.addEventListener('click', e => {
        if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey || e.button !== 0) return;
        e.preventDefault();
        display(i);
        dialog.showModal();
      });
    });
  });
  dialog.querySelector('.zr-prev').addEventListener('click', () => display(index - 1));
  dialog.querySelector('.zr-next').addEventListener('click', () => display(index + 1));
  dialog.querySelector('.zr-close').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', e => {
    const r = dialog.getBoundingClientRect();
    if (e.target === dialog && (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom)) dialog.close();
  });
  dialog.addEventListener('keydown', e => {
    if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') {
      e.preventDefault();
      display(index + (e.key === 'ArrowLeft' ? -1 : 1));
    }
  });
})();
