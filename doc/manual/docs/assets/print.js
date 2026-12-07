/* Print in the light scheme. The dark scheme is not one stylesheet but the
   `slate` attribute value that our ramp, Material's palette and the syntax
   highlighting all key on, so printing switches the attribute and restores
   it afterwards. Chromium also fires these events when exporting a PDF. */
(() => {
  let scheme = null;
  addEventListener('beforeprint', () => {
    // Keep the first saved scheme if the browser repeats the event.
    scheme ??= document.body.getAttribute('data-md-color-scheme');
    document.body.setAttribute('data-md-color-scheme', 'default');
  });
  addEventListener('afterprint', () => {
    if (scheme !== null) document.body.setAttribute('data-md-color-scheme', scheme);
    scheme = null;
  });
})();
