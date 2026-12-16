/**
 * Cloudflare Pages Function Middleware
 *
 * 1. Denies direct HTTP access to non-site configuration, tooling, and
 *    documentation paths with a 404 + X-Robots-Tag: noindex response.
 * 2. Injects 'X-Robots-Tag: noindex' header when pages are requested via any
 *    '*.pages.dev' staging/preview domain, keeping 'realonlinetools.com' clean.
 */

const BLOCKED_PREFIXES = [
  '/package.json',
  '/package-lock.json',
  '/wrangler.toml',
  '/functions',
  '/.git',
  '/.gitignore',
  '/.gitattributes',
  '/.wrangler',
  '/_redirects',
  '/_headers',
  '/node_modules',
  '/scripts',
  '/tests',
  '/_backups',
  '/readme',
  '/readme.txt',
  '/agents.md',
  '/gemini.md',
  '/favicon.zip',
];

function decodePathname(pathname) {
  let decoded = pathname;
  for (let i = 0; i < 2; i++) {
    try {
      const next = decodeURIComponent(decoded);
      if (next === decoded) break;
      decoded = next;
    } catch {
      decoded = decoded.replace(/%([0-9a-fA-F]{2})/g, (_, hex) => {
        const code = parseInt(hex, 16);
        return code < 128 ? String.fromCharCode(code) : `%${hex}`;
      });
      break;
    }
  }
  return decoded;
}

function normalizePath(pathname) {
  const decoded = decodePathname(pathname).replace(/\\/g, '/').replace(/\/{2,}/g, '/');
  const parts = [];
  for (const segment of decoded.split('/')) {
    if (!segment || segment === '.') continue;
    if (segment === '..') {
      parts.pop();
    } else {
      parts.push(segment.toLowerCase());
    }
  }
  return '/' + parts.join('/');
}

function isBlockedPath(pathname) {
  const normalized = normalizePath(pathname);
  if (normalized.endsWith('.md')) {
    return true;
  }
  return BLOCKED_PREFIXES.some(
    (prefix) => normalized === prefix || normalized.startsWith(prefix + '/')
  );
}

export async function onRequest(context) {
  const { request, next } = context;
  const url = new URL(request.url);

  // Consolidate the www host onto the canonical apex domain (avoids a full
  // duplicate copy of the site being crawlable at www.realonlinetools.com).
  if (url.hostname === 'www.realonlinetools.com') {
    url.hostname = 'realonlinetools.com';
    return Response.redirect(url.toString(), 301);
  }

  if (isBlockedPath(url.pathname)) {
    return new Response('Not Found', {
      status: 404,
      headers: {
        'Content-Type': 'text/plain; charset=utf-8',
        'X-Robots-Tag': 'noindex',
      },
    });
  }

  const response = await next();

  // Check if the request is on any staging/preview *.pages.dev hostname
  if (url.hostname.endsWith('.pages.dev')) {
    // Clone the response to allow headers customization
    const newResponse = new Response(response.body, response);
    newResponse.headers.set('X-Robots-Tag', 'noindex');
    return newResponse;
  }

  // Serve production domain normally
  return response;
}
