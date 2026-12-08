/* Booklet sign-up pages: HubSpot form (iframe embed) + routing to the right thank-you variant.
   Nothing personal goes in the URL: the segment is kept in sessionStorage for one hop. */
(function () {
  var KEY = 'lb_booklet_seg', SCHOOL = 'lb_booklet_school';
  var page = document.documentElement.getAttribute('data-booklet') || '';
  var THANKS = '/booklet-thank-you';

  // Segments: a = senior $6k+, b = senior $2-6k, c = strategy call, d = course (same rules as the HubSpot module).
  function seg(budget, year) {
    budget = String(budget || ''); var y = parseInt(String(year || '').replace(/[^0-9]/g, '').slice(0, 4), 10) || 0;
    var low = /under/i.test(budget), high = /\+/.test(budget);
    if (!budget) return '';
    if (low) return 'd';
    if (y && y <= 2027) return high ? 'a' : 'b';
    if (y >= 2031) return high ? 'c' : 'd';
    return 'c';
  }
  function store(b, g) { var s = seg(b, g); try { if (s) sessionStorage.setItem(KEY, s); sessionStorage.setItem(SCHOOL, page); } catch (e) {} return s; }
  function read(ev) {
    try {
      var f = window.HubSpotFormsV4 && HubSpotFormsV4.getFormFromEvent(ev);
      if (!f) return Promise.resolve('');
      return Promise.all([f.getFieldValue('0-1/lead_budget_range'), f.getFieldValue('0-1/high_school_graduation_year')])
        .then(function (v) { return store(v[0], v[1]); }, function () { return ''; });
    } catch (e) { return Promise.resolve(''); }
  }
  window.addEventListener('hs-form-event:on-interaction:navigate', read);
  window.addEventListener('hs-form-event:on-submission:success', function (ev) {
    var done = false, go = function () { if (!done) { done = true; location.href = THANKS; } };
    setTimeout(go, 2500);
    read(ev).then(go, go);
  });
})();
