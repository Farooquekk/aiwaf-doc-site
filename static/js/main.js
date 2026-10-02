document.addEventListener('DOMContentLoaded', function () {
  // ---- Theme toggle ----
  var toggle = document.getElementById('theme-toggle');

  if (toggle) {
    toggle.addEventListener('click', function () {
      var root = document.documentElement;
      var current = root.getAttribute('data-theme');
      var next = current === 'light' ? 'dark' : 'light';

      root.setAttribute('data-theme', next);

      try {
        localStorage.setItem('aiwaf-theme', next);
      } catch (error) {
        console.warn('Could not save theme preference:', error);
      }

      console.log('Theme switched to:', next);
    });
  } else {
    console.warn('Theme toggle button was not found.');
  }

  // ---- Nav tab slider ----
  var navCenter = document.querySelector('.navbar-center');
  if (navCenter) {
    var slider = document.createElement('div');
    slider.className = 'nav-slider';
    navCenter.appendChild(slider);

    var links = navCenter.querySelectorAll('.nav-link');
    var activeLink = navCenter.querySelector('.nav-link.active') || links[0];

    function moveSliderTo(el) {
      if (!el) return;
      slider.style.width = el.offsetWidth + 'px';
      slider.style.transform = 'translateX(' + el.offsetLeft + 'px)';
    }

    links.forEach(function (link) {
      link.addEventListener('mouseenter', function () { moveSliderTo(link); });
    });
    navCenter.addEventListener('mouseleave', function () { moveSliderTo(activeLink); });

    // Set initial position without animating in
    if (activeLink) {
      slider.style.transition = 'none';
      moveSliderTo(activeLink);
      requestAnimationFrame(function () {
        slider.style.transition = '';
      });
    }
  }

  // ---- Spotlight card cursor tracking ----
  document.querySelectorAll('.spotlight-card').forEach(function (card) {
    card.addEventListener('mousemove', function (e) {
      var rect = card.getBoundingClientRect();
      card.style.setProperty('--mx', (e.clientX - rect.left) + 'px');
      card.style.setProperty('--my', (e.clientY - rect.top) + 'px');
    });
  });

  // ---- Toast notifications ----
  var toastContainer = document.createElement('div');
  toastContainer.className = 'toast-container';
  document.body.appendChild(toastContainer);

  window.showToast = function (message, type) {
    type = type || 'success';
    var toast = document.createElement('div');
    toast.className = 'toast ' + type;
    toast.innerHTML = '<span>' + message + '</span><button class="toast-close" aria-label="Dismiss">&times;</button>';
    toastContainer.appendChild(toast);

    requestAnimationFrame(function () {
      requestAnimationFrame(function () { toast.classList.add('show'); });
    });

    function dismiss() {
      toast.classList.remove('show');
      setTimeout(function () { toast.remove(); }, 250);
    }
    var timer = setTimeout(dismiss, 4000);
    toast.querySelector('.toast-close').addEventListener('click', function () {
      clearTimeout(timer);
      dismiss();
    });
  };

  document.querySelectorAll('[data-toast]').forEach(function (el) {
    window.showToast(el.dataset.toast, el.dataset.toastType || 'success');
  });

  // ---- Scroll reveal (progressive enhancement - safe if JS is slow/blocked) ----
  var revealEls = document.querySelectorAll('.reveal');
  if (revealEls.length && 'IntersectionObserver' in window) {
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('revealed');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });

    revealEls.forEach(function (el) {
      // Arm the hidden state only once JS is confirmed running, then observe.
      el.classList.add('reveal-armed');
      observer.observe(el);
    });

    // Safety net: if anything is still hidden after 4s (e.g. a stuck observer,
    // a tab that was backgrounded, an edge case we didn't anticipate), force it visible.
    setTimeout(function () {
      document.querySelectorAll('.reveal.reveal-armed:not(.revealed)').forEach(function (el) {
        el.classList.add('revealed');
      });
    }, 4000);
  }
});
