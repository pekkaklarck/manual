/* Mark article links that leave this manual, including after instant navigation. */
(() => {
  const template = document.getElementById('rf-external-link');
  // The manual's root where it is actually served, as Material finds it: the
  // relative `base` of the page this script loaded with. The configured
  // site_url would not match a local preview or a test deployment elsewhere.
  const config = JSON.parse(document.getElementById('__config').textContent);
  let site = new URL(config.base, location);
  // With mike, each version is a folder next to the others. All are internal.
  if (config.version?.provider === 'mike') site = new URL('../', site);

  function setup() {
    for (const link of document.querySelectorAll('.md-content__inner a[href]')) {
      if (!['http:', 'https:'].includes(link.protocol)) continue;
      const standalone = link.dataset.rfStandalone;
      // Standalone resources replace the whole page; keep the manual open behind them.
      if (standalone) {
        link.target = '_blank';
        link.rel = 'noopener';
      }
      if (!standalone && link.origin === location.origin &&
          (link.pathname === site.pathname.slice(0, -1) ||
           link.pathname.startsWith(site.pathname))) continue;
      if (link.matches('.headerlink, .md-button, .md-content__button, .md-annotation__index') ||
          link.closest('.highlight, pre, .tabbed-labels, .md-nav, .rf-page-toc, .rf-cover') ||
          link.querySelector('img, svg, .rf-external-link') || !link.textContent.trim()) continue;

      link.append(template.content.firstElementChild.cloneNode(true));
      const description = link.getAttribute('aria-describedby');
      const destination = standalone ? `rf-standalone-${standalone}` : 'rf-external-site';
      link.setAttribute('aria-describedby', [description, destination].filter(Boolean).join(' '));
    }
  }

  if (typeof document$ !== 'undefined') document$.subscribe(setup);
  else setup();
})();
