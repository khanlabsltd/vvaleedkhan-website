// GitHub sign-in for the /admin editor (Sveltia CMS).
// Handles /auth and /callback only; everything else is served from public/.
// Needs two secrets on this Worker: GITHUB_CLIENT_ID and GITHUB_CLIENT_SECRET.

const PROVIDER = 'github';

function html(body, extraHeaders = {}) {
  return new Response(body, {
    headers: { 'Content-Type': 'text/html;charset=UTF-8', ...extraHeaders },
  });
}

function popupPage(status, payload) {
  const msg = `authorization:${PROVIDER}:${status}:${JSON.stringify(payload)}`;
  return html(`<!doctype html><meta charset="utf-8"><body><script>
(function () {
  var msg = ${JSON.stringify(msg)};
  function receive(e) {
    window.opener.postMessage(msg, e.origin);
    window.removeEventListener('message', receive, false);
  }
  window.addEventListener('message', receive, false);
  window.opener.postMessage('authorizing:${PROVIDER}', '*');
})();
</script></body>`, {
    'Set-Cookie': 'csrf-token=; HttpOnly; Secure; Path=/; SameSite=Lax; Max-Age=0',
  });
}

async function handleAuth(request, env) {
  const url = new URL(request.url);
  if (url.searchParams.get('provider') !== PROVIDER) {
    return new Response('Unsupported provider', { status: 400 });
  }
  const token = crypto.randomUUID().replaceAll('-', '');
  const params = new URLSearchParams({
    client_id: env.GITHUB_CLIENT_ID,
    redirect_uri: `${url.origin}/callback`,
    scope: url.searchParams.get('scope') || 'repo,user',
    state: token,
  });
  return new Response(null, {
    status: 302,
    headers: {
      Location: `https://github.com/login/oauth/authorize?${params}`,
      'Set-Cookie': `csrf-token=${token}; HttpOnly; Secure; Path=/; SameSite=Lax; Max-Age=600`,
    },
  });
}

async function handleCallback(request, env) {
  const url = new URL(request.url);
  const code = url.searchParams.get('code');
  const state = url.searchParams.get('state');
  const cookie = request.headers.get('Cookie') || '';
  const csrf = (cookie.match(/(?:^|;\s*)csrf-token=([0-9a-f]+)/) || [])[1];
  if (!code || !state || !csrf || state !== csrf) {
    return popupPage('error', { error: 'Sign-in check failed. Please try again.' });
  }
  const res = await fetch('https://github.com/login/oauth/access_token', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Accept: 'application/json', 'User-Agent': 'vvaleedkhan-cms-auth' },
    body: JSON.stringify({
      client_id: env.GITHUB_CLIENT_ID,
      client_secret: env.GITHUB_CLIENT_SECRET,
      code,
    }),
  });
  const data = await res.json().catch(() => ({}));
  if (!data.access_token) {
    return popupPage('error', { error: data.error_description || data.error || 'GitHub did not return a token.' });
  }
  return popupPage('success', { token: data.access_token, provider: PROVIDER });
}

export default {
  async fetch(request, env) {
    const { pathname } = new URL(request.url);
    if (pathname === '/auth' || pathname === '/callback') {
      if (!env.GITHUB_CLIENT_ID || !env.GITHUB_CLIENT_SECRET) {
        return new Response('GitHub sign-in is not configured yet.', { status: 503 });
      }
      return pathname === '/auth' ? handleAuth(request, env) : handleCallback(request, env);
    }
    return env.ASSETS.fetch(request);
  },
};
