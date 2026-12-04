/* main.js: boot sequence.
   load data -> fillProse -> init every board -> scroll-spy.
   A chart that throws is logged and skipped; the rest of the page carries on. */
(function () {
  'use strict';

  /* Each section.board[id] is initialised by window.Charts[id].init(boardEl, data).
     A module that throws is logged and the board is marked data-chart-error; the rest carry on. */
  function initBoards(data) {
    var charts = window.Charts || {};
    var boards = document.querySelectorAll('section.board[id]');
    var ok = 0;
    Array.prototype.forEach.call(boards, function (el) {
      var mod = charts[el.id];
      if (!mod || typeof mod.init !== 'function') { console.warn('[main] no module registered for #' + el.id); return; }
      try { mod.init(el, data); ok++; }
      /* Error handling: if a module throws, show a short status message in its panels
         instead of leaving a half-drawn chart; the other boards carry on. */
      catch (e) { console.error('[main] #' + el.id + ' failed to init', e); Viz.showDataError(el, null, 'This chart could not be drawn. The numbers are also in the text above.'); }
    });
    return ok;
  }

  function boot() {
    Viz.loadAll('data/').then(function (data) {
      if (data.__errors.length) {
        var box = document.getElementById('load-error');
        if (box) {
          box.textContent = 'Some data files could not be loaded (' + data.__errors.join(', ') +
            '). Serve the site over HTTP (python3 -m http.server) rather than opening index.html as a file.';
          box.hidden = false;
        }
      }
      var report;
      try { report = Facts.fillProse(data); }
      catch (e) { console.error('[main] fillProse failed', e); }
      var n = initBoards(data);
      Array.prototype.forEach.call(document.querySelectorAll('.panel-chart'), Viz.a11y.watch);
      window.siteData = data;
      var root = document.documentElement;
      root.setAttribute('data-ready', 'true');
      if (report) {
        root.setAttribute('data-fill-total', String(report.total));
        root.setAttribute('data-fill-mismatches', String(report.mismatches.length));
        root.setAttribute('data-fill-errors', String(report.errors.length));
        console.info('[main] prose numbers: ' + report.total + ' filled, ' + report.mismatches.length +
          ' mismatches, ' + report.errors.length + ' errors; boards initialised: ' + n);
      }
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
