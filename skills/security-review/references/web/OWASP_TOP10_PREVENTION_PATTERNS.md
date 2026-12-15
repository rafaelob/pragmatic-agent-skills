<!-- FRESHNESS: Always verify against official docs. Links may change. Last structured: 2026-04 -->
# OWASP Top 10:2025 Prevention Patterns

Official reference: https://owasp.org/Top10/

## A01: Broken Access Control (includes SSRF)
- Deny by default; require explicit grants for every resource.
- Enforce server-side access control; never rely on client-side checks.
- Validate object-level authorization on every request (check resource ownership).
- Disable directory listing; remove metadata files from web roots.
- Log and alert on repeated access control failures.
- Validate and allowlist target URLs/IPs for server-initiated requests (SSRF prevention).
- Block requests to internal/private IP ranges (RFC 1918, link-local, loopback).
- Disable HTTP redirects for server-side requests or re-validate after redirect.
- Use network segmentation to limit what the application server can reach.
- For cloud environments: restrict access to metadata APIs (169.254.169.254).
```
# Pseudocode: object-level authz check
def get_resource(user, resource_id):
    resource = db.find(resource_id)
    if resource.owner_id != user.id and not user.has_role("admin"):
        raise ForbiddenError("Access denied")
    return resource

# SSRF prevention: allowlist approach
ALLOWED_HOSTS = {"api.example.com", "cdn.example.com"}
parsed = urlparse(target_url)
if parsed.hostname not in ALLOWED_HOSTS:
    raise SecurityError("Request to disallowed host")
```

## A02: Security Misconfiguration
- Harden all environments; remove default accounts, unused features, sample apps.
- Automate configuration with IaC; verify with security scanners.
- Disable detailed error messages in production; use generic error responses.
- Keep frameworks and libraries patched; enable auto-update where safe.
- Review cloud/container configs for overly permissive defaults.
- Enforce minimal HTTP methods per endpoint (disable TRACE, OPTIONS where not needed).

## A03: Software Supply Chain Failures
- Maintain a software bill of materials (SBOM) for all direct and transitive dependencies.
- Automate dependency scanning in CI (e.g., Dependabot, Snyk, Trivy, Grype).
- Pin dependency versions deterministically; use lockfiles with hash verification.
- Remove unused dependencies; they are attack surface with zero value.
- Monitor security advisories for all direct and transitive dependencies.
- Verify provenance of third-party packages (signatures, checksums, SLSA attestations).
- Audit CI/CD plugins, GitHub Actions, and build tools for supply chain compromise.
- Use private registries or proxy caches to control package sources.
- Review and restrict install scripts (postinstall, setup.py) in dependencies.
- Pin third-party GitHub Actions to full-length commit SHAs.

## A04: Cryptographic Failures
- Classify data by sensitivity; apply encryption requirements per classification.
- Enforce TLS 1.2+ for all transit; disable legacy protocols.
- Use authenticated encryption (AES-GCM, ChaCha20-Poly1305) for data at rest.
- Never use MD5/SHA1 for passwords; use bcrypt/scrypt/argon2 with appropriate cost factors.
- Manage keys via a KMS or secret manager; never hardcode keys.
- Disable caching on responses containing sensitive data (`Cache-Control: no-store`).

## A05: Injection (SQL, NoSQL, LDAP, OS, SSTI)
- Use parameterized queries or prepared statements for all database operations.
- Use ORM/ODM safely; avoid raw query construction with string concatenation.
- Validate and sanitize inputs using allowlists (not denylists) where possible.
- For OS commands: avoid shell execution; use library functions with argument arrays.
- For SSTI: use sandboxed/logic-less templates; never render user input as template code.
```
# Parameterized query (Python example)
cursor.execute("SELECT * FROM users WHERE email = %s", (user_email,))

# UNSAFE - never do this
cursor.execute(f"SELECT * FROM users WHERE email = '{user_email}'")
```

## A06: Insecure Design
- Use threat modeling during design (STRIDE, PASTA, or lightweight threat matrices).
- Apply secure design patterns: fail-safe defaults, complete mediation, least privilege.
- Define security requirements as acceptance criteria in user stories.
- Use abuse cases and misuse cases alongside functional requirements.
- Implement business logic rate limiting (e.g., max password reset requests per hour).

## A07: Authentication Failures
- Enforce strong password policies (length over complexity; check against breached lists).
- Implement multi-factor authentication (MFA) for sensitive operations.
- Use secure session management: random IDs, httpOnly/secure flags, expiration.
- Rate limit authentication endpoints; implement account lockout with backoff.
- Invalidate sessions on logout, password change, and privilege escalation.

## A08: Software and Data Integrity Failures
- Verify integrity of dependencies (checksums, signatures, lockfiles).
- Protect CI/CD pipelines: signed commits, branch protections, environment separation.
- Validate deserialized data; avoid accepting serialized objects from untrusted sources.
- Use Subresource Integrity (SRI) for external scripts and stylesheets.

## A09: Security Logging and Alerting Failures
- Log all authentication events, access control failures, and input validation failures.
- Use structured logging with correlation IDs; include who, what, when, where, outcome.
- Never log sensitive data (passwords, tokens, PII) in plain text.
- Forward logs to a centralized system with tamper-resistant storage.
- Define and test alerting rules for security-relevant events.
- Ensure alerts are actionable and routed to on-call personnel, not just dashboards.

## A10: Mishandling of Exceptional Conditions
- Handle all error paths explicitly; never silently swallow exceptions.
- Avoid leaking stack traces, internal paths, or debug info in error responses.
- Implement proper resource cleanup (connections, file handles, locks) in all error paths.
- Define and enforce timeouts for all external calls (HTTP, DB, queue, DNS).
- Use circuit breakers and bulkheads to prevent cascading failures from unhandled conditions.
- Validate assumptions about input ranges, null/empty values, and overflow conditions.
- Test error paths and boundary conditions, not just happy paths.
- Ensure exceptional conditions do not bypass security controls (fail closed, not open).

## Cross-Cutting Pattern: Input Validation
- Validate on the server side (client validation is UX, not security).
- Use allowlists over denylists; define what is valid, reject everything else.
- Validate type, length, range, and format; reject unexpected data early.
- Canonicalize inputs before validation (Unicode normalization, path canonicalization).
