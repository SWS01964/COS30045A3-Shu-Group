/* solutions.js: D3 visualisations and interactive policy platform for solutions.html.
   All numbers come from data/research/*.csv or verified [V] entries in SOLUTIONS.md. */
(function () {
  'use strict';

  var NATIONAL_ADM = 39598.333333333336;
  function num(v) {
    if (v == null || v === '') return null;
    var s = String(v).replace(/[,†\s]/g, '');
    if (s === '') return null;
    var n = Number(s);
    return isNaN(n) ? null : n;
  }
  function mk(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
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

  /* Verified [V]-only metadata for M1-M11 + E1 (SOLUTIONS.md §2 & §3) */
  var MEASURES = [
    {
      id: 'E1', rank: 'Do first', score: 'Enabler', inj: '-', evid: '-', eq: '-', grade: 'C (data step)',
      name: 'Measure serious injury & exposure',
      short: 'Linked hospital–police–death count + exposure, Indigenous status & e-bike codes',
      actors: ['Federal', 'State'], chapters: ['1', '2', '4', '5'],
      target: 'All road users (100%); fills the 29.9% gap outside M1–M11',
      effect: 'Austroads Stage 2 linked 7 jurisdictions (not WA); linked estimates were ~9% lower than hospital-only counts.',
      status2026: 'Data Hub carries an AIHW hospital series (2011–21, ~2-yr lag, 39,505 in 2021, no Indigenous status). Linkage, exposure, Indigenous status and e-bike detail are missing.',
      gap: 'Federal & State: fund linked police–hospital–death series, national km ridden by age, e-bike codes, and state admission-rule notes.',
      cost: 'Low cost, 2–5 years.',
      kpiFilter: 'E1'
    },
    {
      id: 'M1', rank: '1=', score: '27', inj: 3, evid: 3, eq: 3, grade: 'A / B',
      name: 'Lower speeds with physical calming',
      short: '30–40 km/h strips, schools & aged care paired with raised crossings',
      actors: ['State', 'Council'], chapters: ['1', '2', '3', '4'],
      target: 'Urban pedestrians, cyclists & motorcyclists (5,074/yr); all pedestrians (2,696/yr)',
      effect: 'Pedestrian fatality risk ~5% at 30 km/h, 13% at 40, 29% at 50 (Hussain 2019; NRSS). Vic new 40 km/h limits: casualty −9.7%, pedestrian −23.8% (MUARC 2026); Melbourne strips −14% / −17%, BCR 13. Yarra sign-only trial moved speeds little.',
      status2026: 'Used in Victorian shopping strips and NSW 40 km/h high-pedestrian zones; area-wide residential defaults remain rare.',
      gap: 'State: 40 km/h default in strips, schools & aged care. Council: pair limits with self-enforcing calming.',
      cost: 'Perth: raised intersection with signals $1.27m; calming on 690 m $650,000. Austroads: 12/12 speed-reduction scenarios BCR > 1.',
      kpiFilter: 'M1'
    },
    {
      id: 'M2', rank: '1=', score: '27', inj: 3, evid: 3, eq: 3, grade: 'A / B',
      name: 'Safe System road upgrades',
      short: 'Roundabouts, sealed shoulders, edge lines & barriers (regional/remote window)',
      actors: ['Federal', 'State', 'Council'], chapters: ['1', '2', '5'],
      target: 'Regional & remote car occupants & motorcyclists (9,486/yr; 5,041 single-vehicle)',
      effect: 'Roundabouts: fatal −65%, injury −40% (Elvik 2017, 44 studies). WA rural sealed shoulders & edge lines: run-off-road −35.5%, fatal & serious −25.5%, BCR 2.1 (prelim.). Each extra AusRAP star roughly halves risk (modelled).',
      status2026: 'State & federal upgrades exist, but standard appraisal undervalues low-traffic remote roads (BITRE RR158).',
      gap: 'Federal: ring-fenced regional/remote/community-roads stream with equity-weighted appraisal; report star ratings.',
      cost: 'Perth roundabout $250k–$1.35m; WA shoulders/barriers $100k–$500k/km; edge lines <$100k/km.',
      kpiFilter: 'M2'
    },
    {
      id: 'M4', rank: '3=', score: '12', inj: 2, evid: 2, eq: 3, grade: 'B (route) / C–D',
      name: 'Separated, connected cycle routes',
      short: 'Physically separated tracks & protected junctions, evaluated for injuries',
      actors: ['State', 'Council'], chapters: ['2', '4'],
      target: 'Cyclists hit by car or heavy vehicle (1,614/yr; 146 aged 65+)',
      effect: 'Toronto & Vancouver: cycle tracks OR 0.11 (0.02–0.54) per route segment vs major streets with parked cars & no bike facilities (Teschke 2012). Cochrane: weak overall & junction caution. Vic pop-ups (94.6 km, 7.7 km separated): volumes +6%, 65% felt safer, no injury eval.',
      status2026: 'Pop-up rollouts occurred in 2020–21; Australian before-and-after injury evaluations are missing.',
      gap: 'State & Council: tie cycling funds to physical separation, width for mixed speeds, protected junctions & injury evaluation.',
      cost: 'Victoria 2025: protected on-road $0.5–2.5m/km; off-road $0.5–2.0m/km. Qld BCRs (incl. health/time): Cairns 7.4, David Low Way 4.3, Veloway 1 Stage D 0.4.',
      kpiFilter: 'M4'
    },
    {
      id: 'M7', rank: '3=', score: '12', inj: 2, evid: 2, eq: 3, grade: 'C (crossings) / D',
      name: 'Safer crossings & walk times',
      short: 'Refuges, kerb extensions & raised platforms near aged care, hospitals & shops',
      actors: ['Council', 'State'], chapters: ['3'],
      target: 'Pedestrians 65+ hit by motor vehicle (559/yr, 26.7 deaths); all pedestrians (2,696/yr)',
      effect: 'Austroads crash-reduction factors: raised platform 20%, kerb extension 35%, refuge 15–45%, signals 45% (non-additive). No injury effect found for slower 1.0 m/s walk times.',
      status2026: 'WA guidelines permit 1.0 m/s walk timing near aged care, hospitals, schools or where >15% are priority users.',
      gap: 'Council & State: add physical crossing treatments at older-walker sites; trial longer walk times and report injuries.',
      cost: 'Perth: refuge or kerb extension $100,000–$500,000 (WA bands, 2021).',
      kpiFilter: 'M7'
    },
    {
      id: 'M9', rank: '3=', score: '12', inj: 2, evid: 2, eq: 3, grade: 'B (trauma) / D',
      name: 'Post-crash care & remote retrieval',
      short: 'Regional trauma systems & retrieval-time targets (judged by deaths & disability)',
      actors: ['Health', 'State'], chapters: ['1', '5'],
      target: 'All admissions (39,598/yr, 197.7 deaths); Remote residents (1,118/yr)',
      effect: 'Victorian trauma system: adjusted odds of in-hospital death 0.62 (0.48–0.80) for major trauma (Cameron 2008). Remote WA retrieval delays documented, no effect size.',
      status2026: 'State trauma systems operate; better care creates survivors (raising admissions), so judge by deaths and disability.',
      gap: 'State & Health: publish retrieval-time targets for remote road crashes.',
      cost: 'Melbourne trauma service: $7,600 per life year gained (2012 $; one centre).',
      kpiFilter: 'M9'
    },
    {
      id: 'M3', rank: '6', score: '6', inj: 1, evid: 3, eq: 2, grade: 'B',
      name: 'Camera enforcement at full strength',
      short: 'Fixed, mobile & point-to-point speed/phone/seatbelt enforcement kept steady',
      actors: ['State'], chapters: ['1', '3', '4'],
      target: 'Reach: all motor-vehicle occupants & motorcyclists (29,182/yr)',
      effect: 'Cochrane (35 studies): fatal & serious crashes fell 11–44% near camera sites (range, not pooled). MUARC 366: more mobile camera enforcement associated with fewer forecast pandemic fatalities.',
      status2026: 'Widely in place; lower marginal score reflects existing coverage rather than lower importance.',
      gap: 'State: keep cameras funded through traffic shocks and publish hours and results.',
      cost: 'Low net cost (revenue-offset; no verified Australian BCR in [V] set).',
      kpiFilter: 'M3'
    },
    {
      id: 'M11', rank: '7', score: '6', inj: 1, evid: 2, eq: 3, grade: 'B (restraints)',
      name: 'Child restraints via Aboriginal services',
      short: 'Subsidised seats & trained fitters delivered through Aboriginal health services',
      actors: ['Health', 'Community'], chapters: ['5'],
      target: 'Car passengers aged 0–7 (336/yr nationally; First Nations 0–7: 76/yr, not rising)',
      effect: 'Sydney trial (689 children): optimal restraint 43% vs 31% (Keay 2012). Shoalhaven pilot (31% Aboriginal): OR 2.06 (1.09–3.90). Two-ACCHO pilot found acceptable; injury impact unmeasured.',
      status2026: 'Restraints required by law; funded community fitting through ACCHOs is limited.',
      gap: 'State & Health: fund fitting and subsidised seats through Aboriginal community-controlled health services.',
      cost: 'No Australian BCR found.',
      kpiFilter: 'M11'
    },
    {
      id: 'M6', rank: '8', score: '4', inj: 1, evid: 2, eq: 2, grade: 'B',
      name: 'Vehicle safety & faster fleet turnover',
      short: 'Fleet purchasing for AEB/lane keeping, dark/turning tests & e-bike standard',
      actors: ['Federal', 'State'], chapters: ['1', '3'],
      target: 'Pedestrians hit by car/van (2,368/yr); car–car collisions (10,427/yr)',
      effect: 'US police data: pedestrian AEB linked to 25–27% fewer pedestrian crashes, 29–30% fewer injury crashes — no effect in unlit dark, ≥80 km/h or turning (Cicchino 2022). RIS modelled 582 lives over 35 yrs, BCR 1.7–2.1.',
      status2026: 'ADR 98/01 (pedestrian AEB): 1 Aug 2024 new models, 1 Aug 2026 all new MA/MB/MC/NA (no retrofit). ADR 98/02 (bicycle AEB) & 107/00 (lane keeping) made 12 Mar 2026 (2028/2029). ACCC e-bike consultation Oct 2026.',
      gap: 'Federal & State fleet buyers: buy 5-star AEB vehicles now (mandates take 10–20 yrs to turnover); test dark/turning AEB & SUV front ends; adopt national e-bike standard.',
      cost: 'Mandate RIS BCR 1.7–2.1.',
      kpiFilter: 'M6'
    },
    {
      id: 'M5', rank: '9', score: '4', inj: 2, evid: 1, eq: 2, grade: 'D',
      name: 'Path hazard audits & upkeep',
      short: 'Fix broken surfaces, edges, bollards & pinch points with before/after evaluation',
      actors: ['Council'], chapters: ['2', '4'],
      target: 'Cyclists in path-hazard crashes (3,940/yr; 421 aged 65+)',
      effect: 'No injury effect measured (Grade D). ACT study: 11.8 crashes per 1,000 cyclists on shared paths vs 5.8 on bike lanes (De Rome 2014).',
      status2026: 'Non-collision falls are 44% of older-cyclist admissions and 70% of 2020’s cyclist surge, but systematic injury-evaluated path audits are missing.',
      gap: 'Council: audit busy shared paths and measure injuries before and after repairs.',
      cost: 'No unit cost or BCR found.',
      kpiFilter: 'M5'
    },
    {
      id: 'M8', rank: '10', score: '3', inj: 1, evid: 1, eq: 3, grade: 'C (licences) / D (injuries)',
      name: 'Community-controlled licensing & fine reform',
      short: 'Aboriginal-led licensing support + fine-default reform, evaluated for injuries',
      actors: ['State', 'Community'], chapters: ['5'],
      target: 'First Nations car occupants (1,016/yr) & ages 17–64 (1,463/yr, overlap)',
      effect: 'Driving Change (NSW, George Institute + 12 partners): supervised practice OR 2.4 (1.9–3.1) for gaining a licence, no comparison group. DriveSafe NT Remote & On the Right Track (SA) are government-run and raised licences. No study shows fewer crashes or injuries.',
      status2026: 'Cited NSW/NT/SA programmes are government-run or NGO-led; NSW fine disqualification reform did not change reoffending (BOCSAR).',
      gap: 'State & Community: fund Aboriginal community-controlled organisations to lead delivery with independent crash & hospital evaluation; adopt ALRC Rec 12-2 hardship/work-and-development orders.',
      cost: 'No cost data or BCR found.',
      kpiFilter: 'M8'
    },
    {
      id: 'M10', rank: '11', score: '2', inj: 1, evid: 1, eq: 2, grade: 'A (general falls) / D (cycling)',
      name: 'Falls prevention & older-rider support',
      short: 'Strength-and-balance classes for older riders; trial e-bike skills with evaluation',
      actors: ['Health', 'Community', 'Council'], chapters: ['2'],
      target: 'Cyclists 65+ in non-collision falls (308/yr, 0.8% of national admissions)',
      effect: 'Strength and balance exercise cuts falls in older people by 23% generally (rate ratio 0.77, 59 studies, Sherrington 2019); cycling falls are unstudied. Child bike training showed no injury benefit (Richmond 2014).',
      status2026: 'Existing falls programmes do not evaluate cycling falls; Qld e-bike rules (EN 15194 from Jul 2026; licence/medical exemption from Aug 2026) are verified.',
      gap: 'Health & Community: invite older riders to strength-and-balance classes and evaluate cycling falls; pilot e-bike guidance.',
      cost: 'No BCR found.',
      kpiFilter: 'M10'
    }
  ];

  /* ================================================================ BOARD S1 */
  function initS1(board, data) {
    if (!board) return;
    var panelA = board.querySelector('#s1-a'), panelB = board.querySelector('#s1-b');
    var hostA = panelA.querySelector('.panel-chart'), hostB = panelB.querySelector('.panel-chart');
    var titleA = panelA.querySelector('.panel-title'), subA = panelA.querySelector('.panel-sub');
    var chip = board.querySelector('.board-chip');

    var bur = {};
    data.sol_burden_summary.forEach(function (r) { bur[r.group] = r; });
    var scen = {};
    data.sol_scenarios.forEach(function (r) { scen[r.scenario + '|' + r.reach] = r; });
    var costMap = {};
    data.t2_scenarios_costs_averted.forEach(function (r) { costMap[r.scenario + '|' + r.reach] = r; });

    var ROWS = [
      { key: 'M1a', label: 'M1 Urban calming (Major Cities)', short: 'M1 Urban calming', burKey: 'M1a', scenKey: 'M1a', tag: '' },
      { key: 'M2sv', label: 'M2 Regional/remote single-veh.', short: 'M2 Rural single-veh.', burKey: 'M2_sv', scenKey: 'M2sv', tag: '' },
      { key: 'M5', label: 'M5 Cyclists, path hazards', short: 'M5 Cyclist path hazards', burKey: 'M5', scenKey: null, tag: 'no scenario' },
      { key: 'M2coll', label: 'M2 Regional/remote collisions', short: 'M2 Rural collisions', burKey: 'M2_coll', scenKey: 'M2coll', tag: '' },
      { key: 'M1b', label: 'M1/M7 All pedestrians', short: 'M1/M7 All pedestrians', burKey: 'M1b', scenKey: 'M1b', tag: '' },
      { key: 'M6a', label: 'M6 Pedestrians hit by car/van', short: 'M6 Pedestrians (car/van)', burKey: 'M6a', scenKey: 'M6a', hatch: true, tag: 'US effect' },
      { key: 'M4', label: 'M4 Cyclists hit by car/HV', short: 'M4 Cyclists (car/HV)', burKey: 'M4', scenKey: null, tag: 'no scenario' },
      { key: 'M7a', label: 'M7 Pedestrians 65+ (motor veh.)', short: 'M7 Pedestrians 65+', burKey: 'M7_65', scenKey: 'M7a', tag: '' },
      { key: 'M10', label: 'M10 Cyclists 65+, falls', short: 'M10 Cyclists 65+ falls', burKey: 'M10', scenKey: 'M10', hatch: true, tag: 'hypothetical' }
    ].map(function (d) {
      var b = bur[d.burKey];
      d.adm = num(b.adm_2017_19);
      d.bed = num(b.bed_days_all);
      d.deaths = num(b.deaths_per_year);
      return d;
    });

    var unionRows = [
      { label: 'Summed separately (overlap)', adm: 36807, pct: 36807 / NATIONAL_ADM * 100, cls: 'is-muted' },
      { label: 'Covered by 10 groups (unique)', adm: 27746, pct: 70.1, cls: 'is-fall' },
      { label: 'Outside all 10 groups (need E1)', adm: 11853, pct: 29.9, cls: 'is-rise' }
    ];

    var bus = Viz.bus({ reach: '0.25', metric: 'adm' });
    var ctl = board.querySelector('.explore-controls');
    ctl.innerHTML = '';
    var g1 = mk('div', 'ctl-group');
    g1.innerHTML = '<span class="ctl-label" id="s1-reach-lab">Scenario reach</span>' +
      '<div class="seg" role="group" aria-labelledby="s1-reach-lab">' +
      '<button type="button" data-value="0.25" aria-pressed="true">25% reach</button>' +
      '<button type="button" data-value="0.5" aria-pressed="false">50% reach</button></div>';
    var g2 = mk('div', 'ctl-group');
    g2.innerHTML = '<span class="ctl-label" id="s1-met-lab">Metric</span>' +
      '<div class="seg" role="group" aria-labelledby="s1-met-lab">' +
      '<button type="button" data-value="adm" aria-pressed="true">Admissions</button>' +
      '<button type="button" data-value="bed" aria-pressed="false">Bed days</button>' +
      '<button type="button" data-value="soc" aria-pressed="false">Social cost ($m)</button></div>';
    ctl.appendChild(g1); ctl.appendChild(g2);
    var seg1 = Viz.segmented(g1.querySelector('.seg'), { announce: false, onChange: function (v) { bus.set({ reach: v }, 'controls'); } });
    var seg2 = Viz.segmented(g2.querySelector('.seg'), { announce: false, onChange: function (v) { bus.set({ metric: v }, 'controls'); } });

    var legGroup = panelA.querySelector('.s1-leg-group');
    var legTick50 = panelA.querySelector('.s1-leg-tick50');
    function syncLegend() {
      var st = bus.get();
      if (legGroup) legGroup.hidden = st.metric === 'soc';
      if (legTick50) legTick50.hidden = st.reach === '0.5';
    }

    function s1Best(reach, metric) {
      var best = null;
      ROWS.forEach(function (d) {
        if (!d.scenKey) return;
        var sc = scen[d.scenKey + '|' + reach];
        var cs = costMap[d.scenKey + '|' + reach];
        if (!sc || !cs) return;
        var lo = metric === 'adm' ? num(sc.adm_averted_low) : metric === 'bed' ? num(sc.bed_days_averted_low) : num(cs['soc_low_$m']);
        var hi = metric === 'adm' ? num(sc.adm_averted_high) : metric === 'bed' ? num(sc.bed_days_averted_high) : num(cs['soc_high_$m']);
        if (!best || hi > best.hi) {
          best = { row: d, lo: lo, hi: hi, pctLo: num(sc.pct_of_national_adm_low), pctHi: num(sc.pct_of_national_adm_high) };
        }
      });
      if (!best) return null;
      var rng = metric === 'soc'
        ? '$' + Math.round(best.lo) + '–' + Math.round(best.hi) + 'm'
        : (Math.round(best.lo) === Math.round(best.hi) ? Viz.fmt.int(best.hi) : Viz.fmt.int(best.lo) + '–' + Viz.fmt.int(best.hi)) +
          (metric === 'adm' ? ' admissions (' + Viz.fmt.dp1(best.pctLo) + '–' + Viz.fmt.dp1(best.pctHi) + '% of national)' : ' bed days');
      return { row: best.row, range: rng };
    }

    function setChip() {
      var s = bus.get();
      var ml = s.metric === 'adm' ? 'admissions' : s.metric === 'bed' ? 'bed days' : 'social cost averted ($m, 2025 prices)';
      chip.textContent = 'Showing: ' + (s.reach === '0.25' ? '25%' : '50%') + ' reach · ' + ml;
    }

    function drawA(w) {
      var st = bus.get(), reach = st.reach, metric = st.metric, narrow = w < 480;
      var m = narrow ? { top: 24, right: 12, bottom: 32, left: 12 } : { top: 24, right: 134, bottom: 32, left: 206 };
      var rowH = narrow ? 48 : 38, h = m.top + ROWS.length * rowH + m.bottom;
      var iw = Math.max(100, w - m.left - m.right), ih = ROWS.length * rowH;

      var xmax = metric === 'adm' ? 5600 : metric === 'bed' ? 45000 : 290;
      var xs = d3.scaleLinear().domain([0, xmax]).range([0, iw]);
      var svg = Viz.svg(hostA, w, h, { hidden: true });
      var defs = svg.append('defs');
      var pat = defs.append('pattern').attr('id', 's1-hatch').attr('width', 6).attr('height', 6)
        .attr('patternUnits', 'userSpaceOnUse').attr('patternTransform', 'rotate(45)');
      pat.append('rect').attr('width', 6).attr('height', 6).attr('fill', 'var(--fall)').attr('fill-opacity', 0.22);
      pat.append('line').attr('x1', 0).attr('y1', 0).attr('x2', 0).attr('y2', 6)
        .attr('stroke', 'var(--fall)').attr('stroke-width', 2).attr('stroke-opacity', 0.85);

      var g = svg.append('g').attr('transform', 'translate(' + m.left + ',' + m.top + ')');
      var ticks = xs.ticks(iw < 240 ? 3 : 4);
      g.selectAll('line.p-grid').data(ticks).join('line').attr('class', function (d) { return d === 0 ? 'p-zero' : 'p-grid'; })
        .attr('x1', xs).attr('x2', xs).attr('y1', 0).attr('y2', ih);
      g.selectAll('text.p-sub-tick').data(ticks).join('text').attr('class', 'p-sub-tick')
        .attr('x', xs).attr('y', ih + 18).attr('text-anchor', 'middle')
        .text(function (d) {
          if (d === 0) return metric === 'soc' ? '$0' : '0';
          if (metric === 'soc') return '$' + d + 'm';
          return d >= 1000 ? (d / 1000) + 'k' : Viz.fmt.int(d);
        });

      if (metric === 'adm') {
        var twoPct = NATIONAL_ADM * 0.02;
        g.append('line').attr('class', 'p-ref-rise').attr('x1', xs(twoPct)).attr('x2', xs(twoPct)).attr('y1', -6).attr('y2', ih);
        g.append('text').attr('class', 'p-ref-lab is-rise').attr('x', xs(twoPct) + 4).attr('y', -9)
          .text('2% of national (~792/yr)');
      }

      var rows = g.selectAll('g.p-row').data(ROWS).join('g').attr('class', 'p-row')
        .attr('transform', function (d, i) { return 'translate(0,' + (i * rowH) + ')'; });
      rows.append('rect').attr('class', 'p-row-bg').attr('x', -m.left).attr('y', 1).attr('width', w).attr('height', rowH - 2);
      if (narrow) {
        rows.append('text').attr('class', 'p-cat').attr('x', 0).attr('y', 14).attr('text-anchor', 'start')
          .text(function (d) { return d.short || d.label; });
      } else {
        rows.append('text').attr('class', 'p-cat').attr('x', -8).attr('y', rowH / 2).attr('dy', '0.35em').attr('text-anchor', 'end')
          .text(function (d) { return d.label; });
      }

      rows.each(function (d) {
        var r = d3.select(this);
        var sc = d.scenKey ? scen[d.scenKey + '|' + reach] : null;
        var sc50 = d.scenKey ? scen[d.scenKey + '|0.5'] : null;
        var cs = d.scenKey ? costMap[d.scenKey + '|' + reach] : null;
        var cs50 = d.scenKey ? costMap[d.scenKey + '|0.5'] : null;
        var barTop = narrow ? 22 : 9, barH = narrow ? 16 : rowH - 18;
        var bgTop = narrow ? 20 : 6, bgH = narrow ? 20 : rowH - 12;

        if (metric !== 'soc') {
          var bgVal = metric === 'adm' ? d.adm : d.bed;
          r.append('rect').attr('class', 's1-range-bg').attr('x', 0).attr('y', bgTop).attr('height', bgH).attr('rx', 2)
            .attr('width', Math.max(2, xs(bgVal)));
        }

        if (sc) {
          var lo = metric === 'adm' ? num(sc.adm_averted_low) : metric === 'bed' ? num(sc.bed_days_averted_low) : num(cs['soc_low_$m']);
          var hi = metric === 'adm' ? num(sc.adm_averted_high) : metric === 'bed' ? num(sc.bed_days_averted_high) : num(cs['soc_high_$m']);
          var hi50 = metric === 'adm' ? num(sc50.adm_averted_high) : metric === 'bed' ? num(sc50.bed_days_averted_high) : num(cs50['soc_high_$m']);
          var barCls = 's1-range-fg' + (d.hatch ? ' is-hatch' : '');

          r.append('rect').attr('class', barCls).attr('x', 0).attr('y', barTop).attr('height', barH).attr('rx', 2)
            .attr('width', Math.max(2, xs(hi)));
          if (lo < hi - 0.5) {
            r.append('line').attr('stroke', 'var(--paper)').attr('stroke-width', 2)
              .attr('x1', xs(lo)).attr('x2', xs(lo)).attr('y1', barTop).attr('y2', barTop + barH);
          }
          if (reach === '0.25') {
            r.append('line').attr('class', 's1-tick50').attr('x1', xs(hi50)).attr('x2', xs(hi50))
              .attr('y1', narrow ? 19 : 5).attr('y2', narrow ? 40 : rowH - 5);
          }
          var txt;
          if (metric === 'adm') txt = Math.round(lo) === Math.round(hi) ? Viz.fmt.int(hi) : Viz.fmt.int(lo) + '–' + Viz.fmt.int(hi);
          else if (metric === 'bed') txt = Math.round(lo) === Math.round(hi) ? Viz.fmt.int(hi) : Viz.fmt.int(lo) + '–' + Viz.fmt.int(hi);
          else txt = '$' + Math.round(lo) + '–' + Math.round(hi) + 'm';
          if (d.tag) txt += ' (' + d.tag + ')';
          if (narrow) {
            r.append('text').attr('class', 'p-bar-val').attr('x', iw).attr('y', 14).attr('text-anchor', 'end').text(txt);
          } else {
            var anchorX = metric === 'soc' ? xs(Math.max(hi, reach === '0.25' ? hi50 : hi)) + 6 : xs(metric === 'adm' ? d.adm : d.bed) + 6;
            r.append('text').attr('class', 'p-bar-val').attr('x', anchorX).attr('y', rowH / 2).attr('dy', '0.35em').text(txt);
          }
        } else {
          if (narrow) {
            r.append('text').attr('class', 'p-sub-tick').attr('x', iw).attr('y', 14).attr('text-anchor', 'end').text('no scenario');
          } else {
            var gx = metric === 'soc' ? 6 : xs(metric === 'adm' ? d.adm : d.bed) + 6;
            r.append('text').attr('class', 'p-sub-tick').attr('x', gx).attr('y', rowH / 2).attr('dy', '0.35em').text('no scenario');
          }
        }
      });

      nameRows(rows, function (d) {
        var base = 'Group burden ' + Viz.fmt.int(d.adm) + ' admissions, ' + Viz.fmt.int(d.bed) + ' bed days/yr';
        if (!d.scenKey) return base + ', no admissions scenario';
        var sc = scen[d.scenKey + '|' + reach], cs = costMap[d.scenKey + '|' + reach];
        return base + ', at ' + (reach === '0.25' ? '25%' : '50%') + ' reach ' +
          Viz.fmt.int(num(sc.adm_averted_low)) + '–' + Viz.fmt.int(num(sc.adm_averted_high)) + ' admissions (' +
          Viz.fmt.dp1(num(sc.pct_of_national_adm_low)) + '–' + Viz.fmt.dp1(num(sc.pct_of_national_adm_high)) + '% of national), $' +
          Math.round(num(cs['soc_low_$m'])) + '–' + Math.round(num(cs['soc_high_$m'])) + 'm social cost averted';
      });
      Viz.tooltip.bind(rows, function (d) {
        var base = '<strong>' + d.label + '</strong><br>Group burden: ' + Viz.fmt.int(d.adm) + ' admissions · ' + Viz.fmt.int(d.bed) + ' bed days/yr';
        if (!d.scenKey) return base + '<br><em>No scenario (effect not measured for admissions)</em>';
        var sc = scen[d.scenKey + '|' + reach], cs = costMap[d.scenKey + '|' + reach];
        return base + '<br>At ' + (reach === '0.25' ? '25%' : '50%') + ' reach: ' +
          Viz.fmt.int(num(sc.adm_averted_low)) + '–' + Viz.fmt.int(num(sc.adm_averted_high)) + ' admissions (' +
          Viz.fmt.dp1(num(sc.pct_of_national_adm_low)) + '–' + Viz.fmt.dp1(num(sc.pct_of_national_adm_high)) + '% of national)<br>' +
          'Social cost averted (2025 $): $' + Math.round(num(cs['soc_low_$m'])) + '–' + Math.round(num(cs['soc_high_$m'])) + 'm' +
          (d.tag ? '<br><em>Note: ' + d.tag + '</em>' : '');
      });
      var reachTxt = reach === '0.25' ? '25%' : '50%';
      var best = s1Best(reach, metric);
      if (metric === 'soc') {
        hostA.setAttribute('aria-label',
          'Bar chart of annual social cost averted in 2025 dollars across modelled target groups at ' + reachTxt +
          ' reach.' + (best ? ' Largest single scenario: ' + best.row.short + ' (' + best.range + ').' : '') +
          ' M4 and M5 have no admissions scenario.');
      } else {
        hostA.setAttribute('aria-label',
          'Bar chart of nine target groups comparing typical-year ' + (metric === 'adm' ? 'hospital admissions' : 'bed days') +
          ' against scenario ranges averted at ' + reachTxt + ' reach.' +
          (best ? ' Largest single scenario: ' + best.row.short + ' (' + best.range + ').' : '') +
          ' M4 and M5 have no scenario.');
      }
    }

    function drawB(w) {
      var stacked = w < 480;
      var m = stacked ? { top: 14, right: 12, bottom: 32, left: 12 } : { top: 20, right: 112, bottom: 32, left: 196 };
      var rowH = stacked ? 50 : 54, h = m.top + unionRows.length * rowH + m.bottom;
      var iw = Math.max(100, w - m.left - m.right), ih = unionRows.length * rowH;
      var xs = d3.scaleLinear().domain([0, 41000]).range([0, iw]);
      var svg = Viz.svg(hostB, w, h, { hidden: true });
      var g = svg.append('g').attr('transform', 'translate(' + m.left + ',' + m.top + ')');
      [0, 10000, 20000, 30000, 39598].forEach(function (t) {
        g.append('line').attr('class', t === 0 ? 'p-zero' : 'p-grid').attr('x1', xs(t)).attr('x2', xs(t)).attr('y1', 0).attr('y2', ih);
        g.append('text').attr('class', 'p-sub-tick').attr('x', xs(t)).attr('y', ih + 18).attr('text-anchor', 'middle')
          .text(t === 39598 ? '39.6k' : t === 0 ? '0' : (t / 1000) + 'k');
      });
      var rows = g.selectAll('g.p-row').data(unionRows).join('g').attr('class', 'p-row')
        .attr('transform', function (d, i) { return 'translate(0,' + (i * rowH) + ')'; });
      rows.append('rect').attr('class', 'p-row-bg').attr('x', -m.left).attr('y', 2).attr('width', w).attr('height', rowH - 4);
      if (stacked) {
        rows.append('text').attr('class', 'p-cat').attr('x', 0).attr('y', 14).attr('text-anchor', 'start')
          .text(function (d) { return d.label; });
        rows.append('rect').attr('class', function (d) { return 'p-bar ' + d.cls; })
          .attr('x', 0).attr('y', 23).attr('height', 18).attr('rx', 2).attr('width', function (d) { return xs(d.adm); });
        rows.append('text').attr('class', 'p-bar-val').attr('x', iw).attr('y', 14).attr('text-anchor', 'end')
          .text(function (d) { return Viz.fmt.int(d.adm) + ' (' + Viz.fmt.dp1(d.pct) + '%)'; });
      } else {
        rows.append('text').attr('class', 'p-cat').attr('x', -8).attr('y', rowH / 2).attr('dy', '0.35em').attr('text-anchor', 'end')
          .text(function (d) { return d.label; });
        rows.append('rect').attr('class', function (d) { return 'p-bar ' + d.cls; })
          .attr('x', 0).attr('y', 11).attr('height', rowH - 22).attr('rx', 2).attr('width', function (d) { return xs(d.adm); });
        rows.append('text').attr('class', 'p-bar-val').attr('x', function (d) { return xs(d.adm) + 6; }).attr('y', rowH / 2).attr('dy', '0.35em')
          .text(function (d) { return Viz.fmt.int(d.adm) + ' (' + Viz.fmt.dp1(d.pct) + '%)'; });
      }
      nameRows(rows, function (d) {
        return Viz.fmt.int(d.adm) + ' admissions/yr (' + Viz.fmt.dp1(d.pct) + '% of 39,598)';
      });
      Viz.tooltip.bind(rows, function (d) {
        return '<strong>' + d.label + '</strong><br>' + Viz.fmt.int(d.adm) + ' admissions/yr (' + Viz.fmt.dp1(d.pct) + '% of 39,598)';
      });
    }

    var rA = Viz.responsive(hostA, drawA), rB = Viz.responsive(hostB, drawB);
    bus.on(function (st, changed) {
      if (changed.indexOf('reach') >= 0) seg1.set(st.reach, true);
      if (changed.indexOf('metric') >= 0) seg2.set(st.metric, true);
      titleA.textContent = st.metric === 'adm'
        ? 'Target-group admissions a year and scenario ranges averted (' + (st.reach === '0.25' ? '25%' : '50%') + ' reach)'
        : st.metric === 'bed'
        ? 'Target-group bed days a year and scenario ranges averted (' + (st.reach === '0.25' ? '25%' : '50%') + ' reach)'
        : 'Social cost averted a year at ' + (st.reach === '0.25' ? '25%' : '50%') + ' reach (2025 dollars)';
      subA.textContent = st.metric === 'soc'
        ? 'Coloured bar = low–high range averted ($m, 2025 prices)' + (st.reach === '0.25' ? ' · vertical tick = 50% reach upper bound' : '')
        : 'Grey bar = group total (2017–19) · coloured bar = averted range' + (st.reach === '0.25' ? ' · vertical tick = 50% reach upper bound' : '');
      syncLegend();
      rA.redraw(); Viz.flash(panelA); setChip();
      var reachTxt = st.reach === '0.25' ? '25%' : '50%';
      var metTxt = st.metric === 'adm' ? 'admissions averted' : st.metric === 'bed' ? 'bed days averted' : 'social cost averted';
      var best = s1Best(st.reach, st.metric);
      Viz.announce('Showing ' + reachTxt + ' reach for ' + metTxt + '.' + (best ? ' Largest single scenario: ' + best.row.short + ', ' + best.range + '.' : ''));
    });
    syncLegend();
    setChip();
    Viz.onThemeChange(function () { rA.redraw(); rB.redraw(); });
  }

  /* ================================================================ BOARD S2 */
  function initS2(board, data) {
    if (!board) return;
    var matrixHost = document.getElementById('s2-matrix');
    var dosEl = document.getElementById('s2-dossier');
    var dosTitle = document.getElementById('s2-dossier-title');
    var dosSub = document.getElementById('s2-dossier-sub');
    var chip = board.querySelector('.board-chip');
    if (dosTitle) dosTitle.setAttribute('tabindex', '-1');

    var indByMeasure = {};
    data.sol_indicators.forEach(function (r) {
      if (!indByMeasure[r.measure]) indByMeasure[r.measure] = [];
      indByMeasure[r.measure].push(r);
    });

    var bus = Viz.bus({ selected: 'M1', actor: 'all', chapter: 'all' });
    var ctl = board.querySelector('.explore-controls');
    ctl.innerHTML = '';
    var fActor = mk('div', 'ctl-field');
    fActor.innerHTML = '<label class="ctl-label" for="s2-actor">Who acts</label><select id="s2-actor">' +
      ['all', 'Federal', 'State', 'Council', 'Health', 'Community'].map(function (a) {
        return '<option value="' + a + '">' + (a === 'all' ? 'All levels' : a) + '</option>';
      }).join('') + '</select>';
    var fChap = mk('div', 'ctl-field');
    fChap.innerHTML = '<label class="ctl-label" for="s2-chap">Chapter</label><select id="s2-chap">' +
      ['all', '1', '2', '3', '4', '5'].map(function (c) {
        return '<option value="' + c + '">' + (c === 'all' ? 'All chapters' : 'Chapter ' + c) + '</option>';
      }).join('') + '</select>';
    ctl.appendChild(fActor); ctl.appendChild(fChap);
    var selA = fActor.querySelector('select'), selC = fChap.querySelector('select');
    selA.addEventListener('change', function () { bus.set({ actor: selA.value }, 'controls'); });
    selC.addEventListener('change', function () { bus.set({ chapter: selC.value }, 'controls'); });

    function dots(n) {
      if (n === '-') return '<span class="s2-dots" aria-label="Not scored">—</span>';
      var out = '<span class="s2-dots" aria-label="' + n + ' of 3">';
      for (var i = 1; i <= 3; i++) out += '<span class="s2-pip' + (i <= n ? ' is-on' : '') + '"></span>';
      return out + '</span>';
    }
    function matches(m, st) {
      var okA = st.actor === 'all' || m.actors.indexOf(st.actor) >= 0;
      var okC = st.chapter === 'all' || m.chapters.indexOf(st.chapter) >= 0;
      return okA && okC;
    }

    var matrixBtns = [];
    function buildMatrix() {
      var st = bus.get();
      var html = '<div class="s2-matrix-head" aria-hidden="true"><span>Rank</span><span>Measure</span><span>Inj.</span><span>Evid.</span><span>Eq.</span><span>Score</span></div>';
      html += '<ul class="s2-list">';
      MEASURES.forEach(function (m) {
        var on = m.id === st.selected, vis = matches(m, st);
        html += '<li class="s2-item"><button type="button" class="s2-btn' + (vis ? '' : ' is-dimmed') + '" data-id="' + m.id + '" aria-pressed="' + (on ? 'true' : 'false') + '">' +
          '<span class="s2-rank">' + m.rank + '</span>' +
          '<span class="s2-name">' + m.id + ' · ' + m.name + '<small>' + m.short + '</small></span>' +
          dots(m.inj) + dots(m.evid) + dots(m.eq) +
          '<span class="s2-score' + (m.id === 'E1' ? ' is-e1' : '') + '">' + m.score + '</span>' +
          '</button></li>';
      });
      html += '</ul>';
      matrixHost.innerHTML = html;
      matrixBtns = Array.prototype.slice.call(matrixHost.querySelectorAll('.s2-btn')).map(function (b) {
        var id = b.getAttribute('data-id');
        var m = MEASURES.filter(function (x) { return x.id === id; })[0];
        b.addEventListener('click', function () { bus.set({ selected: id }, 'matrix'); });
        return { btn: b, m: m };
      });
    }

    function updateMatrix() {
      var st = bus.get();
      matrixBtns.forEach(function (item) {
        var on = item.m.id === st.selected;
        var vis = matches(item.m, st);
        item.btn.setAttribute('aria-pressed', on ? 'true' : 'false');
        item.btn.classList.toggle('is-dimmed', !vis);
      });
    }

    function renderDossier() {
      var st = bus.get();
      var m = MEASURES.filter(function (x) { return x.id === st.selected; })[0] || MEASURES[0];
      var inds = indByMeasure[m.kpiFilter] || [];
      dosTitle.textContent = m.id + ': ' + m.name;
      dosSub.textContent = 'Rank ' + m.rank + ' · Score ' + m.score + ' · Who acts: ' + m.actors.join(', ');
      var kpiHtml = inds.map(function (r) {
        var b = num(r.baseline_2017_19), v21 = num(r.value_2021);
        var valStr = (b != null ? Viz.fmt.dp1(b) : '–') + ' (2017–19) → ' + (v21 != null ? Viz.fmt.dp1(v21) : 'incomplete') + ' (2021) ' + r.unit;
        return '<div class="dossier-kpi"><strong>KPI:</strong> ' + r.indicator + '<br><span>' + valStr + '</span>' +
          '<br><small style="color:var(--muted)">Missing: ' + r.data_we_lack + '</small></div>';
      }).join('');
      dosEl.innerHTML =
        '<div class="dossier-top">' +
          '<span class="dossier-badge ' + (m.id === 'E1' ? 'is-e1' : 'is-grade') + '">Grade ' + m.grade + '</span>' +
          '<span class="dossier-badge">Chapters: ' + m.chapters.join(', ') + '</span>' +
        '</div>' +
        '<dl class="dossier-dl">' +
          '<div><dt>Target group</dt><dd>' + m.target + '</dd></div>' +
          '<div><dt>Verified effect [V]</dt><dd>' + m.effect + '</dd></div>' +
          '<div><dt>Already in place (verified)</dt><dd>' + m.status2026 + '</dd></div>' +
          '<div><dt>Gap &amp; ask</dt><dd>' + m.gap + '</dd></div>' +
          '<div><dt>Cost &amp; return [V]</dt><dd>' + m.cost + '</dd></div>' +
        '</dl>' + kpiHtml;
    }

    function setChip() {
      var st = bus.get();
      var txt = 'Selected: ' + st.selected + ' · Filter: ' + (st.actor === 'all' ? 'all actors' : st.actor) + ', ' + (st.chapter === 'all' ? 'all chapters' : 'Ch ' + st.chapter);
      if (window.innerWidth < 980) {
        chip.innerHTML = txt + ' <a class="s2-jump-cue" href="#s2-b">Read dossier &darr;</a>';
      } else {
        chip.textContent = txt;
      }
    }

    bus.on(function (st, changed, source) {
      updateMatrix();
      var selChanged = changed.indexOf('selected') >= 0;
      var filtChanged = changed.indexOf('actor') >= 0 || changed.indexOf('chapter') >= 0;
      if (selChanged) {
        renderDossier();
        Viz.flash(board.querySelector('#s2-b'));
        if (source === 'matrix' && window.innerWidth < 980) {
          board.querySelector('#s2-b').scrollIntoView({ behavior: Viz.reducedMotion() ? 'auto' : 'smooth', block: 'nearest' });
        }
      }
      setChip();
      if (source !== 'jump') {
        var msgs = [];
        if (selChanged) {
          var m = MEASURES.filter(function (x) { return x.id === st.selected; })[0];
          if (m) {
            msgs.push('Selected ' + m.id + ': ' + m.name + '. Rank ' + m.rank + ', Score ' + m.score + ', Grade ' + m.grade + '.');
          }
        }
        if (filtChanged) {
          var count = MEASURES.filter(function (x) { return matches(x, st); }).length;
          var aLbl = st.actor === 'all' ? 'all levels' : st.actor;
          var cLbl = st.chapter === 'all' ? 'all chapters' : 'Chapter ' + st.chapter;
          msgs.push('Showing ' + count + ' of ' + MEASURES.length + ' measures matching ' + aLbl + ', ' + cLbl + '.');
        }
        if (msgs.length) Viz.announce(msgs.join(' '));
      }
    });

    /* Wire Safe System street pins and Top-3 spotlight cards to select & scroll to the measure */
    Array.prototype.forEach.call(document.querySelectorAll('[data-measure], [data-jump-measure]'), function (btn) {
      btn.addEventListener('click', function () {
        var id = btn.getAttribute('data-measure') || btn.getAttribute('data-jump-measure');
        if (!id) return;
        bus.set({ selected: id, actor: 'all', chapter: 'all' }, 'jump');
        selA.value = 'all';
        selC.value = 'all';
        /* scroll to the details panel at every width (it sits beside the matrix on wide screens, below it on phones) */
        var target = board.querySelector('#s2-b');
        if (target) target.scrollIntoView({ behavior: Viz.reducedMotion() ? 'auto' : 'smooth', block: 'start' });
        if (dosTitle) {
          try { dosTitle.focus({ preventScroll: true }); } catch (e) { dosTitle.focus(); }
        }
        var m = MEASURES.filter(function (x) { return x.id === id; })[0];
        if (m) Viz.announce('Jumped to ' + m.id + ': ' + m.name + '. Rank ' + m.rank + ', Score ' + m.score + ', Grade ' + m.grade + '.');
      });
    });

    buildMatrix(); updateMatrix(); renderDossier(); setChip();
  }

  /* ================================================================ BOARD S3 */
  function initS3(board, data) {
    if (!board) return;
    var panelA = board.querySelector('#s3-a'), hostA = panelA.querySelector('.panel-chart');
    var titleA = panelA.querySelector('.panel-title'), subA = panelA.querySelector('.panel-sub');
    var chip = board.querySelector('.board-chip');

    var bands = data.T4_projection_out.map(function (r) {
      return {
        label: (r.road_user === 'Pedal cyclist' ? 'Cyclists ' : 'Pedestrians ') + r.band,
        ru: r.road_user, band: r.band,
        base: num(r.avg_admissions_2019_21), p31: num(r.admissions_2031_const_rate),
        chg: num(r.change_pct), lo: null, hi: null
      };
    });
    var totals = [
      { label: 'Pedestrians 65+', base: 541, p31: 773, chg: 42.9, lo: 743, hi: 781 },
      { label: 'Cyclists 65+', base: 907.7, p31: 1219.9, chg: 34.4, lo: 1161, hi: 1234 },
      { label: 'Combined 65+', base: 1448.7, p31: 1992.8, chg: 37.6, lo: 1904, hi: 2015 }
    ];

    var bus = Viz.bus({ view: 'totals' });
    var ctl = board.querySelector('.explore-controls');
    ctl.innerHTML = '';
    var g1 = mk('div', 'ctl-group');
    g1.innerHTML = '<span class="ctl-label" id="s3-v-lab">Projection view</span>' +
      '<div class="seg" role="group" aria-labelledby="s3-v-lab">' +
      '<button type="button" data-value="totals" aria-pressed="true">65+ totals (with ABS range)</button>' +
      '<button type="button" data-value="bands" aria-pressed="false">By age band (65–74, 75+)</button></div>';
    ctl.appendChild(g1);
    var seg = Viz.segmented(g1.querySelector('.seg'), { announce: false, onChange: function (v) { bus.set({ view: v }, 'controls'); } });

    function setChip() {
      chip.textContent = 'Showing: ' + (bus.get().view === 'totals' ? '65+ totals (+37.5% combined by 2031)' : '65–74 (+26.1%) vs 75+ (+57.6%)');
    }

    var legS3 = mk('div', 's3-legend');
    legS3.setAttribute('aria-hidden', 'true');
    panelA.insertBefore(legS3, hostA);
    function syncLegendS3() {
      var view = bus.get().view;
      legS3.innerHTML =
        '<span class="s3-leg-item"><span class="s3-sw is-base"></span> 2019–21 avg</span>' +
        '<span class="s3-leg-item"><span class="s3-sw is-proj"></span> 2031 projection</span>' +
        (view === 'totals' ? '<span class="s3-leg-item"><span class="s3-sw is-range"></span> ABS low–high range</span>' : '');
    }

    function drawA(w) {
      var view = bus.get().view, rowsData = view === 'totals' ? totals : bands, narrow = w < 440;
      var m = narrow ? { top: 14, right: 12, bottom: 32, left: 12 } : { top: 18, right: 98, bottom: 32, left: 138 };
      var rowH = narrow ? 66 : (view === 'totals' ? 62 : 52), h = m.top + rowsData.length * rowH + m.bottom;
      var iw = Math.max(100, w - m.left - m.right), ih = rowsData.length * rowH;
      var xmax = view === 'totals' ? 2250 : 1000;
      var xs = d3.scaleLinear().domain([0, xmax]).range([0, iw]);
      var svg = Viz.svg(hostA, w, h, { hidden: true });
      var g = svg.append('g').attr('transform', 'translate(' + m.left + ',' + m.top + ')');
      var ticks = xs.ticks(4);
      g.selectAll('line.p-grid').data(ticks).join('line').attr('class', function (d) { return d === 0 ? 'p-zero' : 'p-grid'; })
        .attr('x1', xs).attr('x2', xs).attr('y1', 0).attr('y2', ih);
      g.selectAll('text.p-sub-tick').data(ticks).join('text').attr('class', 'p-sub-tick')
        .attr('x', xs).attr('y', ih + 18).attr('text-anchor', 'middle').text(function (d) { return Viz.fmt.int(d); });

      var rows = g.selectAll('g.p-row').data(rowsData).join('g').attr('class', 'p-row')
        .attr('transform', function (d, i) { return 'translate(0,' + (i * rowH) + ')'; });
      rows.append('rect').attr('class', 'p-row-bg').attr('x', -m.left).attr('y', 2).attr('width', w).attr('height', rowH - 4);
      if (narrow) {
        rows.append('text').attr('class', 'p-cat').attr('x', 0).attr('y', 14).attr('text-anchor', 'start')
          .text(function (d) { return d.label; });
        rows.append('rect').attr('class', 'p-bar').attr('x', 0).attr('y', 22).attr('height', 14).attr('rx', 2)
          .attr('width', function (d) { return xs(d.base); });
        rows.append('rect').attr('class', 'p-bar is-rise').attr('x', 0).attr('y', 39).attr('height', 14).attr('rx', 2)
          .attr('width', function (d) { return xs(d.p31); });
        rows.each(function (d) {
          var r = d3.select(this);
          r.append('text').attr('class', 'p-sub-tick').attr('x', iw).attr('y', 14).attr('text-anchor', 'end')
            .text(Viz.fmt.int(d.base) + ' → ' + Viz.fmt.int(d.p31) + ' (+' + Math.round(d.chg) + '%)');
          if (d.lo && d.hi) {
            r.append('line').attr('stroke', 'var(--ink)').attr('stroke-width', 2)
              .attr('x1', xs(d.lo)).attr('x2', xs(d.hi)).attr('y1', 46).attr('y2', 46);
          }
        });
      } else {
        rows.append('text').attr('class', 'p-cat').attr('x', -8).attr('y', rowH / 2).attr('dy', '0.35em').attr('text-anchor', 'end')
          .text(function (d) { return d.label; });
        rows.append('rect').attr('class', 'p-bar').attr('x', 0).attr('y', 8).attr('height', 15).attr('rx', 2)
          .attr('width', function (d) { return xs(d.base); });
        rows.append('rect').attr('class', 'p-bar is-rise').attr('x', 0).attr('y', 26).attr('height', 15).attr('rx', 2)
          .attr('width', function (d) { return xs(d.p31); });
        rows.each(function (d) {
          var r = d3.select(this);
          r.append('text').attr('class', 'p-sub-tick').attr('x', xs(d.base) + 5).attr('y', 16).attr('dy', '0.32em')
            .text(Viz.fmt.int(d.base) + ' (2019–21)');
          r.append('text').attr('class', 'p-bar-val').attr('x', xs(d.hi || d.p31) + 6).attr('y', 34).attr('dy', '0.32em')
            .text(Viz.fmt.int(d.p31) + ' (+' + Math.round(d.chg) + '%)');
          if (d.lo && d.hi) {
            r.append('line').attr('stroke', 'var(--ink)').attr('stroke-width', 2)
              .attr('x1', xs(d.lo)).attr('x2', xs(d.hi)).attr('y1', 33.5).attr('y2', 33.5);
          }
        });
      }
      nameRows(rows, function (d) {
        return '2019–21 average ' + Viz.fmt.int(d.base) + '/yr, 2031 at constant rates ' + Viz.fmt.int(d.p31) + '/yr (+' + Viz.fmt.dp1(d.chg) + '%)' +
          (d.lo ? ', ABS range ' + Viz.fmt.int(d.lo) + '–' + Viz.fmt.int(d.hi) : '');
      });
      Viz.tooltip.bind(rows, function (d) {
        return '<strong>' + d.label + '</strong><br>2019–21 average: ' + Viz.fmt.int(d.base) + '/yr<br>' +
          '2031 at constant rates: ' + Viz.fmt.int(d.p31) + '/yr (+' + Viz.fmt.dp1(d.chg) + '%)' +
          (d.lo ? '<br>ABS scenario range: ' + Viz.fmt.int(d.lo) + '–' + Viz.fmt.int(d.hi) : '');
      });
      if (view === 'totals') {
        hostA.setAttribute('aria-label',
          'Grouped bar chart comparing 2019–21 average admissions with 2031 constant-rate projections for ages 65 plus: ' +
          totals.map(function (d) {
            return d.label + ' from ' + Viz.fmt.int(d.base) + ' to ' + Viz.fmt.int(d.p31) +
              ' (+' + Viz.fmt.dp1(d.chg) + '%, ABS range ' + Viz.fmt.int(d.lo) + ' to ' + Viz.fmt.int(d.hi) + ')';
          }).join('; ') + '.');
      } else {
        hostA.setAttribute('aria-label',
          'Grouped bar chart comparing 2019–21 average admissions with 2031 constant-rate projections by age band: ' +
          bands.map(function (d) {
            return d.label + ' from ' + Viz.fmt.int(d.base) + ' to ' + Viz.fmt.int(d.p31) + ' (+' + Viz.fmt.dp1(d.chg) + '%)';
          }).join('; ') + '.');
      }
    }

    /* Verified post-2021 emerging risks mini-charts */
    var emEl = document.getElementById('s3-emerging');
    emEl.innerHTML =
      '<div class="emerging-card"><div class="emerging-top"><h4>E-bikes</h4><span class="emerging-stat is-rise">4.6&times; Vic ED (2021&ndash;25)</span></div>' +
      '<p>BITRE 2011&ndash;21 data have no e-bike code, and ACCC reports official injury reporting is incomplete. Since 2021, emergency cases rose sharply (C for risk, D for explaining 2011&ndash;21).</p>' +
      '<div class="emerging-mini" id="s3-ebike-mini"></div></div>' +
      '<div class="emerging-card"><div class="emerging-top"><h4>E-scooters</h4><span class="emerging-stat is-rise">4,694 Vic ED (2022&ndash;25)</span></div>' +
      '<p>Victoria recorded <strong>1,680</strong> emergency presentations in 2017&ndash;18 to 2022&ndash;23 (highest at ages 15&ndash;24; Monash Lens) and <strong>4,694</strong> in 2022&ndash;25, over a third admitted (UNSW summary).</p></div>' +
      '<div class="emerging-card"><div class="emerging-top"><h4>Vehicle size (SUVs)</h4><span class="emerging-stat">60.7% of 2025 new sales</span></div>' +
      '<p>SUVs were <strong>733,831</strong> of 1,209,808 new vehicles sold in 2025 (FCAI). Overseas odds of pedestrian death are <strong>1.44&times;</strong> higher (Robinson 2026); our 2011&ndash;19 data show no Australian trend.</p></div>';

    var miniHost = document.getElementById('s3-ebike-mini');
    if (miniHost) {
      miniHost.setAttribute('role', 'img');
      miniHost.setAttribute('aria-label',
        "Bar chart of post-2021 e-bike emergency cases: Victoria statewide ED presentations rose 4.6 times from 150 in 2021 to 693 in 2025; St Vincent's Sydney single trauma centre presentations rose from 45 in 2023 to 103 in 2024 and 200 in 2025.");
    }
    function drawMini(w) {
      var groups = [
        {
          heading: 'Victoria (statewide ED presentations)',
          rows: [
            { label: 'Vic ED 2021', val: 150, rise: false },
            { label: 'Vic ED 2025', val: 693, rise: true }
          ]
        },
        {
          heading: 'St Vincent’s Sydney (single trauma centre)',
          rows: [
            { label: '2023', val: 45, rise: false },
            { label: '2024', val: 103, rise: false },
            { label: '2025', val: 200, rise: true }
          ]
        }
      ];
      var m = { top: 6, right: 44, bottom: 6, left: w < 340 ? 84 : 96 };
      var rowH = 24, headH = 18, grpGap = 12;
      var h = m.top + headH + 2 * rowH + grpGap + headH + 3 * rowH + m.bottom;
      var iw = Math.max(80, w - m.left - m.right);
      var xs = d3.scaleLinear().domain([0, 750]).range([0, iw]);
      var svg = Viz.svg(miniHost, w, h, { hidden: true });
      var g = svg.append('g').attr('transform', 'translate(' + m.left + ',' + m.top + ')');
      var yCur = 0;
      groups.forEach(function (grp, gi) {
        if (gi > 0) {
          g.append('line').attr('class', 'p-grid').attr('x1', -m.left).attr('x2', iw + m.right)
            .attr('y1', yCur - grpGap / 2).attr('y2', yCur - grpGap / 2);
        }
        g.append('text').attr('class', 'p-ylab').attr('x', -m.left).attr('y', yCur + 11)
          .text(grp.heading);
        yCur += headH;
        grp.rows.forEach(function (d) {
          var r = g.append('g').attr('transform', 'translate(0,' + yCur + ')');
          r.append('text').attr('class', 'p-sub-tick').attr('x', -6).attr('y', rowH / 2).attr('dy', '0.35em').attr('text-anchor', 'end').text(d.label);
          r.append('rect').attr('class', 'p-bar ' + (d.rise ? 'is-rise' : 'is-fall'))
            .attr('x', 0).attr('y', 5).attr('height', rowH - 10).attr('rx', 2).attr('width', xs(d.val));
          r.append('text').attr('class', 'p-bar-val').attr('x', xs(d.val) + 5).attr('y', rowH / 2).attr('dy', '0.35em').text(d.val);
          yCur += rowH;
        });
        yCur += grpGap;
      });
    }

    var rA = Viz.responsive(hostA, drawA), rM = Viz.responsive(miniHost, drawMini);
    bus.on(function (st, changed) {
      if (changed.indexOf('view') >= 0) {
        seg.set(st.view, true);
        titleA.textContent = st.view === 'totals'
          ? 'If 2019–21 rates stay the same, 65+ pedestrian and cyclist admissions rise +37.5% by 2031'
          : 'Ages 75+ grow fastest (+57.6% population growth to 2031 vs +26.1% at 65–74)';
        subA.textContent = st.view === 'totals'
          ? '2019–21 average vs ABS 2022-base medium projection for 2031 (bars show ABS scenario range)'
          : '2019–21 average vs 2031 constant-rate projection by age band';
        syncLegendS3();
        rA.redraw(); Viz.flash(panelA); setChip();
        Viz.announce(st.view === 'totals'
          ? 'Showing 65+ totals: combined pedestrian and cyclist admissions projected to rise 37.5%, from 1,449 to 1,993 a year by 2031.'
          : 'Showing projections by age band: ages 75+ grow +57.6% by 2031 compared with +26.1% at ages 65 to 74.');
      }
    });
    syncLegendS3();
    setChip();
    Viz.onThemeChange(function () { rA.redraw(); rM.redraw(); });
  }

  /* ================================================================ S4: ROLE FILTER */
  function initS4() {
    var btns = Array.prototype.slice.call(document.querySelectorAll('.action-filters button'));
    var cards = Array.prototype.slice.call(document.querySelectorAll('#s4-actions .action-card'));
    btns.forEach(function (b) {
      b.addEventListener('click', function () {
        var role = b.getAttribute('data-role');
        btns.forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        var visibleCount = 0;
        cards.forEach(function (c) {
          var roles = (c.getAttribute('data-roles') || '').split(/\s+/);
          var hide = role !== 'all' && roles.indexOf(role) < 0;
          c.hidden = hide;
          if (!hide) visibleCount++;
        });
        var label = b.textContent.trim();
        Viz.announce(
          role === 'all'
            ? 'Showing all ' + visibleCount + ' personal actions.'
            : 'Showing ' + visibleCount + ' personal ' + (visibleCount === 1 ? 'action' : 'actions') + ' for ' + label + '.'
        );
      });
    });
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
  var FILES = ['sol_burden_summary', 'sol_scenarios', 'sol_indicators', 'sol_union', 't2_scenarios_costs_averted', 'T4_projection_out'];

  function boot() {
    loadResearch(FILES).then(function (data) {
      if (data.__errors.length) {
        var box = document.getElementById('load-error');
        if (box) {
          box.textContent = 'Some solutions data files could not be loaded (' + data.__errors.join(', ') + '). Serve over HTTP.';
          box.hidden = false;
        }
      }
      safeInit('s1', initS1, data, ['sol_burden_summary', 'sol_scenarios', 't2_scenarios_costs_averted']);
      safeInit('s2', initS2, data, ['sol_indicators']);
      safeInit('s3', initS3, data, ['T4_projection_out']);
      initS4();
      var solScope = document.getElementById('solutions-section') || document;
      Array.prototype.forEach.call(solScope.querySelectorAll('.panel-chart'), Viz.a11y.watch);
      document.documentElement.setAttribute('data-ready', 'true');
      console.info('[solutions] 3 chart boards + reader actions initialised');
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
