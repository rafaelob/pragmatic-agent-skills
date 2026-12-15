<!-- FRESHNESS: Always verify against official docs. Links may change. Last structured: 2026-03 -->
# OWASP API Security Top 10 (2023)

Official reference: https://owasp.org/API-Security/editions/2023/en/0x11-t10/

## API1: Broken Object Level Authorization (BOLA)
The most prevalent API vulnerability. Attackers manipulate object IDs in requests to access other users' data.
- Enforce authorization checks on every endpoint that accesses objects by ID.
- Validate that the authenticated user owns or has permission to access the requested resource.
- Use unpredictable object IDs (UUIDs) rather than sequential integers (defense-in-depth, not sole control).
```
# Every data access must check ownership
GET /api/orders/{order_id}
-> verify: order.user_id == authenticated_user.id OR user.has_permission("orders:read:all")
```

## API2: Broken Authentication
Weak or missing authentication allowing attackers to impersonate users.
- Enforce authentication on all endpoints except explicitly public ones.
- Use established auth frameworks; avoid custom token/session implementations.
- Implement rate limiting on authentication endpoints.
- Invalidate tokens on logout, password change, and account lockout.

## API3: Broken Object Property Level Authorization (BOPLA)
API exposes or accepts object properties the user should not access (mass assignment, excessive data exposure).
- Explicitly define which fields are readable/writable per role.
- Use response DTOs/serializers that allowlist returned fields.
- Validate and allowlist accepted input fields; reject unexpected properties.
```
# Mass assignment prevention
ALLOWED_UPDATE_FIELDS = {"name", "email", "avatar_url"}
update_data = {k: v for k, v in request.json.items() if k in ALLOWED_UPDATE_FIELDS}
```

## API4: Unrestricted Resource Consumption
API does not limit resource usage, enabling DoS through expensive operations.
- Set rate limits per client, per endpoint, and per operation cost.
- Limit request payload size, pagination page size, and batch operation count.
- Set execution timeouts for expensive operations.
- Monitor and alert on anomalous resource consumption patterns.

## API5: Broken Function Level Authorization (BFLA)
Attackers access administrative or privileged functions by calling endpoints directly.
- Enforce role-based or attribute-based authorization on every endpoint.
- Separate admin and user API paths; apply distinct auth middleware.
- Deny by default; require explicit permission grants for privileged operations.

## API6: Unrestricted Access to Sensitive Business Flows
Automated abuse of legitimate business flows (scraping, scalping, spam).
- Identify sensitive business flows (checkout, registration, voting).
- Implement anti-automation controls: CAPTCHA, device fingerprinting, behavioral analysis.
- Rate limit business operations (e.g., max password resets per hour per account).

## API7: Server-Side Request Forgery (SSRF)
API fetches external resources based on user input without validation.
- Validate and allowlist target URLs/hosts for server-initiated requests.
- Block requests to internal/private IP ranges and cloud metadata endpoints.
- Disable HTTP redirects or re-validate after each redirect.
- Use network segmentation to limit what backend services can reach.

## API8: Security Misconfiguration
Missing hardening, permissive defaults, unnecessary features enabled.
- Disable unnecessary HTTP methods (TRACE, OPTIONS where not needed).
- Remove default credentials and sample data.
- Configure CORS restrictively: explicit origin allowlist, avoid wildcard with credentials.
- Disable verbose error messages in production; use error IDs for support.
- Keep all components patched and configurations reviewed.

## API9: Improper Inventory Management
Undocumented, deprecated, or shadow API endpoints remain accessible.
- Maintain an API inventory/registry; document all endpoints and their lifecycle status.
- Decommission deprecated API versions; set sunset headers and enforce end-of-life.
- Use API gateway routing to block access to retired endpoints.
- Scan for undocumented endpoints using API discovery tools.

## API10: Unsafe Consumption of APIs
Application trusts third-party API responses without validation.
- Validate and sanitize all data received from external APIs.
- Enforce TLS for all outbound API calls.
- Apply timeouts and circuit breakers for external API calls.
- Do not trust third-party data for authorization decisions without independent verification.

## Cross-Cutting: API Security Checklist
- [ ] Authentication enforced on all non-public endpoints
- [ ] Object-level authorization (BOLA) checked on every resource access
- [ ] Function-level authorization (BFLA) enforced on all privileged operations
- [ ] Rate limiting configured per client and per endpoint
- [ ] Request size and pagination limits enforced
- [ ] CORS configured with explicit origin allowlist
- [ ] API inventory maintained and deprecated versions decommissioned
- [ ] Input validation and output filtering on all endpoints
- [ ] Error responses do not leak internal details
- [ ] All API communication over TLS
