/* Hristiyana Creative — site-wide interactions (no dependencies). */
(function () {
  'use strict';
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Mobile menu */
  var toggle = document.querySelector('.menu-toggle');
  var nav = document.getElementById('main-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = toggle.getAttribute('aria-expanded') !== 'true';
      toggle.setAttribute('aria-expanded', String(open));
      nav.classList.toggle('open', open);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) {
        toggle.setAttribute('aria-expanded', 'false');
        nav.classList.remove('open');
        toggle.focus();
      }
    });
  }

  /* Doodles draw themselves when they scroll into view */
  var drawables = document.querySelectorAll('.doodle.draw');
  if (drawables.length) {
    if (reduceMotion || !('IntersectionObserver' in window)) {
      drawables.forEach(function (d) { d.classList.add('drawn'); });
    } else {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) { en.target.classList.add('drawn'); io.unobserve(en.target); }
        });
      }, { threshold: 0.6 });
      drawables.forEach(function (d) { io.observe(d); });
    }
  }

  /* Poster wall: drag posters around with a mouse or pen (touch keeps normal scrolling) */
  var wall = document.querySelector('[data-wall]');
  if (wall && window.PointerEvent && window.matchMedia('(pointer: fine)').matches) {
    wall.classList.add('can-drag');
    var z = 10;
    wall.querySelectorAll('[data-drag]').forEach(function (card) {
      var startX, startY, baseX = 0, baseY = 0, dx = 0, dy = 0, rot = getComputedStyle(card).getPropertyValue('--r') || '0deg';
      card.addEventListener('pointerdown', function (e) {
        if (e.pointerType === 'touch') return;
        e.preventDefault();
        card.setPointerCapture(e.pointerId);
        card.classList.add('dragging');
        card.style.zIndex = String(++z);
        startX = e.clientX; startY = e.clientY;
      });
      card.addEventListener('pointermove', function (e) {
        if (!card.classList.contains('dragging')) return;
        dx = baseX + e.clientX - startX; dy = baseY + e.clientY - startY;
        card.style.transform = 'translate(' + dx + 'px,' + dy + 'px) rotate(0deg) scale(1.04)';
      });
      function end() {
        if (!card.classList.contains('dragging')) return;
        card.classList.remove('dragging');
        baseX = dx; baseY = dy;
        card.style.transform = 'translate(' + dx + 'px,' + dy + 'px) rotate(' + rot.trim() + ')';
      }
      card.addEventListener('pointerup', end);
      card.addEventListener('pointercancel', end);
    });
  }

  /* Lightbox for portfolio posters */
  var lb = document.getElementById('lightbox');
  if (lb && typeof lb.showModal === 'function') {
    var lbImg = document.getElementById('lb-img');
    var lbTitle = document.getElementById('lb-title');
    var opener = null;
    document.addEventListener('click', function (e) {
      var btn = e.target.closest('[data-lightbox]');
      if (!btn) return;
      opener = btn;
      var src = btn.querySelector('img').getAttribute('src').replace(/\.webp$/, '-scene.webp');
      lbImg.src = src;
      lbImg.alt = btn.getAttribute('data-title');
      lbTitle.textContent = btn.getAttribute('data-title');
      lb.showModal();
    });
    lb.addEventListener('click', function (e) {
      if (e.target === lb || e.target.closest('[data-close]')) lb.close();
    });
    lb.addEventListener('close', function () { if (opener) opener.focus(); });
  }

  /* Car poster name: shrink long names so they always fit the poster width */
  function fitNames() {
    document.querySelectorAll('.cp-name').forEach(function (el) {
      el.style.fontSize = '';
      var size = parseFloat(getComputedStyle(el).fontSize);
      var guard = 60;
      while (el.scrollWidth > el.clientWidth + 1 && size > 4 && guard--) {
        size -= 1;
        el.style.fontSize = size + 'px';
      }
    });
  }
  window.HCfitNames = fitNames;
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fitNames);
  window.addEventListener('load', fitNames);
  var rt;
  window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(fitNames, 120); });

  /* Thank-you page notices */
  var q = new URLSearchParams(location.search);
  var demo = document.getElementById('demo-notice');
  if (demo && q.get('demo') === '1') demo.hidden = false;
  var viber = document.getElementById('viber-notice');
  if (viber && q.get('send') === 'viber') viber.hidden = false;

  /* Wall filter */
  var grid = document.getElementById('wall-grid');
  var filters = document.querySelectorAll('[data-filter]');
  if (grid && filters.length) {
    filters.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var f = btn.getAttribute('data-filter');
        filters.forEach(function (b) { b.setAttribute('aria-pressed', String(b === btn)); });
        grid.querySelectorAll('li').forEach(function (li) {
          li.hidden = f !== 'all' && li.getAttribute('data-cat') !== f;
        });
      });
    });
  }
})();
