/**
 * Cloudflare Pages Function Middleware
 * 
 * Intercepts requests at Cloudflare's edge to inject an 'X-Robots-Tag: noindex'
 * header when pages are requested via the staging 'realonlinetools.pages.dev' domain.
 * This prevents search engines from indexing pages on pages.dev, while keeping
 * the primary production domain 'realonlinetools.com' clean and unaffected.
 */
export async function onRequest(context) {
  const { request, next } = context;
  const url = new URL(request.url);
  const response = await next();

  // Check if the request is on the staging pages.dev hostname
  if (url.hostname === 'realonlinetools.pages.dev') {
    // Clone the response to allow headers customization
    const newResponse = new Response(response.body, response);
    newResponse.headers.set('X-Robots-Tag', 'noindex');
    return newResponse;
  }

  // Serve production domain normally
  return response;
}
