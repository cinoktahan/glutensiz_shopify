/* Glutensiz theme — lightweight global behaviours */
(function () {
  'use strict';

  /* Mobile nav toggle ------------------------------------------------------ */
  function initMenuToggle() {
    var toggle = document.querySelector('[data-menu-toggle]');
    var nav = document.querySelector('[data-header-nav]');
    if (!toggle || !nav) return;

    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  /* Quantity steppers ------------------------------------------------------ */
  function initQuantity() {
    document.querySelectorAll('[data-quantity-button]').forEach(function (button) {
      button.addEventListener('click', function () {
        var wrapper = button.closest('[data-quantity]');
        if (!wrapper) return;
        var input = wrapper.querySelector('input[type="number"]');
        if (!input) return;
        var step = button.dataset.quantityButton === 'increase' ? 1 : -1;
        var min = parseInt(input.min, 10) || 0;
        var value = (parseInt(input.value, 10) || 0) + step;
        input.value = Math.max(min, value);
        input.dispatchEvent(new Event('change', { bubbles: true }));
      });
    });
  }

  /* Auto-submit selects (sort / filter) ------------------------------------ */
  function initAutoSubmit() {
    document.querySelectorAll('[data-auto-submit]').forEach(function (select) {
      select.addEventListener('change', function () {
        if (select.form) select.form.submit();
      });
    });
  }

  function init() {
    initMenuToggle();
    initQuantity();
    initAutoSubmit();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
