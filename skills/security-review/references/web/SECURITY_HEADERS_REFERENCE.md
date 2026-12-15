<!-- FRESHNESS: Always verify against official docs. Links may change. Last structured: 2026-03 -->
# Security Headers Reference

Official references:
- https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers#security
- https://securityheaders.com/
- https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html

## Essential Security Headers

### Content-Security-Policy (CSP)
Controls which resources the browser is allowed to load.
```
Content-Security-Policy: default-src 'self'; script-src 'self' 'nonce-{random}'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'self' https://api.example.com; frame-ancestors 'none'; base-uri 'self'; form-action 'self'
```
- Use nonces or hashes for inline scripts; avoid `unsafe-inline` and `unsafe-eval`.
- Start with `Content-Security-Policy-Report-Only` to detect violations without breaking functionality.
- Set `frame-ancestors 'none'` to prevent clickjacking (replaces X-Frame-Options).

### Strict-Transport-Security (HSTS)
Forces HTTPS connections and prevents protocol downgrade attacks.
```
Strict-Transport-Security: max-age=31536000; includeSubDomains; preload
```
- Set `max-age` to at least 1 year (31536000 seconds) for production.
- Add `includeSubDomains` only after verifying that every covered subdomain serves HTTPS.
- Submit to the HSTS preload list only after verifying the preload requirements and ownership of all covered subdomains; removal can take time, so it is not a default.

### X-Content-Type-Options
Prevents MIME type sniffing attacks.
```
X-Content-Type-Options: nosniff
```
- Set this header by default on browser-facing responses, and keep declared MIME types accurate; verify downloads and other resources that depend on explicit content types.

### Referrer-Policy
Controls how much referrer information is shared with navigation targets.
```
Referrer-Policy: strict-origin-when-cross-origin
```
- `strict-origin-when-cross-origin`: sends origin on cross-origin, full URL on same-origin.
- `no-referrer`: maximum privacy but may break analytics.

### Permissions-Policy
Controls which browser features the page can use (replaces Feature-Policy).
```
Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=(), interest-cohort=()
```
- Disable features not used by the application.
- Use `()` (empty allowlist) to block a feature entirely.

### Cross-Origin Headers (CORP/COEP/COOP)
Isolation headers for cross-origin resource protection.
```
Cross-Origin-Resource-Policy: same-origin
Cross-Origin-Embedder-Policy: require-corp
Cross-Origin-Opener-Policy: same-origin
```
- `CORP: same-origin` prevents other sites from embedding your resources.
- `COEP: require-corp` enforces that all subresources opt in to being loaded.
- `COOP: same-origin` isolates your browsing context from cross-origin windows.
- These enable `SharedArrayBuffer` and high-resolution timers safely.

### X-Frame-Options (legacy, use CSP frame-ancestors)
```
X-Frame-Options: DENY
```
- Still useful for older browser compatibility; CSP `frame-ancestors` is the modern replacement.

## Cookie Security Attributes
```
Set-Cookie: session=abc123; Secure; HttpOnly; SameSite=Lax; Path=/; Max-Age=3600
```
- `Secure`: only sent over HTTPS.
- `HttpOnly`: inaccessible to JavaScript (XSS mitigation).
- `SameSite=Lax`: prevents CSRF for top-level navigations; use `Strict` for maximum protection.
- `Path=/`: scope appropriately; avoid overly broad paths.
- Set reasonable `Max-Age` or `Expires`; avoid indefinite sessions.

## Recommended Minimal Header Set
For most web applications, configure at minimum:
1. `Content-Security-Policy` (with nonces, no unsafe-inline)
2. `Strict-Transport-Security` (max-age=31536000; includeSubDomains)
3. `X-Content-Type-Options: nosniff`
4. `Referrer-Policy: strict-origin-when-cross-origin`
5. `Permissions-Policy` (disable unused features)
6. `X-Frame-Options: DENY` (plus CSP frame-ancestors)
7. Secure cookie attributes on all cookies

## Headers to Remove
- `Server` header (or set to a generic value).
- `X-Powered-By` header (reveals framework information).
- Any header that leaks technology stack details.

## Verification
- Use https://securityheaders.com/ to scan your deployed site.
- Use browser DevTools (Network tab) to inspect response headers.
- Integrate header checks into CI with tools like `helmet` (Node.js) or middleware-based verification.
