/* Loading state of the print page (`print/cover.html`). The page holds the
   whole manual and takes seconds to load and lay out, so its hint shows a
   loading bar and keeps its print button disabled until the page is ready.
   Material's instant navigation, such as going back to the print page, swaps
   the content in without a `load` event, so a ready document counts too. */
(() => {
  function setup() {
    const hint = document.querySelector('.rf-print-hint');
    if (!hint) return;
    const ready = () => {
      hint.classList.add('rf-print-hint--ready');
      hint.querySelector('.rf-print-hint__button').disabled = false;
    };
    if (document.readyState === 'complete') ready();
    else addEventListener('load', ready, { once: true });
  }

  if (typeof document$ !== 'undefined') document$.subscribe(setup);
  else setup();
})();
