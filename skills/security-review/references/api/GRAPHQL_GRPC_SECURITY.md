<!-- FRESHNESS: Always verify against official docs. Links may change. Last structured: 2026-03 -->
# GraphQL & gRPC Security

Official references:
- https://cheatsheetseries.owasp.org/cheatsheets/GraphQL_Cheat_Sheet.html
- https://grpc.io/docs/guides/auth/
- https://www.apollographql.com/docs/apollo-server/security/

## GraphQL Security

### Attack surface
GraphQL exposes a single endpoint with a flexible query language, creating unique risks:
- **Introspection abuse**: attackers discover the full schema and find sensitive fields/mutations.
- **Query depth/complexity attacks**: deeply nested or aliased queries cause DoS.
- **Batch attacks**: multiple operations in a single request bypass rate limiting.
- **Field suggestion abuse**: error messages reveal field names via suggestions.
- **Authorization bypass**: field-level authorization is often incomplete.

### Defenses

#### Disable introspection in production
```javascript
// Apollo Server example
const server = new ApolloServer({
  introspection: process.env.NODE_ENV !== 'production',
});
```
- Keep introspection enabled only in development/staging.
- If introspection is needed in production (e.g., for tooling), restrict by IP or authentication.

#### Query depth limiting
```javascript
// Using graphql-depth-limit
import depthLimit from 'graphql-depth-limit';
const server = new ApolloServer({
  validationRules: [depthLimit(10)],
});
```
- Set maximum depth based on your schema's legitimate deepest query (typically 5-15).

#### Query complexity analysis
```javascript
// Assign cost to fields based on their resolver expense
// e.g., scalar field = 1, list field = 10 * page_size, nested object = 5
// Reject queries exceeding a total complexity budget (e.g., 1000)
```
- Weight fields by resolver cost (database queries, external API calls).
- Set a maximum total complexity per request.

#### Batch query prevention
- Limit the number of operations per request (e.g., max 5).
- Apply rate limiting per operation, not just per HTTP request.
- Disable query batching if your application does not require it.

#### Field-level authorization
- Enforce authorization in resolvers, not just at the query root.
- Use directive-based authorization (`@auth(role: "admin")`) or resolver middleware.
- Ensure authorization applies to nested fields, not just top-level queries.

#### Persisted queries
- In production, allow only pre-registered (persisted) query hashes.
- Reject arbitrary queries from clients; clients send only query IDs.
- This eliminates injection and complexity attacks from novel queries.

## gRPC Security

### Attack surface
- **Unencrypted channels**: gRPC defaults to plaintext if TLS is not configured.
- **Missing authentication**: no built-in auth; must be configured via interceptors.
- **Resource exhaustion**: unbounded streams and missing deadlines cause DoS.
- **Reflection service exposure**: gRPC reflection reveals service definitions.

### Defenses

#### TLS configuration (mandatory)
```
# Server: always use TLS credentials, never insecure channels in production
# Configure mutual TLS (mTLS) for service-to-service communication
# Use certificate rotation with short-lived certificates where possible
```
- Never use `grpc.insecure_channel()` or `ServerCredentials.createInsecure()` in production.
- For service-to-service: use mTLS with certificates issued by an internal CA.

#### Interceptor-based authentication
```
# Implement auth as a server interceptor (middleware)
# Extract credentials from metadata (Authorization header or custom metadata)
# Validate JWT/token/certificate before reaching the handler
# Apply per-RPC authorization based on the authenticated identity
```
- Centralize auth logic in interceptors; do not duplicate in every handler.
- Use metadata for credential transport (equivalent to HTTP headers).

#### Deadline propagation
```
# Client: always set deadlines on calls
# Server: propagate deadlines to downstream calls
# This prevents cascading resource exhaustion
```
- Every gRPC call should have a deadline (timeout).
- Propagate deadlines when making downstream calls to prevent cascade failures.
- Monitor deadline exceeded errors; they may indicate DoS or performance issues.

#### Reflection service control
- Disable gRPC reflection in production or restrict to authenticated admin calls.
- Reflection exposes all service definitions, similar to GraphQL introspection.

#### Stream security
- Set maximum message sizes for both send and receive.
- Implement keepalive timeouts and max connection age.
- For streaming RPCs: limit stream duration and message count.

## Cross-Protocol Security Patterns
| Control | REST | GraphQL | gRPC |
|---------|------|---------|------|
| Auth enforcement | Middleware per route | Resolver middleware | Interceptors |
| Rate limiting | Per endpoint | Per operation + complexity | Per method + interceptor |
| Input validation | Schema (OpenAPI) | Schema + complexity | Protobuf schema |
| Schema exposure | OpenAPI (controlled) | Introspection (disable) | Reflection (disable) |
| TLS | Standard | Standard | Must configure explicitly |
| Payload limits | Request size | Query complexity | Message size |
