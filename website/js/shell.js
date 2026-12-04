/* shell.js: shared chrome across all pages (reading progress, deep-link realignment,
   pill theme switch, and disclosure-navigation flyout & mobile menu).
   Header and navigation (masthead, disclosure flyouts, mobile menu) carried over and adapted from our COS30049 project; that code was originally generated with Gemini 4 Hydrogen (GenAI) and has been modified for this site. */
(function () {
  'use strict';

  /* 1. Reading progress bar across the top edge of the viewport. */
  (function initReadProgress() {
    var bar = document.getElementById('read-progress');
    if (!bar) return;
    var ticking = false;
    function update() {
      ticking = false;
      var doc = document.documentElement;
      var max = doc.scrollHeight - window.innerHeight;
      var pct = max > 0 ? Math.min(100, Math.max(0, (window.scrollY / max) * 100)) : 0;
      bar.style.width = pct.toFixed(2) + '%';
    }
    window.addEventListener('scroll', function () {
      if (!ticking) { ticking = true; requestAnimationFrame(update); }
    }, { passive: true });
    window.addEventListener('resize', update);
    update();
  })();

  /* 2. Deep links: D3 charts alter page height after data loads; re-align once ready. */
  (function initDeepLinkRealign() {
    function realign() {
      if (!location.hash) return;
      var el;
      try { el = document.querySelector(location.hash); } catch (e) { return; }
      if (!el) return;
      requestAnimationFrame(function () {
        requestAnimationFrame(function () {
          var root = document.documentElement;
          var prev = root.style.scrollBehavior;
          root.style.scrollBehavior = 'auto';
          el.scrollIntoView({ block: 'start' });
          root.style.scrollBehavior = prev;
        });
      });
    }
    var root = document.documentElement;
    if (root.getAttribute('data-ready') === 'true') realign();
    else if (window.MutationObserver) {
      var mo = new MutationObserver(function () {
        if (root.getAttribute('data-ready') === 'true') { mo.disconnect(); realign(); }
      });
      mo.observe(root, { attributes: true, attributeFilter: ['data-ready'] });
    }
  })();

  /* 3. Pill light/dark theme switch with localStorage persistence and system fallback. */
  (function initThemeSwitch() {
    var KEY = 'btrt-theme';
    var root = document.documentElement;
    var btn = document.getElementById('theme-toggle');
    var media = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;
    if (!btn) return;

    function stored() {
      try {
        var v = localStorage.getItem(KEY);
        return v === 'light' || v === 'dark' ? v : null;
      } catch (e) { return null; }
    }
    function effective() {
      var s = stored();
      return s || (media && media.matches ? 'dark' : 'light');
    }
    function sync() {
      var isDark = effective() === 'dark';
      btn.setAttribute('aria-checked', isDark ? 'true' : 'false');
    }

    var pref = stored();
    if (pref) root.setAttribute('data-theme', pref);
    sync();

    btn.addEventListener('click', function () {
      var next = effective() === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem(KEY, next); } catch (e) {}
      sync();
    });

    function onSystemChange() {
      if (!stored()) {
        root.removeAttribute('data-theme');
        sync();
      }
    }
    if (media) {
      if (media.addEventListener) media.addEventListener('change', onSystemChange);
      else if (media.addListener) media.addListener(onSystemChange);
    }
  })();

  /* GenAI-origin code (Gemini 4 Hydrogen, carried over from COS30049): see file header. */
  /* 4. COS30049A3-inspired disclosure-navigation flyout & mobile menu. */
  var NAV_PANELS = {
    story: [
      {
        label: 'Read the story',
        items: [
          { kind: 'primary', label: 'The 5-Chapter Investigation', href: 'index.html#top' },
          { kind: 'primary', label: 'Key Takeaways', href: 'index.html#takeaways' }
        ]
      },
      {
        label: 'Jump to a chapter',
        items: [
          { kind: 'secondary', label: '01 · The National Paradox', detail: '35× admissions per death', href: 'index.html#ch1' },
          { kind: 'secondary', label: '02 · Older Riders', detail: '+92% cycling rate (75+)', href: 'index.html#ch2' },
          { kind: 'secondary', label: '03 · Volume vs Severity', detail: '1 in 4 hospital deaths', href: 'index.html#ch3' },
          { kind: 'secondary', label: '04 · The 2020 Lockdown', detail: '70% cycling surge was falls', href: 'index.html#ch4' },
          { kind: 'secondary', label: '05 · Who Carries the Burden', detail: '1.5× rate (as recorded)', href: 'index.html#ch5' }
        ]
      }
    ],
    solutions: [
      {
        label: 'What lowers the toll',
        items: [
          { kind: 'primary', label: 'Solutions & Street Fixes', href: 'solutions.html#top' },
          { kind: 'primary', label: 'What You Can Do', href: 'solutions.html#what-you-can-do' }
        ]
      },
      {
        label: 'Jump to a section',
        items: [
          { kind: 'secondary', label: 'Safe System street map', detail: 'Real-life fixes', href: 'solutions.html#street-map' },
          { kind: 'secondary', label: 'Size of the prize', detail: '25% & 50% reach', href: 'solutions.html#s1' },
          { kind: 'secondary', label: 'Ranked measures', detail: 'Top 3 + M1–M11', href: 'solutions.html#s2' },
          { kind: 'secondary', label: '2031 ageing outlook', detail: '+37.5% at 65+', href: 'solutions.html#s3' }
        ]
      }
    ],
    causes: [
      {
        label: 'Verify the numbers',
        items: [
          { kind: 'primary', label: 'Behind the Data (4 Checks)', href: 'causes.html#top' }
        ]
      },
      {
        label: 'Statistical checks',
        items: [
          { kind: 'secondary', label: '01 · Shift-share decomposition', detail: '93% population', href: 'causes.html#c1' },
          { kind: 'secondary', label: '02 · State counting rules', detail: '+21% outside NSW/Vic', href: 'causes.html#c2' },
          { kind: 'secondary', label: '03 · April 2020 comparators', detail: '70% cycling falls', href: 'causes.html#c3' },
          { kind: 'secondary', label: '04 · First Nations bounds', detail: '25–76% remains', href: 'causes.html#c4' }
        ]
      }
    ]
  };

  function el(tag, attrs, text) {
    var node = document.createElement(tag);
    if (attrs) {
      Object.keys(attrs).forEach(function (k) {
        if (attrs[k] != null) node.setAttribute(k, attrs[k]);
      });
    }
    if (text != null) node.textContent = text;
    return node;
  }

  function makePrimaryLink(label, href) {
    var a = el('a', { class: 'nav-primary', href: href });
    var cut = label.lastIndexOf(' ') + 1;
    if (cut > 0) a.appendChild(document.createTextNode(label.slice(0, cut)));
    var last = el('span', { class: 'nav-last' }, label.slice(cut));
    var svgNS = 'http://www.w3.org/2000/svg';
    var svg = document.createElementNS(svgNS, 'svg');
    svg.setAttribute('class', 'nav-chev');
    svg.setAttribute('viewBox', '0 0 8 12');
    svg.setAttribute('width', '8');
    svg.setAttribute('height', '12');
    svg.setAttribute('aria-hidden', 'true');
    svg.setAttribute('focusable', 'false');
    var path = document.createElementNS(svgNS, 'path');
    path.setAttribute('d', 'M1.5 1.5 6 6l-4.5 4.5');
    path.setAttribute('fill', 'none');
    path.setAttribute('stroke', 'currentColor');
    path.setAttribute('stroke-width', '2');
    path.setAttribute('stroke-linecap', 'round');
    path.setAttribute('stroke-linejoin', 'round');
    svg.appendChild(path);
    last.appendChild(svg);
    a.appendChild(last);
    return a;
  }

  function makeSecondaryLink(item) {
    var a = el('a', { class: 'nav-secondary', href: item.href });
    a.appendChild(el('span', null, item.label));
    if (item.detail) {
      a.appendChild(el('span', { class: 'visually-hidden' }, ', '));
      a.appendChild(el('span', { class: 'nav-detail' }, item.detail));
    }
    return a;
  }

  function buildCols(key) {
    var cols = NAV_PANELS[key] || [];
    var wrap = el('div', { class: 'nav-cols' });
    cols.forEach(function (col, cIdx) {
      var colEl = el('div', { class: 'nav-col' });
      var eye = el('p', { class: 'nav-eyebrow' }, col.label);
      eye.style.setProperty('--i', String(Math.min(cIdx, 5)));
      colEl.appendChild(eye);
      var ul = el('ul');
      col.items.forEach(function (item, iIdx) {
        var li = el('li');
        li.style.setProperty('--i', String(Math.min(cIdx + 1 + iIdx, 5)));
        li.appendChild(item.kind === 'primary' ? makePrimaryLink(item.label, item.href) : makeSecondaryLink(item));
        ul.appendChild(li);
      });
      colEl.appendChild(ul);
      wrap.appendChild(colEl);
    });
    return wrap;
  }

  function initNav() {
    var header = document.querySelector('.app-header');
    var headerMain = header ? header.querySelector('.header-main') : null;
    var nav = document.getElementById('main-nav');
    var menuToggle = document.getElementById('nav-toggle');
    if (!header || !headerMain || !nav) return;

    var wideQuery = window.matchMedia('(min-width: 720px)');
    var hoverQuery = window.matchMedia('(min-width: 720px) and (hover: hover) and (pointer: fine)');
    var isWide = function () { return wideQuery.matches; };
    var canHover = function () { return hoverQuery.matches; };

    var items = Array.prototype.slice.call(nav.querySelectorAll('.nav-item[data-nav-item]'));
    var inlinePanels = {};
    items.forEach(function (li) {
      var key = li.getAttribute('data-nav-item');
      var inline = el('div', { id: 'nav-inline-' + key, class: 'nav-panel', hidden: '' });
      inline.appendChild(buildCols(key));
      li.appendChild(inline);
      inlinePanels[key] = inline;
    });

    /* Shared wide flyout + scrim */
    var flyout = el('div', { class: 'nav-flyout' });
    var flyoutInner = el('div', { class: 'nav-flyout-inner' });
    var flyoutContainer = el('div', { class: 'nav-container', 'aria-hidden': 'true' });
    var flyoutPanels = {};
    Object.keys(NAV_PANELS).forEach(function (key) {
      var panel = el('div', { id: 'nav-panel-' + key, class: 'nav-panel', hidden: '' });
      panel.appendChild(buildCols(key));
      flyoutContainer.appendChild(panel);
      flyoutPanels[key] = panel;
    });
    flyoutInner.appendChild(flyoutContainer);
    flyout.appendChild(flyoutInner);
    headerMain.appendChild(flyout);

    var scrim = el('div', { class: 'nav-scrim', 'aria-hidden': 'true' });
    document.body.appendChild(scrim);

    var shown = null; /* { key, how: 'hover' | 'pin' } */
    var closeTimer = 0;

    function clearCloseTimer() {
      if (closeTimer) { clearTimeout(closeTimer); closeTimer = 0; }
    }

    function measureFlyoutHeight() {
      flyout.style.height = shown && isWide() ? flyoutInner.offsetHeight + 'px' : '0px';
    }

    if (typeof ResizeObserver !== 'undefined') {
      new ResizeObserver(function () {
        if (shown && isWide()) measureFlyoutHeight();
      }).observe(flyoutInner);
    }

    /* GenAI-origin code (Gemini 4 Hydrogen, carried over from COS30049): see file header. */
    function setMobileOpen(open) {
      nav.classList.toggle('is-open', open);
      if (menuToggle) menuToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      if (!open) closePanel();
    }

    function syncUI() {
      var wide = isWide();
      var activeKey = shown ? shown.key : null;

      items.forEach(function (li) {
        var key = li.getAttribute('data-nav-item');
        var btn = li.querySelector('.nav-sub-toggle');
        var isOpen = activeKey === key;
        if (isOpen) li.setAttribute('data-open', '');
        else li.removeAttribute('data-open');
        if (btn) {
          btn.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
          btn.setAttribute('aria-controls', (wide ? 'nav-panel-' : 'nav-inline-') + key);
        }
        var inline = inlinePanels[key];
        if (inline) {
          if (!wide && isOpen) inline.removeAttribute('hidden');
          else inline.setAttribute('hidden', '');
        }
      });

      if (wide && activeKey) {
        Object.keys(flyoutPanels).forEach(function (key) {
          if (key === activeKey) flyoutPanels[key].removeAttribute('hidden');
          else flyoutPanels[key].setAttribute('hidden', '');
        });
        flyoutContainer.removeAttribute('aria-hidden');
        flyout.setAttribute('data-open', '');
        scrim.setAttribute('data-open', '');
        header.classList.add('is-flyout-open');
        requestAnimationFrame(measureFlyoutHeight);
      } else {
        flyoutContainer.setAttribute('aria-hidden', 'true');
        flyout.removeAttribute('data-open');
        scrim.removeAttribute('data-open');
        header.classList.remove('is-flyout-open');
        flyout.style.height = '0px';
      }
    }

    function openPanel(key, how) {
      clearCloseTimer();
      shown = { key: key, how: how };
      syncUI();
    }

    function closePanel() {
      clearCloseTimer();
      if (!shown) return;
      shown = null;
      syncUI();
    }

    function scheduleHoverClose(key) {
      clearCloseTimer();
      closeTimer = setTimeout(function () {
        if (shown && shown.key === key && shown.how === 'hover') closePanel();
      }, 150);
    }

    if (menuToggle) {
      menuToggle.addEventListener('click', function () {
        setMobileOpen(!nav.classList.contains('is-open'));
      });
    }

    items.forEach(function (li) {
      var key = li.getAttribute('data-nav-item');
      var link = li.querySelector('.nav-row > a');
      var toggle = li.querySelector('.nav-sub-toggle');

      li.addEventListener('pointerenter', function (e) {
        if (e.pointerType !== 'mouse' || !canHover()) return;
        openPanel(key, 'hover');
      });
      li.addEventListener('pointerleave', function (e) {
        if (e.pointerType !== 'mouse' || !canHover()) return;
        scheduleHoverClose(key);
      });

      if (link) {
        link.addEventListener('click', function () {
          closePanel();
          if (!isWide()) setMobileOpen(false);
        });
      }

      if (toggle) {
        toggle.addEventListener('click', function () {
          if (shown && shown.key === key && shown.how === 'pin') closePanel();
          else openPanel(key, 'pin');
        });
        toggle.addEventListener('keydown', function (e) {
          if (e.key !== 'ArrowDown') return;
          e.preventDefault();
          if (!shown || shown.key !== key) openPanel(key, 'pin');
          var targetPanel = (isWide() ? flyoutPanels : inlinePanels)[key];
          var firstLink = targetPanel ? targetPanel.querySelector('a') : null;
          if (firstLink) requestAnimationFrame(function () { firstLink.focus({ preventScroll: true }); });
        });
      }

      var inline = inlinePanels[key];
      if (inline) {
        inline.addEventListener('click', function (e) {
          if (e.target.closest('a')) {
            closePanel();
            setMobileOpen(false);
          }
        });
      }
    });

    flyout.addEventListener('pointerenter', clearCloseTimer);
    flyout.addEventListener('pointerleave', function () {
      if (shown && shown.how === 'hover') scheduleHoverClose(shown.key);
    });
    flyout.addEventListener('click', function (e) {
      if (e.target.closest('a')) closePanel();
    });

    scrim.addEventListener('pointerdown', closePanel);

    document.addEventListener('pointerdown', function (e) {
      if (!shown) return;
      var t = e.target;
      if (t instanceof Element && !t.closest('.nav-flyout') && !t.closest('[data-nav-item="' + shown.key + '"]')) {
        closePanel();
      }
    });

    document.addEventListener('focusin', function (e) {
      if (!shown) return;
      var t = e.target;
      if (t instanceof Element && !t.closest('.nav-flyout') && !t.closest('[data-nav-item="' + shown.key + '"]')) {
        closePanel();
      }
    });

    document.addEventListener('keydown', function (e) {
      if (e.key !== 'Escape') return;
      if (shown) {
        var key = shown.key;
        var inside = e.target instanceof Element && e.target.closest('[data-nav-item], .nav-flyout');
        closePanel();
        if (inside) {
          var btn = document.getElementById('nav-toggle-' + key);
          if (btn) btn.focus();
        }
        return;
      }
      /* phone menu: close it and return focus to the Menu button */
      if (nav.classList.contains('is-open')) {
        setMobileOpen(false);
        if (menuToggle) menuToggle.focus();
      }
    });

    window.addEventListener('hashchange', function () {
      closePanel();
      setMobileOpen(false);
    });

    if (wideQuery.addEventListener) wideQuery.addEventListener('change', syncUI);
    else if (wideQuery.addListener) wideQuery.addListener(syncUI);

    syncUI();
  }

  /* 5. Sticky section tracker (highlights the active chapter/section pill while scrolling). */
  function initSectionTracker() {
    var links = Array.prototype.slice.call(document.querySelectorAll('.section-tracker a[data-track]'));
    if (!links.length) return;

    var pairs = links.map(function (a) {
      var id = a.getAttribute('data-track');
      return { link: a, el: document.getElementById(id) };
    }).filter(function (p) { return !!p.el; });
    if (!pairs.length) return;

    function setActive(activeEl) {
      pairs.forEach(function (p) {
        if (p.el === activeEl) {
          p.link.setAttribute('aria-current', 'true');
        } else {
          p.link.removeAttribute('aria-current');
        }
      });
    }

    var ticking = false;
    function onScroll() {
      ticking = false;
      var offset = 150;
      var current = null;
      for (var i = 0; i < pairs.length; i++) {
        var rect = pairs[i].el.getBoundingClientRect();
        if (rect.top <= offset) current = pairs[i].el;
      }
      setActive(current || pairs[0].el);
    }

    window.addEventListener('scroll', function () {
      if (!ticking) { ticking = true; requestAnimationFrame(onScroll); }
    }, { passive: true });
    onScroll();
  }

  window.Shell = { scrollSpy: function () {} };
  function bootShell() {
    initNav();
    initSectionTracker();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', bootShell);
  else bootShell();
})();
