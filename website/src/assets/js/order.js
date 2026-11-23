/* Hristiyana Creative — order forms: poster wizard, live car poster builder, 10×15 photo order.
   No dependencies. Works with Google Apps Script (HC_CONFIG.orderEndpoint), Netlify Forms, or demo mode. */
(function () {
  'use strict';

  var LANG = document.documentElement.lang === 'en' ? 'en' : 'bg';
  var PRICE_PHOTO = 0.2, PHOTO_MIN = 10;
  var CONFIG = window.HC_CONFIG || {};
  var IS_NETLIFY = /\.netlify\.app$/.test(location.hostname) || CONFIG.netlify === true;

  var M = {
    bg: {
      chooseType: 'Избери вид постер.',
      needPhoto: 'Добави поне една снимка.',
      needPhotosMin: 'Нужни са поне ' + PHOTO_MIN + ' снимки.',
      required: 'Попълни отбелязаните полета.',
      phone: 'Провери телефона: напр. 0894 869 916 или +359 894 869 916.',
      email: 'Провери имейла.',
      consent: 'Нужно е съгласие, за да обработя поръчката.',
      tooMany: 'Може най-много {n} снимки.',
      notImage: 'Файлът „{f}“ не е снимка и беше пропуснат.',
      sending: 'Изпращане…',
      uploading: 'Качване на снимки {a}/{b}…',
      failed: 'Поръчката не можа да се изпрати. Провери интернета и опитай пак, или ми пиши в Instagram.',
      remove: 'Премахни',
      photos: 'снимки',
      yourName: 'ТВОЕТО ИМЕ',
      preview: 'Преглед на живо',
      frameBlack: 'черна рамка', frameWhite: 'бяла рамка',
      minOk: 'Готово, достатъчно снимки.',
      minLeft: 'Още {n} до минимума от ' + PHOTO_MIN + '.',
      types: { caricature: 'Карикатура', car: 'Автопостер', love: 'Любовен / рожден ден', other: 'Портрет / друго' },
    },
    en: {
      chooseType: 'Choose a poster type.',
      needPhoto: 'Add at least one photo.',
      needPhotosMin: 'You need at least ' + PHOTO_MIN + ' photos.',
      required: 'Please fill in the marked fields.',
      phone: 'Check the phone number, e.g. 0894 869 916 or +359 894 869 916.',
      email: 'Check the email address.',
      consent: 'Your consent is needed to process the order.',
      tooMany: 'You can add up to {n} photos.',
      notImage: '“{f}” is not an image and was skipped.',
      sending: 'Sending…',
      uploading: 'Uploading photos {a}/{b}…',
      failed: 'The order could not be sent. Check your connection and try again, or message me on Instagram.',
      remove: 'Remove',
      photos: 'photos',
      yourName: 'YOUR NAME',
      preview: 'Live preview',
      frameBlack: 'black frame', frameWhite: 'white frame',
      minOk: 'Great, that’s enough photos.',
      minLeft: '{n} more to reach the minimum of ' + PHOTO_MIN + '.',
      types: { caricature: 'Caricature', car: 'Car poster', love: 'Love / birthday', other: 'Portrait / other' },
    },
  }[LANG];

  function fmt(s, o) { return s.replace(/\{(\w+)\}/g, function (_, k) { return o[k]; }); }
  function money(v) {
    var n = Number.isInteger(v) ? String(v) : v.toFixed(2);
    return LANG === 'bg' ? n.replace('.', ',') + '\u00A0€' : '€' + n;
  }
  function thanksUrl(q) { return 'thanks.html' + (q ? '?' + q : ''); }

  /* ------------------------------------------------ photo picker */
  function PhotoPicker(zone, list, max, onChange, onError) {
    var input = zone.querySelector('input[type="file"]');
    var files = [];
    var self = this;
    function add(fileList) {
      Array.prototype.forEach.call(fileList, function (f) {
        if (!/^image\//.test(f.type) && !/\.(heic|heif|jpe?g|png|webp)$/i.test(f.name)) { onError(fmt(M.notImage, { f: f.name })); return; }
        if (files.length >= max) { onError(fmt(M.tooMany, { n: max })); return; }
        files.push({ file: f, url: URL.createObjectURL(f) });
      });
      render();
    }
    function render() {
      list.textContent = '';
      files.forEach(function (item, i) {
        var li = document.createElement('li');
        var img = document.createElement('img');
        img.alt = item.file.name;
        img.src = item.url;
        img.onerror = function () { var s = document.createElement('span'); s.className = 'file-name'; s.textContent = item.file.name; img.replaceWith(s); };
        var b = document.createElement('button');
        b.type = 'button';
        b.setAttribute('aria-label', M.remove + ': ' + item.file.name);
        b.textContent = '×';
        b.addEventListener('click', function () { URL.revokeObjectURL(item.url); files.splice(i, 1); render(); });
        li.appendChild(img); li.appendChild(b);
        list.appendChild(li);
      });
      onChange(files);
    }
    input.addEventListener('change', function () { add(input.files); input.value = ''; });
    ['dragenter', 'dragover'].forEach(function (ev) { zone.addEventListener(ev, function (e) { e.preventDefault(); zone.classList.add('over'); }); });
    ['dragleave', 'drop'].forEach(function (ev) { zone.addEventListener(ev, function () { zone.classList.remove('over'); }); });
    zone.addEventListener('drop', function (e) { e.preventDefault(); if (e.dataTransfer && e.dataTransfer.files) add(e.dataTransfer.files); });
    self.get = function () { return files.map(function (x) { return x.file; }); };
    self.first = function () { return files[0] ? files[0].url : null; };
  }

  /* ------------------------------------------------ image compression */
  function compress(file, maxSide, quality) {
    return new Promise(function (resolve) {
      var url = URL.createObjectURL(file);
      var img = new Image();
      img.onload = function () {
        var w = img.naturalWidth, h = img.naturalHeight;
        var scale = Math.min(1, maxSide / Math.max(w, h));
        if (scale === 1 && file.size < 2.5e6 && /jpe?g/.test(file.type)) { URL.revokeObjectURL(url); resolve(file); return; }
        var c = document.createElement('canvas');
        c.width = Math.round(w * scale); c.height = Math.round(h * scale);
        var ctx = c.getContext('2d');
        ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, c.width, c.height);
        ctx.drawImage(img, 0, 0, c.width, c.height);
        URL.revokeObjectURL(url);
        c.toBlob(function (blob) {
          if (!blob) { resolve(file); return; }
          var name = file.name.replace(/\.[^.]+$/, '') + '.jpg';
          try { resolve(new File([blob], name, { type: 'image/jpeg' })); } catch (e) { blob.name = name; resolve(blob); }
        }, 'image/jpeg', quality);
      };
      img.onerror = function () { URL.revokeObjectURL(url); resolve(file); }; // e.g. HEIC in browsers that can't decode it
      img.src = url;
    });
  }
  function toBase64(blob) {
    return new Promise(function (resolve, reject) {
      var r = new FileReader();
      r.onload = function () { resolve(String(r.result).split(',')[1] || ''); };
      r.onerror = reject;
      r.readAsDataURL(blob);
    });
  }

  /* ------------------------------------------------ validation */
  var PHONE = /^(\+?359|0)8[789]\d{7}$/;
  function fieldsValid(scope, errorBox) {
    var first = null, msg = null;
    scope.querySelectorAll('input[required], textarea[required]').forEach(function (el) {
      if (el.type === 'radio') return;
      var bad = el.type === 'checkbox' ? !el.checked : !el.value.trim();
      var m = el.type === 'checkbox' ? M.consent : M.required;
      if (!bad && el.name === 'phone' && !PHONE.test(el.value.replace(/[\s\-()\/]/g, ''))) { bad = true; m = M.phone; }
      el.setAttribute('aria-invalid', String(bad));
      if (bad && !first) { first = el; msg = m; }
    });
    var email = scope.querySelector('input[type="email"]');
    if (!first && email && email.value.trim() && !email.checkValidity()) { email.setAttribute('aria-invalid', 'true'); first = email; msg = M.email; }
    if (first) { showError(errorBox, msg); first.focus(); return false; }
    return true;
  }
  function showError(box, msg) { box.textContent = msg; box.hidden = false; }
  function clearError(box) { box.hidden = true; box.textContent = ''; }

  function collect(form) {
    var data = {};
    new FormData(form).forEach(function (v, k) {
      if (typeof v !== 'string' || k === 'bot-field' || /^photo\d$/.test(k)) return;
      if (v.trim() !== '') data[k] = v.trim();
    });
    return data;
  }

  /* ------------------------------------------------ sending */
  function sendToEndpoint(formName, fields, files, maxSide, quality, onProgress) {
    var url = CONFIG.orderEndpoint;
    function post(body) {
      return fetch(url, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(body), redirect: 'follow' })
        .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
        .then(function (j) { if (!j || !j.ok) throw new Error((j && j.error) || 'Server error'); return j; });
    }
    return post({ action: 'start', form: formName, fields: fields, fileCount: files.length }).then(function (res) {
      var orderId = res.orderId, i = 0;
      function next() {
        if (i >= files.length) return post({ action: 'finish', orderId: orderId });
        var batch = [], size = 0;
        var chain = Promise.resolve();
        // ~6 MB of encoded image data per request keeps each call well under Apps Script limits
        function addOne() {
          if (i >= files.length || size > 6e6) return Promise.resolve();
          var f = files[i++];
          return compress(f, maxSide, quality).then(toBase64).then(function (b64) {
            batch.push({ name: f.name.replace(/\.[^.]+$/, '') + '.jpg', data: b64 });
            size += b64.length;
            onProgress(i, files.length);
            return addOne();
          });
        }
        chain = addOne();
        return chain.then(function () { return post({ action: 'files', orderId: orderId, files: batch }); }).then(next);
      }
      return next();
    });
  }

  function sendToNetlify(form, files, maxSide, quality) {
    var fd = new FormData();
    var data = collect(form);
    fd.append('form-name', form.getAttribute('name'));
    Object.keys(data).forEach(function (k) { if (k !== 'form-name') fd.append(k, data[k]); });
    var list = files.slice(0, 6);
    return Promise.all(list.map(function (f) { return compress(f, maxSide, quality); })).then(function (small) {
      small.forEach(function (f, i) { fd.append('photo' + (i + 1), f, f.name || ('photo' + (i + 1) + '.jpg')); });
      return fetch('/', { method: 'POST', body: fd });
    }).then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); });
  }

  function submitOrder(form, files, opts, submitBtn, errorBox) {
    if (form.querySelector('[name="bot-field"]').value) return; // spam bot
    clearError(errorBox);
    var label = submitBtn.textContent;
    submitBtn.disabled = true;
    submitBtn.textContent = M.sending;
    var fields = collect(form);
    fields.photo_count = String(files.length);
    var p;
    if (CONFIG.orderEndpoint) {
      p = sendToEndpoint(form.getAttribute('name'), fields, files, opts.fullSide, 0.92, function (a, b) { submitBtn.textContent = fmt(M.uploading, { a: a, b: b }); })
        .then(function () { return ''; });
    } else if (IS_NETLIFY) {
      var sendFiles = opts.netlifyPhotos ? files : [];
      p = sendToNetlify(form, sendFiles, 1800, 0.82).then(function () { return opts.netlifyPhotos ? '' : 'send=viber'; });
    } else {
      p = Promise.resolve('demo=1');
    }
    p.then(function (q) { location.href = thanksUrl(q); })
      .catch(function () {
        submitBtn.disabled = false;
        submitBtn.textContent = label;
        showError(errorBox, M.failed);
      });
  }

  /* ================================================ POSTER WIZARD */
  var form = document.getElementById('order-form');
  if (form) {
    var steps = Array.prototype.slice.call(form.querySelectorAll('.step'));
    var progress = document.querySelectorAll('#progress li');
    var btnPrev = form.querySelector('[data-prev]');
    var btnNext = form.querySelector('[data-next]');
    var btnSubmit = form.querySelector('[data-submit]');
    var errorBox = document.getElementById('o-error');
    var layout = form.querySelector('.details-layout');
    var poster = document.getElementById('poster');
    var current = 0;

    var picker = new PhotoPicker(form.querySelector('[data-dropzone]'), form.querySelector('[data-thumbs]'), 6, function (files) {
      document.getElementById('s-photos').textContent = String(files.length);
      var photo = document.getElementById('p-photo');
      if (photo && picker && picker.first()) photo.src = picker.first();
    }, function (m) { showError(errorBox, m); });

    function val(name) { var el = form.querySelector('[name="' + name + '"]:checked'); return el ? el.value : ''; }

    function update() {
      var type = val('type');
      form.querySelectorAll('.type-fields').forEach(function (el) { el.classList.toggle('on', el.getAttribute('data-for') === type); });
      layout.classList.toggle('with-preview', type === 'car');
      if (type === 'car' && window.HCfitNames) requestAnimationFrame(window.HCfitNames);
      var fmtv = val('format') || 'A3';
      var frame = val('frame') || 'black';
      var price = fmtv === 'A4' ? 15 : 20;
      var priceInput = form.querySelector('[name="format"][value="' + fmtv + '"]');
      if (priceInput && priceInput.dataset.price) price = Number(priceInput.dataset.price);
      document.getElementById('o-price-field').value = String(price);
      document.getElementById('s-type').textContent = type ? M.types[type] : '–';
      document.getElementById('s-format').textContent = fmtv + ' · ' + (frame === 'white' ? M.frameWhite : M.frameBlack);
      document.getElementById('s-total').textContent = money(price);
      if (poster) {
        poster.classList.toggle('white', frame === 'white');
        document.getElementById('p-caption').textContent = M.preview + ' · ' + fmtv + ' · ' + (frame === 'white' ? M.frameWhite : M.frameBlack);
      }
    }

    function show(i) {
      current = i;
      steps.forEach(function (s, j) { s.classList.toggle('is-open', j === i); });
      progress.forEach(function (li, j) {
        if (j === i) li.setAttribute('aria-current', 'step'); else li.removeAttribute('aria-current');
        li.classList.toggle('done', j < i);
      });
      btnPrev.hidden = i === 0;
      btnNext.hidden = i === steps.length - 1;
      btnSubmit.hidden = i !== steps.length - 1;
      clearError(errorBox);
    }

    function stepValid(i) {
      if (i === 0 && !val('type')) { showError(errorBox, M.chooseType); var r = form.querySelector('[name="type"]'); r && r.focus(); return false; }
      if (i === 2 && picker.get().length === 0) { showError(errorBox, M.needPhoto); form.querySelector('#o-photos').focus(); return false; }
      return fieldsValid(steps[i], errorBox);
    }

    function go(i, focus) {
      show(i);
      update();
      if (focus) {
        var legend = steps[i].querySelector('legend');
        steps[i].setAttribute('tabindex', '-1');
        steps[i].focus({ preventScroll: true });
        var top = document.getElementById('progress').getBoundingClientRect().top + window.scrollY - 100;
        window.scrollTo({ top: top, behavior: 'smooth' });
        void legend;
      }
    }

    btnNext.addEventListener('click', function () { if (stepValid(current)) go(current + 1, true); });
    btnPrev.addEventListener('click', function () { go(current - 1, true); });
    form.addEventListener('change', function (e) {
      update();
      if (e.target.name === 'type' && current === 0) go(1, true);
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (current < steps.length - 1) { if (stepValid(current)) go(current + 1, true); return; }
      if (!fieldsValid(steps[current], errorBox)) return;
      submitOrder(form, picker.get(), { fullSide: 3600, netlifyPhotos: true }, btnSubmit, errorBox);
    });

    /* live car poster */
    form.querySelectorAll('[data-car]').forEach(function (input) {
      var out = document.getElementById('p-' + input.getAttribute('data-car'));
      if (!out) return;
      input.addEventListener('input', function () {
        var v = input.value.trim();
        out.textContent = input.getAttribute('data-car') === 'name' ? (v || M.yourName).toUpperCase() : v;
        if (window.HCfitNames) window.HCfitNames();
      });
    });

    /* preselect type from ?type= or #type */
    var want = (new URLSearchParams(location.search).get('type') || location.hash.replace('#', '')).toLowerCase();
    var radio = want && form.querySelector('[name="type"][value="' + want.replace(/[^a-z]/g, '') + '"]');
    show(0);
    if (radio) { radio.checked = true; go(1, false); } else { update(); }
  }

  /* ================================================ 10×15 PHOTOS */
  var pform = document.getElementById('photo-form');
  if (pform) {
    var pError = document.getElementById('p-error');
    var pBtn = pform.querySelector('[data-submit]');
    var countEl = document.getElementById('pc-count');
    var totalEl = document.getElementById('pc-total');
    var minEl = document.getElementById('pc-min');
    var pPicker = new PhotoPicker(pform.querySelector('[data-dropzone]'), pform.querySelector('[data-thumbs]'), 300, function (files) {
      var n = files.length;
      var total = Math.round(n * PRICE_PHOTO * 100) / 100;
      countEl.textContent = String(n);
      totalEl.textContent = money(total);
      document.getElementById('p-count-field').value = String(n);
      document.getElementById('p-price-field').value = String(total);
      minEl.textContent = n >= PHOTO_MIN ? M.minOk : fmt(M.minLeft, { n: PHOTO_MIN - n });
      minEl.classList.toggle('ok', n >= PHOTO_MIN);
    }, function (m) { showError(pError, m); });

    pform.addEventListener('submit', function (e) {
      e.preventDefault();
      clearError(pError);
      if (pPicker.get().length < PHOTO_MIN) { showError(pError, M.needPhotosMin); pform.querySelector('#p-photos').focus(); return; }
      if (!fieldsValid(pform, pError)) return;
      submitOrder(pform, pPicker.get(), { fullSide: 2400, netlifyPhotos: false }, pBtn, pError);
    });
  }
})();
