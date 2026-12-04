/* causes.js: D3 visualisations for causes.html (4 boards, 8 interactive panels).
   Reads CSVs from data/research/ produced by data_checks.py, data_checks_ch5.py and build_state_rates.py. */
(function () {
  'use strict';

  var MINUS = Viz.fmt.minusChar;
  function num(v) {
    if (v == null || v === '') return null;
    var s = String(v).replace(/[,†\s]/g, '');
    if (s === '') return null;
    var n = Number(s);
    return isNaN(n) ? null : n;
  }
  function sp(v, d) { return Viz.fmt.minus(Viz.fmt.signedPct(v, d == null ? 1 : d)); }
  function sInt(v) {
    var r = Math.round(v);
    return (r > 0 ? '+' : r < 0 ? MINUS : '') + Viz.fmt.int(Math.abs(r));
  }
  function loadResearch(names) {
    var out = { __errors: [] };
    return Promise.all(names.map(function (name) {
      return fetch('data/research/' + name + '.csv')
        .then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); })
        .then(function (txt) { out[name] = d3.csvParse(txt); })
        .catch(function (e) {
          console.error('Could not load data/research/' + name + '.csv', e);
          out[name] = [];
          out.__errors.push(name);
        });
    })).then(function () { return out; });
  }
  function mk(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  /* Ensure every .p-row's accessible name starts with its rendered visible text (WCAG 2.5.3). */
  function nameRows(sel, detailFn) {
    sel.each(function (d) {
      var node = this;
      var texts = node.querySelectorAll('text');
      for (var i = 1; i < texts.length; i++) {
        var prev = texts[i].previousSibling;
        if (!prev || prev.nodeType !== 3) {
          texts[i].parentNode.insertBefore(document.createTextNode(' '), texts[i]);
        }
      }
      var vis = (node.textContent || '').replace(/\s+/g, ' ').trim();
      var extra = detailFn ? detailFn(d) : '';
      node.setAttribute('aria-label', extra ? vis + ': ' + extra : vis);
      node.__tipNamed = false;
    });
  }

  /* ================================================================ BOARD C1 */
  function initC1(board, data) {
    if (!board) return;
    var panelA = board.querySelector('#c1-a'), panelB = board.querySelector('#c1-b');
    var hostA = panelA.querySelector('.panel-chart'), hostB = panelB.querySelector('.panel-chart');
    var titleB = panelB.querySelector('.panel-title'), subB = panelB.querySelector('.panel-sub');
    var chip = board.querySelector('.board-chip');
    var decomp = data.c2_decomposition.filter(function (r) { return r.component !== 'Change in admissions with missing age'; })
      .map(function (r) {
        var lbl = r.component.replace(' (2011 age structure held)', '').replace(' (shift in age structure)', '').replace('Total', 'Net rise (2011–21)');
        return { label: lbl, raw: r.component, adm: num(r.admissions), share: num(r.share_of_rise_pct), isTotal: r.component === 'Total' };
      });
    var ruRows = data.c2_shift_road_user.map(function (r) {
      return {
        group: r.group === 'Pedal cyclist' ? 'Cyclist' : r.group,
        raw: r.group,
        n2011: num(r.n_2011), n2021: num(r.n_2021),
        change: num(r.change), share: num(r.share_of_rise_pct), pct: num(r.pct_change)
      };
    }).filter(function (r) { return Math.abs(r.change) >= 40 || Math.abs(r.share) >= 0.8; })
      .sort(function (a, b) { return b.change - a.change; });

    var bus = Viz.bus({ bMode: 'share' });
    var ctl = board.querySelector('.explore-controls');
    ctl.innerHTML = '';
    var wrap = mk('div', 'ctl-group');
    wrap.innerHTML = '<span class="ctl-label" id="c1-bmode-lab">Chart B metric</span>' +
      '<div class="seg" role="group" aria-labelledby="c1-bmode-lab">' +
      '<button type="button" data-value="share" aria-pressed="true">Share of net rise (%)</button>' +
      '<button type="button" data-value="change" aria-pressed="false">Admissions change</button></div>';
    ctl.appendChild(wrap);
    var seg = Viz.segmented(wrap.querySelector('.seg'), {
      announce: false,
      onChange: function (v) { bus.set({ bMode: v }, 'controls'); }
    });

    function setChip() {
      chip.textContent = 'Showing: ' + (bus.get().bMode === 'share' ? 'share of +5,472 net rise' : 'admissions change (2011–2021)');
    }

    function drawA(w) {
      var narrow = w < 480;
      var m = narrow ? { top: 24, right: 12, bottom: 32, left: 12 } : { top: 24, right: 118, bottom: 34, left: 196 };
      var rowH = narrow ? 54 : 44, h = m.top + decomp.length * rowH + m.bottom;
      var iw = Math.max(110, w - m.left - m.right), ih = decomp.length * rowH;
      var xs = d3.scaleLinear().domain([-2400, 6500]).range([0, iw]);
      var svg = Viz.svg(hostA, w, h, { hidden: true });
      var g = svg.append('g').attr('transform', 'translate(' + m.left + ',' + m.top + ')');
      var ticks = narrow ? [-2000, 0, 2000, 4000, 6000] : [-2000, 0, 2000, 4000, 6000];
      g.selectAll('line.p-grid').data(ticks).join('line').attr('class', function (d) { return d === 0 ? 'p-zero' : 'p-grid'; })
        .attr('x1', xs).attr('x2', xs).attr('y1', 0).attr('y2', ih);
      g.selectAll('text.p-sub-tick').data(ticks).join('text').attr('class', 'p-sub-tick')
        .attr('x', xs).attr('y', ih + 18).attr('text-anchor', 'middle').text(function (d) {
          if (d === 0) return '0';
          return narrow ? (d > 0 ? '+' : MINUS) + (Math.abs(d) / 1000) + 'k' : sInt(d);
        });

      /* reference line for avoided deaths (~339) */
      g.append('line').attr('class', 'p-ref-rise').attr('x1', xs(339)).attr('x2', xs(339)).attr('y1', -6).attr('y2', ih);
      g.append('text').attr('class', 'p-ref-lab is-rise').attr('x', xs(339) + 4).attr('y', -9).text('Avoided deaths ~339 (0.9%)');

      var rows = g.selectAll('g.p-row').data(decomp).join('g').attr('class', 'p-row')
        .attr('transform', function (d, i) { return 'translate(0,' + (i * rowH) + ')'; });
      rows.append('rect').attr('class', 'p-row-bg').attr('x', -m.left).attr('y', 2).attr('width', w).attr('height', rowH - 4);
      if (narrow) {
        rows.append('text').attr('class', function (d) { return 'p-cat' + (d.isTotal ? ' is-bold' : ''); })
          .attr('x', 0).attr('y', 14).attr('text-anchor', 'start').text(function (d) { return d.label; });
        rows.append('rect')
          .attr('class', function (d) { return 'p-bar ' + (d.isTotal ? 'is-total' : d.adm < 0 ? 'is-fall' : 'is-rise'); })
          .attr('x', function (d) { return Math.min(xs(0), xs(d.adm)); })
          .attr('y', 24).attr('height', 18).attr('rx', 2)
          .attr('width', function (d) { return Math.max(2, Math.abs(xs(d.adm) - xs(0))); });
        rows.append('text').attr('class', 'p-bar-val')
          .attr('x', iw).attr('y', 14).attr('text-anchor', 'end')
          .text(function (d) { return sInt(d.adm) + ' (' + sp(d.share, 1) + ')'; });
      } else {
        rows.append('text').attr('class', function (d) { return 'p-cat' + (d.isTotal ? ' is-bold' : ''); })
          .attr('x', -8).attr('y', rowH / 2).attr('dy', '0.35em').attr('text-anchor', 'end').text(function (d) { return d.label; });
        rows.append('rect')
          .attr('class', function (d) { return 'p-bar ' + (d.isTotal ? 'is-total' : d.adm < 0 ? 'is-fall' : 'is-rise'); })
          .attr('x', function (d) { return Math.min(xs(0), xs(d.adm)); })
          .attr('y', 9).attr('height', rowH - 18).attr('rx', 2)
          .attr('width', function (d) { return Math.max(2, Math.abs(xs(d.adm) - xs(0))); });
        rows.append('text').attr('class', 'p-bar-val')
          .attr('x', function (d) {
            if (d.adm >= 0) return xs(d.adm) + 6;
            return xs(d.adm) > 95 ? xs(d.adm) - 5 : xs(339) + 6;
          })
          .attr('y', rowH / 2).attr('dy', '0.35em')
          .attr('text-anchor', function (d) {
            if (d.adm >= 0) return 'start';
            return xs(d.adm) > 95 ? 'end' : 'start';
          })
          .text(function (d) { return sInt(d.adm) + ' (' + sp(d.share, 1) + ')'; });
      }
      nameRows(rows, function (d) {
        return 'Contribution ' + sInt(d.adm) + ' admissions, share of net rise ' + sp(d.share, 1);
      });
      Viz.tooltip.bind(rows, function (d) {
        return '<strong>' + d.label + '</strong><br>Contribution: ' + sInt(d.adm) + ' admissions<br>Share of net rise: ' + sp(d.share, 1);
      });
      var popR = decomp.filter(function (d) { return d.raw.indexOf('Population growth') >= 0; })[0];
      var ageR = decomp.filter(function (d) { return d.raw.indexOf('ageing') >= 0; })[0];
      var rateR = decomp.filter(function (d) { return d.raw.indexOf('rate') >= 0; })[0];
      var totR = decomp.filter(function (d) { return d.isTotal; })[0];
      if (popR && ageR && rateR && totR) {
        hostA.setAttribute('aria-label',
          'Horizontal decomposition bars showing the 2011 to 2021 admission rise: population growth ' +
          sInt(popR.adm) + ' (' + sp(popR.share, 1) + '), population ageing ' +
          sInt(ageR.adm) + ' (' + sp(ageR.share, 1) + '), age-specific rate change ' +
          sInt(rateR.adm) + ' (' + sp(rateR.share, 1) + '), net rise ' +
          sInt(totR.adm) + '. Reference line: avoided deaths ~339 (0.9%).');
      }
    }

    function drawB(w) {
      var mode = bus.get().bMode;
      var narrow = w < 480;
      var m = narrow ? { top: 14, right: 12, bottom: 30, left: 12 } : { top: 18, right: 68, bottom: 30, left: 196 };
      var rowH = narrow ? 44 : 34, h = m.top + ruRows.length * rowH + m.bottom;
      var iw = Math.max(110, w - m.left - m.right), ih = ruRows.length * rowH;
      var key = mode === 'share' ? 'share' : 'change';
      var dom = mode === 'share' ? [-22, 62] : [-950, 3200];
      var xs = d3.scaleLinear().domain(dom).range([0, iw]);
      var svg = Viz.svg(hostB, w, h, { hidden: true });
      var g = svg.append('g').attr('transform', 'translate(' + m.left + ',' + m.top + ')');
      var ticks = xs.ticks(narrow ? 4 : 5);
      g.selectAll('line.p-grid').data(ticks).join('line').attr('class', function (d) { return d === 0 ? 'p-zero' : 'p-grid'; })
        .attr('x1', xs).attr('x2', xs).attr('y1', 0).attr('y2', ih);
      g.selectAll('text.p-sub-tick').data(ticks).join('text').attr('class', 'p-sub-tick')
        .attr('x', xs).attr('y', ih + 18).attr('text-anchor', 'middle')
        .text(function (d) {
          if (d === 0) return mode === 'share' ? '0%' : '0';
          if (mode === 'share') return sp(d, 0);
          return narrow ? (d > 0 ? '+' : MINUS) + (Math.abs(d) / 1000) + 'k' : sInt(d);
        });

      var rows = g.selectAll('g.p-row').data(ruRows).join('g').attr('class', 'p-row')
        .attr('transform', function (d, i) { return 'translate(0,' + (i * rowH) + ')'; });
      rows.append('rect').attr('class', 'p-row-bg').attr('x', -m.left).attr('y', 1).attr('width', w).attr('height', rowH - 2);
      if (narrow) {
        rows.append('text').attr('class', 'p-cat').attr('x', 0).attr('y', 13).attr('text-anchor', 'start')
          .text(function (d) { return d.group; });
        rows.append('rect')
          .attr('class', function (d) { return 'p-bar ' + (d[key] >= 0 ? 'is-rise' : 'is-fall'); })
          .attr('x', function (d) { return Math.min(xs(0), xs(d[key])); })
          .attr('y', 21).attr('height', 15).attr('rx', 2)
          .attr('width', function (d) { return Math.max(2, Math.abs(xs(d[key]) - xs(0))); });
        rows.append('text').attr('class', 'p-bar-val')
          .attr('x', iw).attr('y', 13).attr('text-anchor', 'end')
          .text(function (d) { return mode === 'share' ? sp(d.share, 1) : sInt(d.change); });
      } else {
        rows.append('text').attr('class', 'p-cat').attr('x', -8).attr('y', rowH / 2).attr('dy', '0.35em').attr('text-anchor', 'end')
          .text(function (d) { return d.group; });
        rows.append('rect')
          .attr('class', function (d) { return 'p-bar ' + (d[key] >= 0 ? 'is-rise' : 'is-fall'); })
          .attr('x', function (d) { return Math.min(xs(0), xs(d[key])); })
          .attr('y', 7).attr('height', rowH - 14).attr('rx', 2)
          .attr('width', function (d) { return Math.max(2, Math.abs(xs(d[key]) - xs(0))); });
        rows.append('text').attr('class', 'p-bar-val')
          .attr('x', function (d) {
            var v = d[key];
            if (v >= 0) return xs(v) + 5;
            return xs(v) > 52 ? xs(v) - 5 : xs(0) + 5;
          })
          .attr('y', rowH / 2).attr('dy', '0.35em')
          .attr('text-anchor', function (d) {
            var v = d[key];
            if (v >= 0) return 'start';
            return xs(v) > 52 ? 'end' : 'start';
          })
          .text(function (d) { return mode === 'share' ? sp(d.share, 1) : sInt(d.change); });
      }
      nameRows(rows, function (d) {
        return '2011 ' + Viz.fmt.int(d.n2011) + ' to 2021 ' + Viz.fmt.int(d.n2021) +
          ', change ' + sInt(d.change) + ' (' + sp(d.pct, 1) + '), share of net rise ' + sp(d.share, 1);
      });
      Viz.tooltip.bind(rows, function (d) {
        return '<strong>' + d.raw + '</strong><br>2011: ' + Viz.fmt.int(d.n2011) + ' &rarr; 2021: ' + Viz.fmt.int(d.n2021) +
          '<br>Change: ' + sInt(d.change) + ' (' + sp(d.pct, 1) + ')<br>Share of net rise: ' + sp(d.share, 1);
      });
      var totR = decomp.filter(function (d) { return d.isTotal; })[0];
      var byGrp = {};
      ruRows.forEach(function (d) { byGrp[d.group] = d; });
      if (byGrp['Cyclist'] && byGrp['Car driver'] && byGrp['Motorcyclist'] && byGrp['Car passenger'] && byGrp['Pedestrian']) {
        var c = byGrp['Cyclist'], drv = byGrp['Car driver'], mc = byGrp['Motorcyclist'],
          cp = byGrp['Car passenger'], pd = byGrp['Pedestrian'];
        if (mode === 'share') {
          hostB.setAttribute('aria-label',
            'Diverging bars showing each road user\'s share of the ' + (totR ? sInt(totR.adm) : '+5,472') +
            ' net rise from 2011 to 2021: Cyclist ' + sp(c.share, 1) + ', Car driver ' + sp(drv.share, 1) +
            ', Motorcyclist ' + sp(mc.share, 1) + ', while Car passenger (' + sp(cp.share, 1) +
            ') and Pedestrian (' + sp(pd.share, 1) + ') fell.');
        } else {
          hostB.setAttribute('aria-label',
            'Diverging bars showing change in annual admissions from 2011 to 2021 by road user: Cyclist ' +
            sInt(c.change) + ', Car driver ' + sInt(drv.change) + ', Motorcyclist ' + sInt(mc.change) +
            ', while Car passenger (' + sInt(cp.change) + ') and Pedestrian (' + sInt(pd.change) + ') fell.');
        }
      }
    }

    var rA = Viz.responsive(hostA, drawA);
    var rB = Viz.responsive(hostB, drawB);
    bus.on(function (st, changed) {
      if (changed.indexOf('bMode') >= 0) {
        seg.set(st.bMode, true);
        titleB.textContent = st.bMode === 'share'
          ? 'Cyclists, drivers and motorcyclists supplied the net rise'
          : 'Cyclists (+2,772) and car drivers (+2,379) drove the count rise';
        subB.textContent = (st.bMode === 'share' ? 'Share of the +5,472 net rise' : 'Change in annual admissions') + ' by road user · 2011 to 2021';
        rB.redraw();
        Viz.flash(panelB);
        setChip();
        var byGrp = {};
        ruRows.forEach(function (d) { byGrp[d.group] = d; });
        var c = byGrp['Cyclist'], drv = byGrp['Car driver'], mc = byGrp['Motorcyclist'];
        if (c && drv && mc) {
          Viz.announce(st.bMode === 'share'
            ? 'Chart B showing share of the +5,472 net rise: cyclists ' + sp(c.share, 1) + ', car drivers ' + sp(drv.share, 1) + ', motorcyclists ' + sp(mc.share, 1) + '.'
            : 'Chart B showing admissions change (2011 to 2021): cyclists ' + sInt(c.change) + ', car drivers ' + sInt(drv.change) + ', motorcyclists ' + sInt(mc.change) + '.');
        }
      }
    });
    setChip();
    Viz.onThemeChange(function () { rA.redraw(); rB.redraw(); });
  }

  /* ================================================================ BOARD C2 */
  function initC2(board, data) {
    if (!board) return;
    var panelA = board.querySelector('#c2-a'), panelB = board.querySelector('#c2-b');
    var hostA = panelA.querySelector('.panel-chart'), hostB = panelB.querySelector('.panel-chart');
    var titleA = panelA.querySelector('.panel-title');
    var chip = board.querySelector('.board-chip');
    var raw = data.c3_state_rates.map(function (r) {
      return {
        state: r.state, year: num(r.year), adm: num(r.admissions), pop: num(r.population),
        rate: num(r.rate_per_100k), r11: num(r.rate_2011), r21: num(r.rate_2021),
        chg: num(r.rate_chg_pct), popChg: num(r.pop_chg_pct)
      };
    });
    var STATES = ['Tas', 'NT', 'Qld', 'Excl NSW+Vic', 'ACT', 'SA', 'Vic', 'WA', 'NSW'];
    var byState = {};
    STATES.forEach(function (st) {
      byState[st] = raw.filter(function (r) { return r.state === st; }).sort(function (a, b) { return a.year - b.year; });
    });
    var summary = STATES.map(function (st) {
      var rows = byState[st], first = rows[0];
      return { state: st, r11: first.r11, r21: first.r21, chg: first.chg, popChg: first.popChg };
    }).sort(function (a, b) { return b.chg - a.chg; });

    var bus = Viz.bus({ state: 'Excl NSW+Vic' });
    var ctl = board.querySelector('.explore-controls');
    ctl.innerHTML = '';
    var fld = mk('div', 'ctl-field');
    fld.innerHTML = '<label class="ctl-label" for="c2s-sel">Highlight state</label><select id="c2s-sel">' +
      summary.map(function (s) { return '<option value="' + s.state + '"' + (s.state === 'Excl NSW+Vic' ? ' selected' : '') + '>' + s.state + ' (' + sp(s.chg, 1) + ')</option>'; }).join('') +
      '</select>';
    ctl.appendChild(fld);
    var selEl = fld.querySelector('select');
    selEl.addEventListener('change', function () { bus.set({ state: selEl.value }, 'controls'); });

    function setChip() {
      var st = bus.get().state, r = summary.filter(function (x) { return x.state === st; })[0];
      chip.textContent = 'Selected: ' + st + ' · ' + Viz.fmt.dp1(r.r11) + ' → ' + Viz.fmt.dp1(r.r21) + ' per 100k (' + sp(r.chg, 1) + ')';
    }

    var ymaxA = Math.max(300, Math.ceil(d3.max(raw, function (r) { return r.rate || 0; }) / 50) * 50);

    function drawA(w) {
      var sel = bus.get().state, narrow = w < 460;
      var m = { top: 42, right: narrow ? 94 : 126, bottom: 30, left: 42 };
      var h = Viz.height(w, { ratio: 0.62, min: 300, max: 390 });
      var iw = Math.max(120, w - m.left - m.right), ih = h - m.top - m.bottom;
      var x = d3.scaleLinear().domain([2011, 2021]).range([0, iw]);
      var y = d3.scaleLinear().domain([80, ymaxA]).range([ih, 0]);
      var svg = Viz.svg(hostA, w, h, { hidden: true });
      var g = svg.append('g').attr('transform', 'translate(' + m.left + ',' + m.top + ')');

      /* Vic 2012 & NSW 2017 counting break markers */
      [
        { yr: 2012, label: narrow ? 'Vic (2012)' : 'Vic break (2012)' },
        { yr: 2017, label: narrow ? 'NSW (2017)' : 'NSW break (2017)' }
      ].forEach(function (b) {
        g.append('line').attr('class', 'c2s-break-line').attr('x1', x(b.yr)).attr('x2', x(b.yr)).attr('y1', 0).attr('y2', ih);
        g.append('text').attr('class', 'c2s-break-lab').attr('x', x(b.yr) + 3).attr('y', -6).text(b.label);
      });

      var ticks = d3.range(100, ymaxA + 1, 50);
      g.selectAll('line.p-grid').data(ticks).join('line').attr('class', 'p-grid')
        .attr('x1', 0).attr('x2', iw).attr('y1', y).attr('y2', y);
      g.selectAll('text.p-sub-tick').data(ticks).join('text').attr('class', 'p-sub-tick')
        .attr('x', -8).attr('y', y).attr('dy', '0.32em').attr('text-anchor', 'end').text(function (d) { return d; });
      g.selectAll('text.c2s-xt').data([2011, 2013, 2015, 2017, 2019, 2021]).join('text').attr('class', 'p-sub-tick')
        .attr('x', x).attr('y', ih + 18).attr('text-anchor', 'middle').text(function (d) { return d; });
      svg.append('text').attr('class', 'p-ylab').attr('x', 4).attr('y', 14).text('Admissions per 100,000');

      var line = d3.line().x(function (d) { return x(d.year); }).y(function (d) { return y(d.rate); });
      /* draw context lines first, then selected */
      var ordered = STATES.filter(function (s) { return s !== sel; }).concat([sel]);
      var ends = [];
      ordered.forEach(function (st) {
        var rows = byState[st], isSel = st === sel, isRef = st === 'Excl NSW+Vic' && !isSel;
        var cls = 'c2s-line' + (isSel ? ' is-sel' : '') + (isRef ? ' is-ref' : '') + (isSel && rows[0].chg < 0 ? ' is-fall' : '');
        g.append('path').attr('class', cls).attr('d', line(rows));
        if (isSel || isRef || st === 'NT' || st === 'NSW' || st === 'Qld') {
          var end = rows[rows.length - 1];
          ends.push({ st: st, isSel: isSel, rate: end.rate, y: y(end.rate) });
        }
      });
      ends.sort(function (a, b) { return a.y - b.y; });
      for (var ei = 1; ei < ends.length; ei++) {
        if (ends[ei].y - ends[ei - 1].y < 14) ends[ei].y = ends[ei - 1].y + 14;
      }
      ends.forEach(function (e) {
        var t = g.append('text').attr('class', 'c2s-end' + (e.isSel ? '' : ' is-muted'))
          .attr('x', iw + 6).attr('y', e.y).attr('dy', '0.32em');
        if (e.isSel && narrow && e.st === 'Excl NSW+Vic') {
          t.append('tspan').attr('x', iw + 6).attr('dy', '-0.35em').text('Excl NSW+Vic');
          t.append('tspan').attr('x', iw + 6).attr('dy', '1.15em').text(Viz.fmt.dp1(e.rate));
        } else {
          t.text(e.st + (e.isSel ? ' ' + Viz.fmt.dp1(e.rate) : ''));
        }
      });

      /* invisible column hover targets by year */
      var step = iw / 10;
      var hits = g.selectAll('rect.c2s-hit').data(d3.range(2011, 2022)).join('rect')
        .attr('class', 'p-hit').attr('x', function (yr) { return x(yr) - step / 2; }).attr('width', step).attr('y', 0).attr('height', ih);
      Viz.tooltip.bind(hits, function (yr) {
        var rows = byState[sel], r = rows.filter(function (x) { return x.year === yr; })[0];
        return '<strong>' + sel + ' &middot; ' + yr + '</strong><br>' + Viz.fmt.dp1(r.rate) + ' per 100,000<br>' +
          Viz.fmt.int(r.adm) + ' admissions &middot; pop ' + Viz.fmt.int(r.pop);
      });
      var selSummary = summary.filter(function (x) { return x.state === sel; })[0];
      if (selSummary) {
        hostA.setAttribute('aria-label',
          'Multi-line chart of admissions per 100,000 residents by jurisdiction, 2011 to 2021, highlighting ' +
          sel + ': ' + Viz.fmt.dp1(selSummary.r11) + ' in 2011 to ' + Viz.fmt.dp1(selSummary.r21) +
          ' per 100,000 in 2021 (' + sp(selSummary.chg, 1) + '). Counting breaks marked for Victoria in 2012 and NSW in 2017.');
      }
    }

    function drawB(w) {
      var sel = bus.get().state;
      var m = { top: 14, right: 62, bottom: 30, left: 102 };
      var rowH = 34, h = m.top + summary.length * rowH + m.bottom;
      var iw = Math.max(100, w - m.left - m.right), ih = summary.length * rowH;
      var xs = d3.scaleLinear().domain([-42, 62]).range([0, iw]);
      var svg = Viz.svg(hostB, w, h, { hidden: true });
      var g = svg.append('g').attr('transform', 'translate(' + m.left + ',' + m.top + ')');
      var ticks = [-25, 0, 25, 50];
      g.selectAll('line.p-grid').data(ticks).join('line').attr('class', function (d) { return d === 0 ? 'p-zero' : 'p-grid'; })
        .attr('x1', xs).attr('x2', xs).attr('y1', 0).attr('y2', ih);
      g.selectAll('text.p-sub-tick').data(ticks).join('text').attr('class', 'p-sub-tick')
        .attr('x', xs).attr('y', ih + 18).attr('text-anchor', 'middle').text(function (d) { return d === 0 ? '0%' : sp(d, 0); });

      var rows = g.selectAll('g.p-row').data(summary).join('g')
        .attr('class', function (d) { return 'p-row' + (d.state === sel ? ' is-sel' : ''); })
        .attr('transform', function (d, i) { return 'translate(0,' + (i * rowH) + ')'; })
        .attr('role', 'button').attr('aria-pressed', function (d) { return d.state === sel ? 'true' : 'false'; });
      rows.append('rect').attr('class', 'p-row-bg').attr('x', -m.left).attr('y', 1).attr('width', w).attr('height', rowH - 2);
      rows.append('text').attr('class', function (d) { return 'p-cat' + (d.state === 'Excl NSW+Vic' || d.state === sel ? ' is-bold' : ''); })
        .attr('x', -8).attr('y', rowH / 2).attr('dy', '0.35em').attr('text-anchor', 'end').text(function (d) { return d.state; });
      rows.append('rect')
        .attr('class', function (d) { return 'p-bar ' + (d.state === 'Excl NSW+Vic' ? 'is-total' : d.chg >= 0 ? 'is-rise' : 'is-fall'); })
        .attr('x', function (d) { return Math.min(xs(0), xs(d.chg)); })
        .attr('y', 7).attr('height', rowH - 14).attr('rx', 2)
        .attr('width', function (d) { return Math.max(2, Math.abs(xs(d.chg) - xs(0))); });
      rows.append('text').attr('class', 'p-bar-val')
        .attr('x', function (d) {
          if (d.chg >= 0) return xs(d.chg) + 5;
          return xs(d.chg) > 52 ? xs(d.chg) - 5 : xs(0) + 5;
        })
        .attr('y', rowH / 2).attr('dy', '0.35em')
        .attr('text-anchor', function (d) {
          if (d.chg >= 0) return 'start';
          return xs(d.chg) > 52 ? 'end' : 'start';
        })
        .text(function (d) { return sp(d.chg, 1); });

      rows.on('click', function (ev, d) { bus.set({ state: d.state }, 'panel-b'); });
      rows.on('keydown', function (ev, d) {
        if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); bus.set({ state: d.state }, 'panel-b'); }
      });
      nameRows(rows, function (d) {
        return '2011 ' + Viz.fmt.dp1(d.r11) + ' to 2021 ' + Viz.fmt.dp1(d.r21) + ' per 100,000, population growth ' + sp(d.popChg, 1);
      });
      Viz.tooltip.bind(rows, function (d) {
        return '<strong>' + d.state + '</strong><br>2011: ' + Viz.fmt.dp1(d.r11) + ' &rarr; 2021: ' + Viz.fmt.dp1(d.r21) + ' per 100k<br>' +
          'Rate change: ' + sp(d.chg, 1) + ' · Pop growth: ' + sp(d.popChg, 1);
      });
      var top = summary[0], bot = summary[summary.length - 1];
      var selRow = summary.filter(function (x) { return x.state === sel; })[0];
      if (top && bot && selRow) {
        hostB.setAttribute('aria-label',
          'Diverging horizontal bars of state per-person rate changes from 2011 to 2021, from ' +
          top.state + ' (' + sp(top.chg, 1) + ') to ' + bot.state + ' (' + sp(bot.chg, 1) + '). Selected: ' +
          sel + ' (' + sp(selRow.chg, 1) + '). Select a bar to highlight its trend.');
      }
    }

    var rA = Viz.responsive(hostA, drawA);
    var rB = Viz.responsive(hostB, drawB);
    bus.on(function (st, changed, source) {
      if (changed.indexOf('state') >= 0) {
        selEl.value = st.state;
        var row = summary.filter(function (x) { return x.state === st.state; })[0];
        var hadFocus = hostB.contains(document.activeElement);
        titleA.textContent = st.state + ': ' + Viz.fmt.dp1(row.r11) + ' to ' + Viz.fmt.dp1(row.r21) + ' per 100,000 (' + sp(row.chg, 1) + ')';
        rA.redraw(); rB.redraw();
        if (hadFocus) {
          var selBtn = hostB.querySelector('.p-row.is-sel');
          if (selBtn && selBtn.focus) {
            try { selBtn.focus({ preventScroll: true }); } catch (e) { selBtn.focus(); }
          }
        }
        if (source === 'panel-b') Viz.flash(panelA);
        else Viz.flash(panelB);
        setChip();
        if (row) {
          Viz.announce('Highlighted ' + st.state + ': ' + Viz.fmt.dp1(row.r11) + ' to ' + Viz.fmt.dp1(row.r21) +
            ' per 100,000 from 2011 to 2021 (' + sp(row.chg, 1) + '; population growth ' + sp(row.popChg, 1) + ').');
        }
      }
    });
    setChip();
    Viz.onThemeChange(function () { rA.redraw(); rB.redraw(); });
  }

  /* ================================================================ BOARD C3 */
  function initC3(board, data) {
    if (!board) return;
    var panelA = board.querySelector('#c3-a'), panelB = board.querySelector('#c3-b');
    var hostA = panelA.querySelector('.panel-chart'), hostB = panelB.querySelector('.panel-chart');
    var titleA = panelA.querySelector('.panel-title'), subA = panelA.querySelector('.panel-sub');
    var titleB = panelB.querySelector('.panel-title'), subB = panelB.querySelector('.panel-sub');
    var chip = board.querySelector('.board-chip');

    var causeMap = {};
    data.c11_did_cause.forEach(function (r) { causeMap[r.cause] = r; });
    var ruMap = {};
    data.c11_did_road_user.forEach(function (r) { ruMap[r.road_user] = r; });

    var rowsA = [
      { label: 'Pedestrian', apr: num(ruMap['Pedestrian'].Apr_pct), mj: num(ruMap['Pedestrian']['Mar-Jun_pct']), kind: 'ru' },
      { label: 'Car passenger', apr: num(ruMap['Car passenger'].Apr_pct), mj: num(ruMap['Car passenger']['Mar-Jun_pct']), kind: 'ru' },
      { label: 'Car driver', apr: num(ruMap['Car driver'].Apr_pct), mj: num(ruMap['Car driver']['Mar-Jun_pct']), kind: 'ru' },
      { label: 'Motorcyclist', apr: num(ruMap['Motorcyclist'].Apr_pct), mj: num(ruMap['Motorcyclist']['Mar-Jun_pct']), kind: 'ru' },
      { label: 'All traffic crashes', apr: num(causeMap['Traffic'].Apr_pct), mj: num(causeMap['Traffic'].MarJun_pct), kind: 'total' },
      { label: 'Medical events (comp.)', apr: num(causeMap['Medical events'].Apr_pct), mj: num(causeMap['Medical events'].MarJun_pct), kind: 'comp' },
      { label: 'All other trauma (comp.)', apr: num(causeMap['All other trauma events'].Apr_pct), mj: num(causeMap['All other trauma events'].MarJun_pct), kind: 'comp' },
      { label: 'Pedal cyclist', apr: num(ruMap['Pedal cyclist'].Apr_pct), mj: num(ruMap['Pedal cyclist']['Mar-Jun_pct']), kind: 'ru' }
    ];
    var pooledApr = num(ruMap['Pedestrian'].Apr_comparators_pct);
    var pooledMJ = num(ruMap['Pedestrian']['Mar-Jun_comparators_pct']);

    var cycRows = data.c12_cyclists_counterparty.filter(function (r) {
      return r.group !== 'ALL CYCLISTS' && (Math.abs(num(r.chg)) >= 10 || num(r.n_2019) >= 200);
    }).map(function (r) {
      return {
        label: r.group === 'OTHER & UNSPECIFIED' ? 'Other & unspecified' : r.group,
        n19: num(r.n_2019), n20: num(r.n_2020),
        chg: num(r.chg), share: num(r.share_of_total_rise_pct), pct21: num(r.AprDec21_pct)
      };
    }).sort(function (a, b) { return b.chg - a.chg; });

    var bus = Viz.bus({ win: 'apr', cycMode: 'rise' });
    var ctl = board.querySelector('.explore-controls');
    ctl.innerHTML = '';
    var g1 = mk('div', 'ctl-group');
    g1.innerHTML = '<span class="ctl-label" id="c3-win-lab">Chart A window</span>' +
      '<div class="seg" role="group" aria-labelledby="c3-win-lab">' +
      '<button type="button" data-value="apr" aria-pressed="true">April 2020</button>' +
      '<button type="button" data-value="mj" aria-pressed="false">Mar–Jun 2020</button></div>';
    var g2 = mk('div', 'ctl-group');
    g2.innerHTML = '<span class="ctl-label" id="c3-cyc-lab">Chart B view</span>' +
      '<div class="seg" role="group" aria-labelledby="c3-cyc-lab">' +
      '<button type="button" data-value="rise" aria-pressed="true">2020 rise (counts)</button>' +
      '<button type="button" data-value="p21" aria-pressed="false">2021 vs 2019 (%)</button></div>';
    ctl.appendChild(g1); ctl.appendChild(g2);
    var seg1 = Viz.segmented(g1.querySelector('.seg'), { announce: false, onChange: function (v) { bus.set({ win: v }, 'controls'); } });
    var seg2 = Viz.segmented(g2.querySelector('.seg'), { announce: false, onChange: function (v) { bus.set({ cycMode: v }, 'controls'); } });

    function setChip() {
      var s = bus.get();
      chip.textContent = 'Showing: ' + (s.win === 'apr' ? 'April 2020' : 'Mar–Jun 2020') + ' · ' + (s.cycMode === 'rise' ? 'Apr–Dec 2020 cyclist rise' : 'Apr–Dec 2021 persistence');
    }

    function drawA(w) {
      var win = bus.get().win, narrow = w < 480;
      var m = narrow ? { top: 24, right: 12, bottom: 30, left: 12 } : { top: 24, right: 56, bottom: 30, left: 168 };
      var rowH = narrow ? 46 : 36, h = m.top + rowsA.length * rowH + m.bottom;
      var iw = Math.max(100, w - m.left - m.right), ih = rowsA.length * rowH;
      var xs = d3.scaleLinear().domain([-74, 26]).range([0, iw]);
      var svg = Viz.svg(hostA, w, h, { hidden: true });
      var g = svg.append('g').attr('transform', 'translate(' + m.left + ',' + m.top + ')');
      var ticks = narrow ? [-60, -30, 0, 20] : [-60, -40, -20, 0, 20];
      g.selectAll('line.p-grid').data(ticks).join('line').attr('class', function (d) { return d === 0 ? 'p-zero' : 'p-grid'; })
        .attr('x1', xs).attr('x2', xs).attr('y1', 0).attr('y2', ih);
      g.selectAll('text.p-sub-tick').data(ticks).join('text').attr('class', 'p-sub-tick')
        .attr('x', xs).attr('y', ih + 18).attr('text-anchor', 'middle').text(function (d) { return d === 0 ? '0%' : sp(d, 0); });

      var refV = win === 'apr' ? pooledApr : pooledMJ;
      g.append('line').attr('class', 'p-ref').attr('x1', xs(refV)).attr('x2', xs(refV)).attr('y1', -6).attr('y2', ih);
      g.append('text').attr('class', 'p-ref-lab').attr('x', xs(refV) - 4).attr('y', -9).attr('text-anchor', 'end')
        .text('Comparators ' + sp(refV, 1));

      var rows = g.selectAll('g.p-row').data(rowsA).join('g').attr('class', 'p-row')
        .attr('transform', function (d, i) { return 'translate(0,' + (i * rowH) + ')'; });
      rows.append('rect').attr('class', 'p-row-bg').attr('x', -m.left).attr('y', 1).attr('width', w).attr('height', rowH - 2);
      if (narrow) {
        rows.append('text').attr('class', function (d) { return 'p-cat' + (d.kind === 'total' ? ' is-bold' : ''); })
          .attr('x', 0).attr('y', 13).attr('text-anchor', 'start').text(function (d) { return d.label; });
        rows.append('rect')
          .attr('class', function (d) {
            var v = win === 'apr' ? d.apr : d.mj;
            if (d.kind === 'comp') return 'p-bar is-muted';
            if (d.kind === 'total') return 'p-bar is-total';
            return 'p-bar ' + (v >= 0 ? 'is-rise' : 'is-fall');
          })
          .attr('x', function (d) { var v = win === 'apr' ? d.apr : d.mj; return Math.min(xs(0), xs(v)); })
          .attr('y', 21).attr('height', 16).attr('rx', 2)
          .attr('width', function (d) { var v = win === 'apr' ? d.apr : d.mj; return Math.max(2, Math.abs(xs(v) - xs(0))); });
        rows.append('text').attr('class', 'p-bar-val')
          .attr('x', iw).attr('y', 13).attr('text-anchor', 'end')
          .text(function (d) { return sp(win === 'apr' ? d.apr : d.mj, 1); });
      } else {
        rows.append('text').attr('class', function (d) { return 'p-cat' + (d.kind === 'total' ? ' is-bold' : ''); })
          .attr('x', -8).attr('y', rowH / 2).attr('dy', '0.35em').attr('text-anchor', 'end').text(function (d) { return d.label; });
        rows.append('rect')
          .attr('class', function (d) {
            var v = win === 'apr' ? d.apr : d.mj;
            if (d.kind === 'comp') return 'p-bar is-muted';
            if (d.kind === 'total') return 'p-bar is-total';
            return 'p-bar ' + (v >= 0 ? 'is-rise' : 'is-fall');
          })
          .attr('x', function (d) { var v = win === 'apr' ? d.apr : d.mj; return Math.min(xs(0), xs(v)); })
          .attr('y', 7).attr('height', rowH - 14).attr('rx', 2)
          .attr('width', function (d) { var v = win === 'apr' ? d.apr : d.mj; return Math.max(2, Math.abs(xs(v) - xs(0))); });
        rows.append('text').attr('class', 'p-bar-val')
          .each(function (d) {
            var v = win === 'apr' ? d.apr : d.mj;
            var t = d3.select(this);
            var barW = Math.abs(xs(v) - xs(0));
            var nearRef = v < 0 && v > refV && Math.abs(xs(v) - xs(refV)) < 46;
            if (v >= 0) {
              t.attr('x', xs(v) + 5).attr('text-anchor', 'start');
            } else if (nearRef) {
              t.attr('x', xs(0) + 6).attr('text-anchor', 'start');
            } else if (xs(v) > 52) {
              t.attr('x', xs(v) - 5).attr('text-anchor', 'end');
            } else if (barW >= 54) {
              t.attr('x', xs(v) + 6).attr('text-anchor', 'start')
                .style('fill', 'var(--paper)').style('stroke', 'none');
            } else {
              t.attr('x', xs(0) + 5).attr('text-anchor', 'start');
            }
          })
          .attr('y', rowH / 2).attr('dy', '0.35em')
          .text(function (d) { return sp(win === 'apr' ? d.apr : d.mj, 1); });
      }
      nameRows(rows, function (d) {
        var v = win === 'apr' ? d.apr : d.mj;
        return 'Change vs 2019 ' + sp(v, 1) + ', gap vs comparators ' + sp(v - refV, 1) + ' percentage points';
      });
      Viz.tooltip.bind(rows, function (d) {
        var v = win === 'apr' ? d.apr : d.mj;
        return '<strong>' + d.label + '</strong><br>Change vs 2019: ' + sp(v, 1) +
          '<br>Gap vs comparators: ' + sp(v - refV, 1) + ' percentage points';
      });
      var byLbl = {};
      rowsA.forEach(function (d) { byLbl[d.label] = win === 'apr' ? d.apr : d.mj; });
      var winName = win === 'apr' ? 'April 2020' : 'March to June 2020';
      if (byLbl['All traffic crashes'] != null && byLbl['Pedestrian'] != null && byLbl['Pedal cyclist'] != null) {
        hostA.setAttribute('aria-label',
          'Diverging bars comparing ' + winName + ' hospital admission changes versus 2019: all traffic crashes ' +
          sp(byLbl['All traffic crashes'], 1) + ', pooled medical and other trauma comparators ' + sp(refV, 1) +
          ' (medical events ' + sp(byLbl['Medical events (comp.)'], 1) + ', other trauma ' + sp(byLbl['All other trauma (comp.)'], 1) +
          '). Pedestrians changed ' + sp(byLbl['Pedestrian'], 1) + ', car passengers ' + sp(byLbl['Car passenger'], 1) +
          ', while pedal cyclists rose ' + sp(byLbl['Pedal cyclist'], 1) + '.');
      }
    }

    function drawB(w) {
      var mode = bus.get().cycMode, narrow = w < 480;
      var m = narrow ? { top: 16, right: 12, bottom: 30, left: 12 } : { top: 18, right: 92, bottom: 30, left: 160 };
      var rowH = narrow ? 48 : 42, h = m.top + cycRows.length * rowH + m.bottom;
      var iw = Math.max(100, w - m.left - m.right), ih = cycRows.length * rowH;
      var dom = mode === 'rise' ? [-150, 950] : [-15, 30];
      var xs = d3.scaleLinear().domain(dom).range([0, iw]);
      var svg = Viz.svg(hostB, w, h, { hidden: true });
      var g = svg.append('g').attr('transform', 'translate(' + m.left + ',' + m.top + ')');
      var ticks = xs.ticks(narrow ? 4 : 5);
      g.selectAll('line.p-grid').data(ticks).join('line').attr('class', function (d) { return d === 0 ? 'p-zero' : 'p-grid'; })
        .attr('x1', xs).attr('x2', xs).attr('y1', 0).attr('y2', ih);
      g.selectAll('text.p-sub-tick').data(ticks).join('text').attr('class', 'p-sub-tick')
        .attr('x', xs).attr('y', ih + 18).attr('text-anchor', 'middle')
        .text(function (d) { return mode === 'rise' ? (d === 0 ? '0' : sInt(d)) : (d === 0 ? '0%' : sp(d, 0)); });

      var rows = g.selectAll('g.p-row').data(cycRows).join('g').attr('class', 'p-row')
        .attr('transform', function (d, i) { return 'translate(0,' + (i * rowH) + ')'; });
      rows.append('rect').attr('class', 'p-row-bg').attr('x', -m.left).attr('y', 2).attr('width', w).attr('height', rowH - 4);
      if (narrow) {
        rows.append('text').attr('class', 'p-cat').attr('x', 0).attr('y', 14).attr('text-anchor', 'start')
          .text(function (d) { return d.label; });
        rows.append('rect')
          .attr('class', function (d) { var v = mode === 'rise' ? d.chg : d.pct21; return 'p-bar ' + (v >= 0 ? 'is-rise' : 'is-fall'); })
          .attr('x', function (d) { var v = mode === 'rise' ? d.chg : d.pct21; return Math.min(xs(0), xs(v)); })
          .attr('y', 22).attr('height', 16).attr('rx', 2)
          .attr('width', function (d) { var v = mode === 'rise' ? d.chg : d.pct21; return Math.max(2, Math.abs(xs(v) - xs(0))); });
        rows.append('text').attr('class', 'p-bar-val')
          .attr('x', iw).attr('y', 14).attr('text-anchor', 'end')
          .text(function (d) { return mode === 'rise' ? sInt(d.chg) + ' (' + Viz.fmt.dp1(d.share) + '%)' : sp(d.pct21, 1); });
      } else {
        rows.append('text').attr('class', 'p-cat').attr('x', -8).attr('y', rowH / 2).attr('dy', '0.35em').attr('text-anchor', 'end')
          .text(function (d) { return d.label; });
        rows.append('rect')
          .attr('class', function (d) { var v = mode === 'rise' ? d.chg : d.pct21; return 'p-bar ' + (v >= 0 ? 'is-rise' : 'is-fall'); })
          .attr('x', function (d) { var v = mode === 'rise' ? d.chg : d.pct21; return Math.min(xs(0), xs(v)); })
          .attr('y', 8).attr('height', rowH - 16).attr('rx', 2)
          .attr('width', function (d) { var v = mode === 'rise' ? d.chg : d.pct21; return Math.max(2, Math.abs(xs(v) - xs(0))); });
        rows.append('text').attr('class', 'p-bar-val')
          .attr('x', function (d) {
            var v = mode === 'rise' ? d.chg : d.pct21;
            if (v >= 0) return xs(v) + 5;
            return xs(v) > 66 ? xs(v) - 5 : xs(0) + 5;
          })
          .attr('y', rowH / 2).attr('dy', '0.35em')
          .attr('text-anchor', function (d) {
            var v = mode === 'rise' ? d.chg : d.pct21;
            if (v >= 0) return 'start';
            return xs(v) > 66 ? 'end' : 'start';
          })
          .text(function (d) { return mode === 'rise' ? sInt(d.chg) + ' (' + Viz.fmt.dp1(d.share) + '%)' : sp(d.pct21, 1); });
      }
      nameRows(rows, function (d) {
        return 'Apr–Dec 2019 ' + Viz.fmt.int(d.n19) + ' to 2020 ' + Viz.fmt.int(d.n20) +
          ', Apr–Dec 2021 vs 2019 ' + sp(d.pct21, 1);
      });
      Viz.tooltip.bind(rows, function (d) {
        return '<strong>' + d.label + '</strong><br>Apr–Dec 2019: ' + Viz.fmt.int(d.n19) + ' &rarr; 2020: ' + Viz.fmt.int(d.n20) +
          '<br>2020 change: ' + sInt(d.chg) + ' (' + Viz.fmt.dp1(d.share) + '% of rise)<br>Apr–Dec 2021 vs 2019: ' + sp(d.pct21, 1);
      });
      var fallsR = cycRows.filter(function (d) { return d.label.indexOf('Non-collision') >= 0; })[0];
      var carR = cycRows.filter(function (d) { return d.label.indexOf('Car/ute/van') >= 0; })[0];
      var othR = cycRows.filter(function (d) { return d.label.indexOf('Other') >= 0; })[0];
      if (fallsR && carR) {
        if (mode === 'rise') {
          hostB.setAttribute('aria-label',
            'Horizontal bars of April to December 2020 cyclist admission change versus 2019 by counterparty (total +1,238): non-collision falls ' +
            sInt(fallsR.chg) + ' (' + Viz.fmt.dp1(fallsR.share) + '% of rise)' +
            (othR ? ', other and unspecified ' + sInt(othR.chg) + ' (' + Viz.fmt.dp1(othR.share) + '%)' : '') +
            ', car, ute or van ' + sInt(carR.chg) + ' (' + Viz.fmt.dp1(carR.share) + '%).');
        } else {
          hostB.setAttribute('aria-label',
            'Diverging bars of April to December 2021 cyclist admissions compared with 2019 by counterparty: non-collision falls stayed ' +
            sp(fallsR.pct21, 1) + ' above 2019, while car, ute or van collisions changed ' + sp(carR.pct21, 1) + '.');
        }
      }
    }

    var rA = Viz.responsive(hostA, drawA), rB = Viz.responsive(hostB, drawB);
    bus.on(function (st, changed) {
      var msgs = [];
      if (changed.indexOf('win') >= 0) {
        seg1.set(st.win, true);
        titleA.textContent = (st.win === 'apr' ? 'April 2020 vs April 2019' : 'March–June 2020 vs 2019') + ': traffic crashes beside other hospital activity';
        subA.textContent = 'Percentage change vs 2019 · dashed line shows pooled comparator (' + sp(st.win === 'apr' ? pooledApr : pooledMJ, 1) + ')';
        rA.redraw(); Viz.flash(panelA);
        var byLbl = {};
        rowsA.forEach(function (d) { byLbl[d.label] = st.win === 'apr' ? d.apr : d.mj; });
        var refV = st.win === 'apr' ? pooledApr : pooledMJ;
        msgs.push('Chart A showing ' + (st.win === 'apr' ? 'April 2020 vs April 2019' : 'March–June 2020 vs 2019') +
          ': traffic crashes ' + sp(byLbl['All traffic crashes'], 1) + ', pooled comparators ' + sp(refV, 1) +
          ', pedestrians ' + sp(byLbl['Pedestrian'], 1) + ', pedal cyclists ' + sp(byLbl['Pedal cyclist'], 1) + '.');
      }
      if (changed.indexOf('cycMode') >= 0) {
        seg2.set(st.cycMode, true);
        titleB.textContent = st.cycMode === 'rise'
          ? 'April–December 2020 cyclist rise (+1,238): non-collision falls supplied 70%'
          : 'April–December 2021: falls stayed +23.6% above 2019 while car collisions returned to baseline';
        subB.textContent = st.cycMode === 'rise'
          ? 'Change in cyclist admissions vs 2019 by counterparty · April–December 2020'
          : 'Percentage change vs April–December 2019 · April–December 2021';
        rB.redraw(); Viz.flash(panelB);
        var fallsR = cycRows.filter(function (d) { return d.label.indexOf('Non-collision') >= 0; })[0];
        var carR = cycRows.filter(function (d) { return d.label.indexOf('Car/ute/van') >= 0; })[0];
        if (fallsR && carR) {
          msgs.push(st.cycMode === 'rise'
            ? 'Chart B showing April–December 2020 cyclist rise (+1,238): non-collision falls supplied ' + sInt(fallsR.chg) + ' (' + Viz.fmt.dp1(fallsR.share) + '%), car collisions ' + sInt(carR.chg) + '.'
            : 'Chart B showing April–December 2021 vs 2019 persistence: non-collision falls stayed ' + sp(fallsR.pct21, 1) + ' while car collisions were ' + sp(carR.pct21, 1) + '.');
        }
      }
      setChip();
      if (msgs.length) Viz.announce(msgs.join(' '));
    });
    setChip();
    Viz.onThemeChange(function () { rA.redraw(); rB.redraw(); });
  }

  /* ================================================================ BOARD C4 */
  function initC4(board, data) {
    if (!board) return;
    var panelA = board.querySelector('#c4-a'), panelB = board.querySelector('#c4-b');
    var hostA = panelA.querySelector('.panel-chart'), hostB = panelB.querySelector('.panel-chart');
    var titleA = panelA.querySelector('.panel-title'), subA = panelA.querySelector('.panel-sub');
    var titleB = panelB.querySelector('.panel-title'), subB = panelB.querySelector('.panel-sub');
    var chip = board.querySelector('.board-chip');

    var stepRows = [
      { label: 'Total count rise (2011–21)', val: 1053, pct: 100.0 },
      { label: 'After population growth (+22%)', val: num(data.c5x_bound_steps[5].value), pct: num(data.c5x_bound_steps[5].pct_of_rise) },
      { label: 'After pop + 88%→100% ID (mult.)', val: num(data.c5x_bound_steps[4].value), pct: num(data.c5x_bound_steps[4].pct_of_rise) },
      { label: 'Extreme stacking (−339 not stated)', val: 262.65, pct: 24.9 }
    ];
    var ppRows = [
      { label: 'Headline (back-cast 2011)', pct: num(data.c5x_bound_perperson[0].pct) },
      { label: 'After 88%→100% ID correction', pct: num(data.c5x_bound_perperson[1].pct) },
      { label: 'Census-based 2011 (669,900)', pct: num(data.c5x_bound_perperson[2].pct) },
      { label: 'Census 2011 + ID correction', pct: num(data.c5x_bound_perperson[3].pct) }
    ];
    var asrRows = data.c5x_asr.filter(function (r) { return r.denominator !== 'uniform split'; }).map(function (r) {
      var lbl = r.year + (r.denominator.indexOf('669,900') >= 0 ? ' (Census 669,900)' : r.year === '2011' ? ' (back-cast)' : '');
      return { label: lbl, year: r.year, ratio: num(r.asr_ratio), lo: num(r.ratio_lo), hi: num(r.ratio_hi), crude: num(r.crude_ratio) };
    });
    var remRows = data.c5x_bound_remoteness.filter(function (r) { return r.remoteness !== 'Sum of bands'; }).map(function (r) {
      return { label: r.remoteness, comp: num(r.assumed_completeness_2011), rise: num(r.rise), rem: num(r.remainder_multiplicative), pct: num(r.remainder_pct_of_band_rise) };
    });

    var bus = Viz.bus({ aMode: 'counts', bMode: 'ratio' });
    var ctl = board.querySelector('.explore-controls');
    ctl.innerHTML = '';
    var g1 = mk('div', 'ctl-group');
    g1.innerHTML = '<span class="ctl-label" id="c4-a-lab">Chart A</span>' +
      '<div class="seg" role="group" aria-labelledby="c4-a-lab">' +
      '<button type="button" data-value="counts" aria-pressed="true">Count rise bounds</button>' +
      '<button type="button" data-value="pp" aria-pressed="false">Per-person bounds (%)</button></div>';
    var g2 = mk('div', 'ctl-group');
    g2.innerHTML = '<span class="ctl-label" id="c4-b-lab">Chart B</span>' +
      '<div class="seg" role="group" aria-labelledby="c4-b-lab">' +
      '<button type="button" data-value="ratio" aria-pressed="true">Age-standardised ratio</button>' +
      '<button type="button" data-value="rem" aria-pressed="false">Surviving rise by area</button></div>';
    ctl.appendChild(g1); ctl.appendChild(g2);
    var seg1 = Viz.segmented(g1.querySelector('.seg'), { announce: false, onChange: function (v) { bus.set({ aMode: v }, 'controls'); } });
    var seg2 = Viz.segmented(g2.querySelector('.seg'), { announce: false, onChange: function (v) { bus.set({ bMode: v }, 'controls'); } });

    function setChip() {
      var s = bus.get();
      chip.textContent = 'Showing: ' + (s.aMode === 'counts' ? 'count rise remaining' : 'per-person rise (+14% to +56%)') +
        ' · ' + (s.bMode === 'ratio' ? 'age-standardised ratio (95% CI)' : 'rise surviving by remoteness');
    }

    function drawA(w) {
      var mode = bus.get().aMode, narrow = w < 480;
      var rowsData = mode === 'counts' ? stepRows : ppRows;
      var m = narrow ? { top: 24, right: 12, bottom: 30, left: 12 } : { top: 24, right: 104, bottom: 30, left: 224 };
      var rowH = narrow ? 52 : 44, h = m.top + rowsData.length * rowH + m.bottom;
      var iw = Math.max(100, w - m.left - m.right), ih = rowsData.length * rowH;
      var xs = d3.scaleLinear().domain([0, mode === 'counts' ? 1150 : 65]).range([0, iw]);
      var svg = Viz.svg(hostA, w, h, { hidden: true });
      var g = svg.append('g').attr('transform', 'translate(' + m.left + ',' + m.top + ')');
      var ticks = mode === 'counts' ? (narrow ? [0, 500, 1000] : [0, 500, 1000]) : xs.ticks(4);
      g.selectAll('line.p-grid').data(ticks).join('line').attr('class', function (d) { return d === 0 ? 'p-zero' : 'p-grid'; })
        .attr('x1', xs).attr('x2', xs).attr('y1', 0).attr('y2', ih);
      g.selectAll('text.p-sub-tick').data(ticks).join('text').attr('class', 'p-sub-tick')
        .attr('x', xs).attr('y', ih + 18).attr('text-anchor', 'middle')
        .text(function (d) { return mode === 'counts' ? Viz.fmt.int(d) : '+' + d + '%'; });

      if (mode === 'pp') {
        g.append('line').attr('class', 'p-ref').attr('x1', xs(40.9)).attr('x2', xs(40.9)).attr('y1', -6).attr('y2', ih);
        g.append('text').attr('class', 'p-ref-lab').attr('x', narrow ? xs(40.9) - 4 : xs(40.9) + 4)
          .attr('y', -9).attr('text-anchor', narrow ? 'end' : 'start').text('Remote benchmark +40.9%');
      }

      var rows = g.selectAll('g.p-row').data(rowsData).join('g').attr('class', 'p-row')
        .attr('transform', function (d, i) { return 'translate(0,' + (i * rowH) + ')'; });
      rows.append('rect').attr('class', 'p-row-bg').attr('x', -m.left).attr('y', 2).attr('width', w).attr('height', rowH - 4);
      if (narrow) {
        rows.append('text').attr('class', 'p-cat').attr('x', 0).attr('y', 14).attr('text-anchor', 'start')
          .text(function (d) { return d.label; });
        rows.append('rect').attr('class', 'p-bar is-accent2')
          .attr('x', 0).attr('y', 24).attr('height', 18).attr('rx', 2)
          .attr('width', function (d) { return Math.max(2, xs(mode === 'counts' ? d.val : d.pct)); });
        rows.append('text').attr('class', 'p-bar-val')
          .attr('x', iw).attr('y', 14).attr('text-anchor', 'end')
          .text(function (d) {
            return mode === 'counts' ? Viz.fmt.int(d.val) + ' (' + Viz.fmt.dp1(d.pct) + '%)' : sp(d.pct, 1);
          });
      } else {
        rows.append('text').attr('class', 'p-cat').attr('x', -8).attr('y', rowH / 2).attr('dy', '0.35em').attr('text-anchor', 'end')
          .text(function (d) { return d.label; });
        rows.append('rect').attr('class', 'p-bar is-accent2')
          .attr('x', 0).attr('y', 9).attr('height', rowH - 18).attr('rx', 2)
          .attr('width', function (d) { return Math.max(2, xs(mode === 'counts' ? d.val : d.pct)); });
        rows.append('text').attr('class', 'p-bar-val')
          .attr('x', function (d) { return xs(mode === 'counts' ? d.val : d.pct) + 6; })
          .attr('y', rowH / 2).attr('dy', '0.35em')
          .text(function (d) {
            return mode === 'counts' ? Viz.fmt.int(d.val) + ' (' + Viz.fmt.dp1(d.pct) + '%)' : sp(d.pct, 1);
          });
      }
      nameRows(rows, function (d) {
        return mode === 'counts'
          ? Viz.fmt.int(d.val) + ' admissions (' + Viz.fmt.dp1(d.pct) + '% of +1,053 rise)'
          : 'Per-person rise 2011–2021 ' + sp(d.pct, 1);
      });
      Viz.tooltip.bind(rows, function (d) {
        return mode === 'counts'
          ? '<strong>' + d.label + '</strong><br>' + Viz.fmt.int(d.val) + ' admissions (' + Viz.fmt.dp1(d.pct) + '% of +1,053 rise)'
          : '<strong>' + d.label + '</strong><br>Per-person rise 2011–2021: ' + sp(d.pct, 1);
      });
      if (mode === 'counts') {
        hostA.setAttribute('aria-label',
          'Horizontal bars showing First Nations admission count rise remaining from 2011 to 2021: ' +
          stepRows.map(function (d) { return d.label + ' ' + Viz.fmt.int(d.val) + ' (' + Viz.fmt.dp1(d.pct) + '%)'; }).join(', ') + '.');
      } else {
        hostA.setAttribute('aria-label',
          'Horizontal bars of First Nations per-person admission rise from 2011 to 2021 across denominator and identification bounds, beside the +40.9% Remote benchmark: ' +
          ppRows.map(function (d) { return d.label + ' ' + sp(d.pct, 1); }).join(', ') + '.');
      }
    }

    function drawB(w) {
      var mode = bus.get().bMode, narrow = w < 480;
      if (mode === 'ratio') {
        var m = narrow ? { top: 24, right: 12, bottom: 34, left: 12 } : { top: 24, right: 56, bottom: 34, left: 158 };
        var rowH = narrow ? 50 : 44, h = m.top + asrRows.length * rowH + m.bottom;
        var iw = Math.max(100, w - m.left - m.right), ih = asrRows.length * rowH;
        var xs = d3.scaleLinear().domain([0.8, 1.7]).range([0, iw]);
        var svg = Viz.svg(hostB, w, h, { hidden: true });
        var g = svg.append('g').attr('transform', 'translate(' + m.left + ',' + m.top + ')');
        var ticks = [0.8, 1.0, 1.2, 1.4, 1.6];
        g.selectAll('line.p-grid').data(ticks).join('line').attr('class', function (d) { return d === 1.0 ? 'p-zero' : 'p-grid'; })
          .attr('x1', xs).attr('x2', xs).attr('y1', 0).attr('y2', ih);
        g.selectAll('text.p-sub-tick').data(ticks).join('text').attr('class', 'p-sub-tick')
          .attr('x', xs).attr('y', ih + 18).attr('text-anchor', 'middle').text(function (d) { return d.toFixed(1) + '×'; });
        g.append('text').attr('class', 'p-ref-lab').attr('x', xs(1.0) + 4).attr('y', -8).text('1.0 = parity');

        var rows = g.selectAll('g.p-row').data(asrRows).join('g').attr('class', 'p-row')
          .attr('transform', function (d, i) { return 'translate(0,' + (i * rowH) + ')'; });
        rows.append('rect').attr('class', 'p-row-bg').attr('x', -m.left).attr('y', 2).attr('width', w).attr('height', rowH - 4);
        if (narrow) {
          rows.append('text').attr('class', 'p-cat').attr('x', 0).attr('y', 14).attr('text-anchor', 'start')
            .text(function (d) { return d.label; });
          rows.append('line').attr('class', 'p-whisker')
            .attr('x1', function (d) { return xs(d.lo); }).attr('x2', function (d) { return xs(d.hi); })
            .attr('y1', 32).attr('y2', 32);
          rows.append('circle').attr('class', 'p-dot').attr('cx', function (d) { return xs(d.ratio); }).attr('cy', 32).attr('r', 5.5);
          rows.append('text').attr('class', 'p-bar-val')
            .attr('x', iw).attr('y', 14).attr('text-anchor', 'end')
            .text(function (d) { return d.ratio.toFixed(2) + '× (' + d.lo.toFixed(2) + '–' + d.hi.toFixed(2) + ')'; });
        } else {
          rows.append('text').attr('class', 'p-cat').attr('x', -8).attr('y', rowH / 2).attr('dy', '0.35em').attr('text-anchor', 'end')
            .text(function (d) { return d.label; });
          rows.append('line').attr('class', 'p-whisker')
            .attr('x1', function (d) { return xs(d.lo); }).attr('x2', function (d) { return xs(d.hi); })
            .attr('y1', rowH / 2).attr('y2', rowH / 2);
          rows.append('circle').attr('class', 'p-dot').attr('cx', function (d) { return xs(d.ratio); }).attr('cy', rowH / 2).attr('r', 5.5);
          rows.append('text').attr('class', 'p-bar-val')
            .attr('x', function (d) { return xs(d.hi) + 8; }).attr('y', rowH / 2).attr('dy', '0.35em')
            .text(function (d) { return d.ratio.toFixed(2); });
        }
        nameRows(rows, function (d) {
          return 'Age-standardised ratio ' + d.ratio.toFixed(2) + ' (95% CI ' + d.lo.toFixed(2) + '–' + d.hi.toFixed(2) + '), crude ratio ' + d.crude.toFixed(2);
        });
        Viz.tooltip.bind(rows, function (d) {
          return '<strong>' + d.label + '</strong><br>Age-standardised ratio: ' + d.ratio.toFixed(2) +
            ' (95% CI ' + d.lo.toFixed(2) + '–' + d.hi.toFixed(2) + ')<br>Crude ratio: ' + d.crude.toFixed(2);
        });
      } else {
        var m2 = narrow ? { top: 20, right: 12, bottom: 34, left: 12 } : { top: 20, right: 78, bottom: 34, left: 122 };
        var rowH2 = narrow ? 52 : 52, h2 = m2.top + remRows.length * rowH2 + m2.bottom;
        var iw2 = Math.max(100, w - m2.left - m2.right), ih2 = remRows.length * rowH2;
        var xs2 = d3.scaleLinear().domain([0, 100]).range([0, iw2]);
        var svg2 = Viz.svg(hostB, w, h2, { hidden: true });
        var g2 = svg2.append('g').attr('transform', 'translate(' + m2.left + ',' + m2.top + ')');
        [0, 25, 50, 75, 100].forEach(function (t) {
          g2.append('line').attr('class', t === 0 ? 'p-zero' : 'p-grid').attr('x1', xs2(t)).attr('x2', xs2(t)).attr('y1', 0).attr('y2', ih2);
          g2.append('text').attr('class', 'p-sub-tick').attr('x', xs2(t)).attr('y', ih2 + 18).attr('text-anchor', 'middle').text(t + '%');
        });
        var rows2 = g2.selectAll('g.p-row').data(remRows).join('g').attr('class', 'p-row')
          .attr('transform', function (d, i) { return 'translate(0,' + (i * rowH2) + ')'; });
        rows2.append('rect').attr('class', 'p-row-bg').attr('x', -m2.left).attr('y', 2).attr('width', w).attr('height', rowH2 - 4);
        if (narrow) {
          rows2.append('text').attr('class', 'p-cat').attr('x', 0).attr('y', 14).attr('text-anchor', 'start')
            .text(function (d) { return d.label; });
          rows2.append('rect').attr('class', 'p-bar is-accent2').attr('x', 0).attr('y', 24).attr('height', 18).attr('rx', 2)
            .attr('width', function (d) { return xs2(d.pct); });
          rows2.append('text').attr('class', 'p-bar-val').attr('x', iw2).attr('y', 14).attr('text-anchor', 'end')
            .text(function (d) { return Viz.fmt.dp1(d.pct) + '%'; });
        } else {
          rows2.append('text').attr('class', 'p-cat').attr('x', -8).attr('y', rowH2 / 2).attr('dy', '0.35em').attr('text-anchor', 'end')
            .text(function (d) { return d.label; });
          rows2.append('rect').attr('class', 'p-bar is-accent2').attr('x', 0).attr('y', 11).attr('height', rowH2 - 22).attr('rx', 2)
            .attr('width', function (d) { return xs2(d.pct); });
          rows2.append('text').attr('class', 'p-bar-val').attr('x', function (d) { return xs2(d.pct) + 6; }).attr('y', rowH2 / 2).attr('dy', '0.35em')
            .text(function (d) { return Viz.fmt.dp1(d.pct) + '%'; });
        }
        nameRows(rows2, function (d) {
          return 'Assumed 2011 completeness ' + d.comp + '%, rise surviving ' + Viz.fmt.int(d.rem) + ' of ' + Viz.fmt.int(d.rise);
        });
        Viz.tooltip.bind(rows2, function (d) {
          return '<strong>' + d.label + '</strong><br>Assumed 2011 completeness: ' + d.comp + '%<br>Rise surviving pop &amp; ID bounds: ' +
            Viz.fmt.int(d.rem) + ' of ' + Viz.fmt.int(d.rise) + ' (' + Viz.fmt.dp1(d.pct) + '%)';
        });
      }
      if (mode === 'ratio') {
        hostB.setAttribute('aria-label',
          'Dot plot with 95% confidence intervals showing First Nations versus non-Indigenous age-standardised rate ratios (parity 1.0×): ' +
          asrRows.map(function (d) { return d.label + ' ' + d.ratio.toFixed(2) + '× (' + d.lo.toFixed(2) + ' to ' + d.hi.toFixed(2) + ')'; }).join(', ') + '.');
      } else {
        hostB.setAttribute('aria-label',
          'Horizontal bars showing share of 2011 to 2021 First Nations count rise surviving population and identification bounds by remoteness: ' +
          remRows.map(function (d) { return d.label + ' ' + Viz.fmt.dp1(d.pct) + '% (' + Viz.fmt.int(d.rem) + ' of ' + Viz.fmt.int(d.rise) + ')'; }).join(', ') + '.');
      }
    }

    var rA = Viz.responsive(hostA, drawA), rB = Viz.responsive(hostB, drawB);
    bus.on(function (st, changed) {
      var msgs = [];
      if (changed.indexOf('aMode') >= 0) {
        seg1.set(st.aMode, true);
        titleA.textContent = st.aMode === 'counts'
          ? 'How much of the +1,053 rise in First Nations admissions remains after each check'
          : 'Per-person rise lies between +14% and +56% across denominator and ID bounds';
        subA.textContent = st.aMode === 'counts'
          ? 'Count rise (2011 to 2021) remaining after population growth and 88% → 100% identification bounds'
          : 'Per-person percentage rise (2011 to 2021) beside the +40.9% Remote benchmark';
        rA.redraw(); Viz.flash(panelA);
        if (st.aMode === 'counts') {
          msgs.push('Chart A showing count rise bounds: ' + Viz.fmt.dp1(stepRows[1].pct) + '% (' + sInt(stepRows[1].val) +
            ') remains after population growth and ' + Viz.fmt.dp1(stepRows[2].pct) + '% (' + sInt(stepRows[2].val) + ') after identification correction.');
        } else {
          msgs.push('Chart A showing per-person rise bounds (2011 to 2021): between ' +
            sp(ppRows[3].pct, 1) + ' and ' + sp(ppRows[0].pct, 1) + ' across denominator and identification sensitivity checks.');
        }
      }
      if (changed.indexOf('bMode') >= 0) {
        seg2.set(st.bMode, true);
        titleB.textContent = st.bMode === 'ratio'
          ? 'Age-standardised rate ratio (First Nations vs non-Indigenous), 2011–2021'
          : '82% of the Remote rise survives population and identification corrections';
        subB.textContent = st.bMode === 'ratio'
          ? '95% Poisson confidence intervals · showing 2011 denominator sensitivity (0.97 vs 1.18)'
          : 'Share of 2011–2021 count rise surviving population & identification bounds by remoteness';
        rB.redraw(); Viz.flash(panelB);
        if (st.bMode === 'ratio' && asrRows.length >= 4) {
          msgs.push('Chart B showing age-standardised rate ratios: ' + asrRows[0].ratio.toFixed(2) + ' to ' +
            asrRows[1].ratio.toFixed(2) + ' in 2011, ' + asrRows[2].ratio.toFixed(2) + ' in 2016, rising to ' +
            asrRows[3].ratio.toFixed(2) + ' in 2021.');
        } else {
          msgs.push('Chart B showing surviving rise by remoteness: ' +
            remRows.map(function (d) { return d.label + ' ' + Viz.fmt.dp1(d.pct) + '%'; }).join(', ') + '.');
        }
      }
      setChip();
      if (msgs.length) Viz.announce(msgs.join(' '));
    });
    setChip();
    Viz.onThemeChange(function () { rA.redraw(); rB.redraw(); });
  }

  /* Error handling: run one board's init. If one of the CSVs this board needs failed to load,
     or the init throws, show a status message in that board's panels (Viz.showDataError)
     and let the other boards carry on. */
  function safeInit(id, fn, data, files) {
    var el = document.getElementById(id);
    if (!el) return;
    var missing = files.filter(function (f) { return data.__errors.indexOf(f) >= 0; });
    if (missing.length) {
      console.warn('[' + id + '] not drawn, missing data: ' + missing.join(', '));
      Viz.showDataError(el, missing.map(function (f) { return f + '.csv'; }).join(', '));
      return;
    }
    try { fn(el, data); }
    catch (e) {
      console.warn('[' + id + '] board could not be drawn', e);
      Viz.showDataError(el, null, 'This chart could not be drawn. The numbers are also in the text above.');
    }
  }

  /* ================================================================ BOOT */
  var FILES = [
    'c2_decomposition', 'c2_shift_road_user', 'c3_state_rates',
    'c11_did_cause', 'c11_did_road_user', 'c12_cyclists_counterparty',
    'c5x_bound_steps', 'c5x_bound_perperson', 'c5x_asr', 'c5x_bound_remoteness'
  ];

  function boot() {
    loadResearch(FILES).then(function (data) {
      if (data.__errors.length) {
        var box = document.getElementById('load-error');
        if (box) {
          box.textContent = 'Some research data files could not be loaded (' + data.__errors.join(', ') + '). Serve over HTTP.';
          box.hidden = false;
        }
      }
      safeInit('c1', initC1, data, ['c2_decomposition', 'c2_shift_road_user']);
      safeInit('c2', initC2, data, ['c3_state_rates']);
      safeInit('c3', initC3, data, ['c11_did_cause', 'c11_did_road_user', 'c12_cyclists_counterparty']);
      safeInit('c4', initC4, data, ['c5x_bound_steps', 'c5x_bound_perperson', 'c5x_asr', 'c5x_bound_remoteness']);
      var causesScope = document.getElementById('causes-section') || document;
      Array.prototype.forEach.call(causesScope.querySelectorAll('.panel-chart'), Viz.a11y.watch);
      document.documentElement.setAttribute('data-ready', 'true');
      console.info('[causes] 4 boards initialised');
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
