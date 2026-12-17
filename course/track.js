/* Course page tracking (added Dec 16, 2026).
   - Microsoft Clarity: heatmaps, scroll depth, session recordings. Set CLARITY_ID below.
   - Meta pixel events: ViewContent on load, InitiateCheckout on the first "Get the bundle" click,
     CourseCTAClick (custom) on every click with where on the page it was, CheckoutViewed (custom)
     when the checkout embed scrolls into view.
   - Carries utm_* tags from the page URL into the Course Creator 360 checkout (iframe + fallback link),
     so orders can be tied to the email, site link or ad that sent them. */
(function () {
  var CLARITY_ID = 'zu94pkkann'; // e.g. 'abc123xyz' from clarity.microsoft.com > Settings > Setup
  var PRICE = 299;

  // Clarity
  if (CLARITY_ID) {
    (function (c, l, a, r, i, t, y) {
      c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
      t = l.createElement(r); t.async = 1; t.src = 'https://www.clarity.ms/tag/' + i;
      y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y);
    })(window, document, 'clarity', 'script', CLARITY_ID);
  }
  function clar() { try { if (window.clarity) window.clarity.apply(null, arguments); } catch (e) {} }
  function fb() { try { if (window.fbq) window.fbq.apply(null, arguments); } catch (e) {} }

  // UTMs: from this URL, else from earlier in this visit
  var keys = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term'];
  var utm = {};
  try {
    var q = new URLSearchParams(location.search);
    keys.forEach(function (k) { if (q.get(k)) utm[k] = q.get(k); });
    if (Object.keys(utm).length) sessionStorage.setItem('lbc_course_utm', JSON.stringify(utm));
    else utm = JSON.parse(sessionStorage.getItem('lbc_course_utm') || '{}');
  } catch (e) {}
  var src = utm.utm_source || 'direct';

  // Who clicked: emails can add &e=<base64url email> (same encoding as the open pixel). Each visit and the
  // first "Get the bundle" click become notes on that HubSpot contact via the sales email tracking Zap.
  var HOOK = 'https://hooks.zapier.com/hooks/catch/26892911/455iqdo/';
  var lead = '';
  try {
    var qe = new URLSearchParams(location.search).get('e');
    if (qe) {
      lead = qe; sessionStorage.setItem('lbc_course_lead', qe);
      var q2 = new URLSearchParams(location.search); q2.delete('e');
      var rest2 = q2.toString(); history.replaceState(null, '', location.pathname + (rest2 ? '?' + rest2 : '') + location.hash);
    } else { lead = sessionStorage.getItem('lbc_course_lead') || ''; }
  } catch (e) {}
  var campaignTag = utm.utm_campaign || 'course';
  function ping(n, t) {
    if (!lead) return;
    try { (new Image()).src = HOOK + '?e=' + encodeURIComponent(lead) + '&n=' + encodeURIComponent(n) + '&t=' + encodeURIComponent(t) + '&k=' + encodeURIComponent(campaignTag); } catch (e) {}
  }
  if (lead) {
    clar('set', 'lead', 'yes');
    try { var em = atob(lead.replace(/-/g, '+').replace(/_/g, '/')); clar('identify', em); } catch (e) {}
    try { if (!sessionStorage.getItem('lbc_course_visit_sent')) { sessionStorage.setItem('lbc_course_visit_sent', '1'); ping('course link clicked, course page', 'opened'); } } catch (e) { ping('course link clicked, course page', 'opened'); }
  }
  clar('set', 'source', src);
  if (utm.utm_campaign) clar('set', 'campaign', utm.utm_campaign);

  function withUtm(url) {
    if (!Object.keys(utm).length) return url;
    try {
      var u = new URL(url);
      keys.forEach(function (k) { if (utm[k] && !u.searchParams.get(k)) u.searchParams.set(k, utm[k]); });
      return u.toString();
    } catch (e) { return url; }
  }

  var isCourse = !/guarantee/.test(location.pathname);
  var content = { content_name: 'From Applicant to Accepted', content_category: 'course', value: PRICE, currency: 'USD', source: src };

  function ready(fn) { if (document.readyState !== 'loading') fn(); else document.addEventListener('DOMContentLoaded', fn); }

  ready(function () {
    if (isCourse) fb('track', 'ViewContent', content);

    // Pass UTMs into the checkout embed and the fallback link
    document.querySelectorAll('iframe[src*="learn.leagueboundconsulting.com"]').forEach(function (f) { f.src = withUtm(f.src); });
    document.querySelectorAll('a[href*="learn.leagueboundconsulting.com"]').forEach(function (a) { a.href = withUtm(a.href); });

    // Clicks on any "Get the bundle" button (some are added later by scripts, so delegate)
    var started = false;
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('[data-checkout]');
      if (!a) return;
      var sec = a.closest('section,header,footer,[id],.pers,.dflt');
      var where = (sec && (sec.id || sec.getAttribute('data-screen-label') || sec.className.split(' ')[0])) || 'page';
      if (a.closest('.dflt,.pers')) where = 'sticky-bar';
      if (a.classList.contains('fallback')) where = 'checkout-new-tab';
      if (a.hasAttribute('data-close')) where = 'walkthrough';
      fb('trackCustom', 'CourseCTAClick', { location: where, source: src });
      clar('event', 'cta_' + where);
      if (!started) { started = true; fb('track', 'InitiateCheckout', content); clar('event', 'initiate_checkout'); ping('Get the bundle clicked, checkout', 'opened'); }
    }, true);

    // Checkout embed actually seen
    var box = document.getElementById('checkout');
    if (box && 'IntersectionObserver' in window) {
      var seen = false;
      new IntersectionObserver(function (es, o) {
        es.forEach(function (en) {
          if (en.isIntersecting && !seen) { seen = true; fb('trackCustom', 'CheckoutViewed', { source: src }); clar('event', 'checkout_viewed'); o.disconnect(); }
        });
      }, { threshold: 0.4 }).observe(box);
    }
  });
})();
