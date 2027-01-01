// Tracked links in Razi's sales emails: leagueboundconsulting.com/go?c=<contact>&n=<email #>&k=<campaign>&u=<where to>
// Records the click (or the open, with o=1), then sends the person on. If recording fails they still get there.
// LBC_TRACK_HOOK is set in Netlify, never here: this repo is public.
const GIF = Uint8Array.from(atob('R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7'), (c) => c.charCodeAt(0));
const HOME = 'https://leagueboundconsulting.com/';
const BOTS = /bot|crawl|spider|preview|scan|proofpoint|mimecast|barracuda|safelinks|headless|curl|wget|python/i;

// Only ever forwards to League Bound's own pages, so the link can't be used to disguise another site.
export function destination(raw) {
  try {
    const u = new URL(raw);
    const h = u.hostname;
    const ours = h === 'leagueboundconsulting.com' || h.endsWith('.leagueboundconsulting.com')
      || (h === 'calendly.com' && /^\/(leaguebound|d)\//.test(u.pathname))
      || h === 'flipbook.so' || h === 'theadmissionsedge.substack.com';
    return u.protocol === 'https:' && !u.username && !u.port && ours ? u : null;
  } catch { return null; }
}

export default async (req, context) => {
  const q = new URL(req.url).searchParams;
  const open = q.get('o') === '1';
  const to = open ? null : destination(q.get('u'));
  const c = q.get('c') || '', n = q.get('n') || '1', k = q.get('k') || 'hq';
  const hook = process.env.LBC_TRACK_HOOK;
  const real = req.method === 'GET' && !BOTS.test(req.headers.get('user-agent') || 'bot')
    && /^\d{5,20}$/.test(c) && /^\d{1,2}$/.test(n) && /^[a-z0-9-]{1,40}$/.test(k);
  if (hook && real && (open || to)) {
    const body = { c, n, k, t: open ? 'opened' : 'clicked', l: to ? (to.hostname + to.pathname).replace(/\/$/, '') : '' };
    context.waitUntil(fetch(hook, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body), signal: AbortSignal.timeout(5000) }).catch(() => {}));
  }
  // Netlify copies this link's own query onto an address that has none, which would leak the contact ID.
  if (to && !to.search) to.searchParams.set('via', 'email');
  const headers = { 'Cache-Control': 'no-store', 'X-Robots-Tag': 'noindex', 'Referrer-Policy': 'no-referrer' };
  if (open) return new Response(GIF, { headers: { ...headers, 'Content-Type': 'image/gif' } });
  return new Response(null, { status: 302, headers: { ...headers, Location: to ? to.href : HOME + '?via=email' } });
};

export const config = { path: '/go' };
