<!-- FRESHNESS: Always verify against official docs. Links may change. Last structured: 2026-03 -->
# XSS, CSRF & Injection Defense Patterns

Official references:
- https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html
- https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html
- https://cheatsheetseries.owasp.org/cheatsheets/Injection_Prevention_Cheat_Sheet.html

## XSS Prevention

### Defense layers (apply all applicable)
1. **Output encoding**: encode output based on context (HTML, JS, URL, CSS).
2. **Content Security Policy**: restrict script sources; use nonces; block `unsafe-inline`.
3. **DOM sanitization**: sanitize HTML from untrusted sources before DOM insertion.
4. **Trusted Types**: enforce type-safe DOM operations in supported browsers.

### Context-aware output encoding
```
HTML body:    &lt; &gt; &amp; &quot; &#x27;  (HTML entity encode)
HTML attr:    Attribute-encode; always quote attribute values
JavaScript:   \xHH encode; never interpolate into script blocks
URL param:    Percent-encode (encodeURIComponent)
CSS value:    CSS hex-encode; avoid user input in CSS where possible
```

### CSP for XSS mitigation
```
Content-Security-Policy:
  script-src 'nonce-{server-generated}' 'strict-dynamic';
  object-src 'none';
  base-uri 'self';
```
- Generate a unique nonce per request; attach to every inline script tag.
- `strict-dynamic` allows nonce-trusted scripts to load additional scripts.
- `object-src 'none'` blocks Flash/Java plugin vectors.

### Trusted Types API
```javascript
// Enable via CSP header
// Content-Security-Policy: require-trusted-types-for 'script'

// Create a policy
const policy = trustedTypes.createPolicy('default', {
  createHTML: (input) => DOMPurify.sanitize(input),
  createScriptURL: (input) => {
    const url = new URL(input, location.origin);
    if (url.origin !== location.origin) throw new Error('Blocked');
    return url.toString();
  }
});
```
- Prevents raw strings from being assigned to dangerous DOM sinks.
- Use with a sanitizer library (DOMPurify) for HTML sanitization.

### DOM sanitization
- Use DOMPurify or the browser Sanitizer API for untrusted HTML.
- Never use `innerHTML`, `outerHTML`, or `document.write` with unsanitized input.
- Prefer `textContent` over `innerHTML` when rendering plain text.

## CSRF Prevention

### Defense strategies (use SameSite + one additional layer)
1. **SameSite cookies** (primary): `SameSite=Lax` or `Strict` on session cookies.
2. **Synchronizer token**: server-generated token embedded in forms, validated on submission.
3. **Double-submit cookie**: CSRF token in both cookie and request body/header; server compares.
4. **Custom request header**: require a custom header (e.g., `X-Requested-With`) on state-changing requests; browsers block cross-origin custom headers by default.

### Implementation pattern (synchronizer token)
```
# Server: generate and store token
csrf_token = generate_random_token()
session["csrf_token"] = csrf_token

# Template: embed in form
<input type="hidden" name="_csrf" value="{{ csrf_token }}">

# Server: validate on POST/PUT/DELETE
if request.form["_csrf"] != session["csrf_token"]:
    return 403, "CSRF validation failed"
```

### SameSite cookie configuration
```
Set-Cookie: session=val; SameSite=Lax; Secure; HttpOnly
```
- `Lax`: blocks cross-site POST but allows top-level GET navigations (suitable for most apps).
- `Strict`: blocks all cross-site requests (may break legitimate cross-site navigation flows).
- Always combine with at least one token-based method for defense-in-depth.

## SQL Injection Prevention

### Parameterized queries (mandatory)
```python
# Safe: parameterized
cursor.execute("SELECT * FROM users WHERE id = %s AND org = %s", (user_id, org_id))

# Safe: ORM
User.objects.filter(id=user_id, org=org_id)

# UNSAFE: string concatenation
cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")

# UNSAFE: ORM with raw SQL
User.objects.raw(f"SELECT * FROM users WHERE id = {user_id}")
```

### Additional SQL injection defenses
- Use stored procedures with parameterized inputs (not string-built SQL inside procedures).
- Apply least-privilege database permissions: app user should not have DDL or GRANT privileges.
- Validate input type and range before query construction (defense-in-depth, not primary defense).

## NoSQL Injection Prevention
```javascript
// UNSAFE: MongoDB operator injection
db.users.find({ username: req.body.username, password: req.body.password })
// Attacker sends: { "password": { "$ne": "" } }

// Safe: validate types explicitly
const username = String(req.body.username);
const password = String(req.body.password);
db.users.find({ username, password: hashPassword(password) })
```
- Always validate and cast input types before using in queries.
- Use ODM schema validation to reject unexpected types.

## OS Command Injection Prevention
```python
# UNSAFE: shell execution
os.system(f"convert {user_filename} output.png")

# Safe: use library functions with argument lists
subprocess.run(["convert", user_filename, "output.png"], shell=False, check=True)
```
- Never use `shell=True` with user-controlled input.
- Prefer library/API calls over shelling out.
- If shell execution is unavoidable, use strict allowlist validation on all inputs.

## SSTI (Server-Side Template Injection) Prevention
- Use logic-less or auto-escaping template engines.
- Never render user input as template code.
- Sandbox template execution environments where possible.
- Audit templates for dynamic template compilation from user input.
```python
# UNSAFE: Jinja2 with user-controlled template
template = Template(user_input)  # Attacker sends: {{ config.items() }}

# Safe: render user input as data, not template
template = Template("Hello, {{ name }}")
template.render(name=user_input)
```
