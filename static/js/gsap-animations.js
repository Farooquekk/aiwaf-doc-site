document.addEventListener('DOMContentLoaded', function () {
  if (typeof gsap === 'undefined') return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  gsap.registerPlugin(ScrollTrigger);

  // ---- Signature moment 1: defense-layer list, cascading stagger ----
  var layerRows = document.querySelectorAll('.layer-row');
  if (layerRows.length) {
    gsap.set(layerRows, { opacity: 0, y: 18 });
    ScrollTrigger.create({
      trigger: '.layer-list',
      start: 'top 78%',
      once: true,
      onEnter: function () {
        gsap.to(layerRows, {
          opacity: 1,
          y: 0,
          duration: 0.55,
          ease: 'power3.out',
          stagger: 0.07,
        });
      },
    });
    // Safety net: guarantee visibility even if ScrollTrigger never fires
    // (backgrounded tab, unusual layout timing, etc).
    setTimeout(function () {
      gsap.to(layerRows, { opacity: 1, y: 0, duration: 0.3 });
    }, 5000);
  }

  // ---- Signature moment 2: metric numbers count up on scroll into view ----
  document.querySelectorAll('.metric .num').forEach(function (el) {
    var raw = el.textContent.trim();
    var match = raw.match(/^(\d+(\.\d+)?)/);
    if (!match) return;

    var target = parseFloat(match[1]);
    var decimals = match[1].includes('.') ? match[1].split('.')[1].length : 0;
    var suffix = raw.slice(match[1].length);
    var counter = { val: 0 };

    ScrollTrigger.create({
      trigger: el,
      start: 'top 85%',
      once: true,
      onEnter: function () {
        gsap.to(counter, {
          val: target,
          duration: 1.1,
          ease: 'power2.out',
          onUpdate: function () {
            el.textContent = counter.val.toFixed(decimals) + suffix;
          },
          onComplete: function () {
            el.textContent = raw;
          },
        });
      },
    });
  });
});
