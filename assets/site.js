(() => {
  'use strict';
  const $ = s => document.querySelector(s);
  const all = s => [...document.querySelectorAll(s)];
  const html = document.documentElement;
  const english = html.lang.startsWith('en');
  const label = (zh, en) => english ? en : zh;
  const path = location.pathname;
  const doc = (path.split('/').pop() || 'index').replace(/\.html$/i,'');
  const section = path.includes('/posts/') ? 'blog' : doc === 'en' ? 'index' : doc;
  const header = $('.zx-header');
  const menu = $('.zx-nav');
  const toggle = $('.zx-toggle');
  const footer = $('.zx-footer');
  // Quarto article pages put body includes inside the reading column.
  if (header && footer) {
    document.body.prepend($('.zx-skip'), header, $('#zx-start'));
    document.body.append(footer);
    const skip = $('#quarto-skip-link');
    if (skip) skip.hidden = true;
    const page = $('.zx-page');
    if (page && !page.closest('main')) page.setAttribute('role', 'main');
  }
  all('[data-page]').forEach(item => {
    if (item.dataset.page === section) item.setAttribute('aria-current','page');
  });
  if (english) {
    all('[data-english]').forEach(el => el.textContent = el.dataset.english);
    menu.setAttribute('aria-label','Site navigation');
    [$('.zx-brand'), $('[data-page="index"]')].forEach(a => a.href = $('.zx-to-en').href);
  }
  if (['localhost','127.0.0.1','[::1]'].includes(location.hostname) || location.protocol === 'file:') {
    all('.zx-guide').forEach(help => { help.hidden = false; });
  }
  const setMenu = open => {
    menu.classList.toggle('is-open',open);
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label',open ? label('收起导航','Close menu') : label('展开导航','Open menu'));
  };
  toggle.hidden = false;
  header.classList.add('zx-ready');
  setMenu(false);
  toggle.addEventListener('click',() => setMenu(!menu.classList.contains('is-open')));
  menu.addEventListener('click',() => setMenu(false));
  document.addEventListener('click',e => { if (!header.contains(e.target)) setMenu(false); });
  document.addEventListener('keydown',e => {
    if (e.key === 'Escape' && menu.classList.contains('is-open')) { setMenu(false); toggle.focus(); }
  });
  const theme = $('#zx-theme');
  const applyTheme = dark => {
    html.dataset.tone = dark ? 'dark' : 'light';
    theme.setAttribute('aria-pressed', String(dark));
    theme.setAttribute('aria-label',label('深色模式','Dark mode'));
    theme.title = label('切换明暗主题','Toggle colour theme');
  };
  theme.hidden = false;
  let initial = false;
  try { initial = localStorage.getItem('zx-theme') === 'dark'; } catch {}
  applyTheme(initial);
  theme.addEventListener('click', () => {
    applyTheme(html.dataset.tone !== 'dark');
    try { localStorage.setItem('zx-theme', html.dataset.tone); } catch {}
  });

  const pins = all('.zx-rail a');
  if (pins.length) {
    const anchors = pins.map(link => document.getElementById(link.hash.slice(1)));
    const mark = () => {
      let active = 0;
      anchors.forEach((element,i) => { if (element && element.getBoundingClientRect().top <= innerHeight*.36) active = i; });
      if (scrollY + innerHeight >= html.scrollHeight-3 && scrollY > 15) active = pins.length-1;
      pins.forEach((link,i) => {
        if (active === i) link.setAttribute('aria-current','location');
        else link.removeAttribute('aria-current');
      });
    };
    mark();
    addEventListener('scroll', mark,{passive:true});
    addEventListener('resize', mark);
  }
  const controls = $('#zx-controls');
  if (!controls) return;
  const input = $('#zx-query'), count = $('#zx-count'), reset = $('#zx-reset');
  const empty = $('#zx-no-results');
  const normalise = s => s.toLocaleLowerCase().normalize('NFKC').replace(/\s+/g,' ').trim();
  const entries = all('.zx-entry').map(el => ({
    el,
    tags:[...el.querySelectorAll('.zx-tag')].map(x => x.textContent.trim()),
    text:normalise(el.textContent)
  }));
  const options = $('.zx-cats');
  const tags = new Set(all('[data-tag]').map(btn => btn.dataset.tag));
  entries.forEach(post => post.tags.forEach(tag => {
    if (!tag || tags.has(tag)) return;
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.dataset.tag = tag;
    btn.textContent = tag;
    btn.setAttribute('aria-pressed','false');
    options.append(btn);
    tags.add(tag);
  }));
  const params = new URLSearchParams(location.search);
  let active = tags.has(params.get('category')) ? params.get('category') : '';
  input.value = params.get('q') || '';
  function refresh(write) {
    const q = normalise(input.value);
    let n = 0;
    for (const p of entries) {
      p.el.hidden = (active !== '' && !p.tags.includes(active)) || !p.text.includes(q);
      if (!p.el.hidden) ++n;
    }
    all('[data-tag]').forEach(b => b.setAttribute('aria-pressed',String(active === b.dataset.tag)));
    count.textContent = (active || '全部') + ' · ' + n + ' 篇';
    reset.hidden = !(active || q);
    empty.hidden = n !== 0;
    empty.querySelector('p').textContent = q || active ? '没有符合当前条件的文章。' : '还没有公开文章。';
    if (write && /^https?:$/.test(location.protocol)) {
      const url = new URL(location.href);
      if (active) url.searchParams.set('category',active); else url.searchParams.delete('category');
      if (q) url.searchParams.set('q', input.value.trim()); else url.searchParams.delete('q');
      history.replaceState(null,'',url);
    }
  }
  options.addEventListener('click',e => {
    const btn = e.target.closest('button[data-tag]');
    if (btn) { active = btn.dataset.tag; refresh(true); }
  });
  input.addEventListener('input',() => refresh(true));
  reset.addEventListener('click',() => { input.value=''; active=''; refresh(true); input.focus(); });
  controls.hidden = false;
  refresh(false);
})();
