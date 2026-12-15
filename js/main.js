(function () {
  // Mobile menu
  var btn = document.querySelector('.menu-btn');
  var links = document.getElementById('nav-links');
  if (btn && links) {
    btn.addEventListener('click', function () {
      var open = links.classList.toggle('open');
      btn.setAttribute('aria-expanded', open);
      btn.textContent = open ? '✕' : '☰';
    });
  }

  // Footer year
  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();

  // Reveal on scroll
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.12 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  // Gallery category tabs
  var tabs = document.querySelectorAll('.gallery-tabs .tab');
  tabs.forEach(function (tab) {
    tab.addEventListener('click', function () {
      var f = tab.getAttribute('data-filter');
      tabs.forEach(function (t) {
        var on = t === tab;
        t.classList.toggle('active', on);
        t.setAttribute('aria-pressed', on);
      });
      document.querySelectorAll('.gallery figure').forEach(function (fig) {
        fig.hidden = f !== 'all' && fig.getAttribute('data-cat') !== f;
      });
    });
  });

  // Gallery lightbox
  var lb = document.querySelector('.lightbox');
  if (lb) {
    var lbImg = lb.querySelector('img');
    document.querySelectorAll('.gallery figure img').forEach(function (img) {
      img.addEventListener('click', function () {
        lbImg.src = img.src; lbImg.alt = img.alt; lb.classList.add('open');
      });
    });
    var close = function () { lb.classList.remove('open'); };
    lb.addEventListener('click', function (e) { if (e.target !== lbImg) close(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
  }

  // Registration form -> WhatsApp message
  var form = document.getElementById('register');
  if (form) {
    var casteSel = form.elements.caste;
    var otherField = document.getElementById('caste-other-field');
    if (casteSel && otherField) {
      casteSel.addEventListener('change', function () {
        otherField.hidden = casteSel.value !== '__other';
        if (!otherField.hidden) form.elements.casteOther.focus();
      });
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var f = form.elements;
      var lines = [
        'నమస్కారం వాసు గారు, కళ్యాణమస్తు వెబ్‌సైట్ నుండి వివరాలు:',
        'పేరు: ' + f.name.value,
        'ఫోన్: ' + f.phone.value,
        'ఎవరి కోసం: ' + f['for'].value
      ];
      if (f.age.value) lines.push('వయస్సు: ' + f.age.value);
      var caste = f.caste.value === '__other' ? f.casteOther.value.trim() : f.caste.value;
      if (caste) lines.push('కులం: ' + caste);
      if (f.place.value) lines.push('ఊరు: ' + f.place.value);
      if (f.message.value) lines.push('వివరాలు: ' + f.message.value);
      window.open('https://wa.me/919393933429?text=' + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
    });
  }
})();
