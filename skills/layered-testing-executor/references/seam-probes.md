# Seam probes by stack

Merged here from the former `integration-wiring-verifier` skill. Treat three claims
separately: the capability is implemented, it is reachable from the accepted entry point in
the target environment, and it is available to users in production. A disabled rollout
can be intentional: report it as implementation-ready instead of claiming users can
already reach it, and never enable it without authorization. Code invoked only in tests
is not evidence of application wiring.

Read this file after identifying the stack. Every command here is read-only. Nothing in
this file mutates state; a probe that would mutate state, cost money, or touch production
does not run without explicit authorization for that probe.

Two conventions used throughout:

- `rg` is ripgrep. Any equivalent grep works; keep the test-exclusion globs.
- **Always exclude tests from a caller search.** A symbol whose only callers are tests is
  test-only: the wiring claim FAILs, and the exclusion is what makes that visible.

```bash
# The canonical caller search
rg -n "\bSymbolName\b" src/ --glob '!*.test.*' --glob '!*.spec.*' --glob '!tests/**' --glob '!__tests__/**'
```

## Seam 1 and 2: entry and transport

### HTTP routes

| Stack | Where registration lives | Probe |
|---|---|---|
| Express / Fastify / Koa | `app.use(...)`, `router.get(...)`, and the file that mounts the router | `rg -n "app\.(use\|get\|post\|put\|patch\|delete)\(" src/ --glob '!*.test.*'` then confirm the new router appears in the mount list |
| Next.js App Router | File-system routing: `app/**/route.ts`, `app/**/page.tsx` | `rg --files app/ \| rg "route\.(ts\|js)$\|page\.(tsx\|jsx)$"`; the file existing IS the registration, so verify the exported handler names (`GET`, `POST`) |
| FastAPI | `@app.<method>` / `@router.<method>` plus `app.include_router(...)` | `rg -n "include_router\|@(app\|router)\.(get\|post\|put\|patch\|delete)" -g '*.py'` |
| Django | `urlpatterns` in `urls.py`, including nested `include()` | `rg -n "urlpatterns\|path\(\|re_path\(" -g 'urls.py'` |
| Spring Boot | `@RestController` plus `@RequestMapping` / `@GetMapping` | `rg -n "@(Rest)?Controller\|@(Get\|Post\|Put\|Patch\|Delete)Mapping" -g '*.java'` |
| Rails | `config/routes.rb` | `rg -n "resources\|get \|post \|patch \|delete " config/routes.rb`, or `bin/rails routes` when the app boots |

Runtime confirmation, when a dev server is available and the endpoint is a read:

```bash
curl -s -o /dev/null -w '%{http_code}\n' http://localhost:PORT/api/path
```

A 404 on a route the diff added is an ORPHAN at seam 2: the handler exists and nothing
mounted it.

### CLI commands

Find the parser registration, not the function: `argparse` subparser, `click.group`,
`commander` `.command(...)`, `cobra` `AddCommand`, a `[project.scripts]` entry in
`pyproject.toml`, or a `bin` entry in `package.json`. Then confirm the command appears in
the tool's own help output:

```bash
<tool> --help
<tool> <subcommand> --help
```

A subcommand missing from `--help` is not reachable, whatever the source says.

### Scheduled jobs and webhooks

Look for the schedule table rather than the job body: cron entries, Kubernetes
`CronJob` manifests, Celery Beat schedules, `node-cron` registrations, GitHub Actions
`on.schedule`, cloud scheduler definitions in IaC. For an inbound webhook, find the route
plus the provider-side subscription; the route alone does not prove anything is sending.

## Seam 3: application and domain

The seam is the call, not the class. Search for callers with the exclusion globs above,
then read each hit and confirm it sits on a path that starts at seam 1 or 2.

Dependency injection hides callers behind a registration, so check the container:

| Container | Probe |
|---|---|
| NestJS | `rg -n "providers:\s*\[" -g '*.module.ts'` and confirm the provider is listed |
| Spring | `@Component`, `@Service`, `@Bean` on the class, plus the component-scan package |
| .NET | `services.Add(Scoped\|Singleton\|Transient)` in the startup or program file |
| Python (`punq`, `injector`, wired by hand) | the composition-root module; find where the concrete type is bound to the interface |

A class registered in a container but resolved by nobody is still an ORPHAN. Follow the
interface to its consumer.

## Seam 4: persistence and events

### Tables, columns, migrations

A migration that creates a table is not a table anyone reads. Two probes are needed:

```bash
# 1. The schema really has it (read-only)
psql "$DATABASE_URL" -c '\d table_name'          # PostgreSQL
sqlite3 db.sqlite '.schema table_name'           # SQLite
# 2. Something in the code reads or writes it, outside tests
rg -n "table_name" src/ --glob '!*.test.*' --glob '!migrations/**'
```

A new column with no reader and no writer outside the migration is an ORPHAN at seam 4:
the schema changed and no behavior depends on it.

### Queues and events

Find the subscription, not the handler:

| System | Probe |
|---|---|
| Kafka | consumer group subscription, topic name in config, `subscribe(` call |
| RabbitMQ / Celery | queue binding, `@task` registration plus the routing key, and the worker's queue list |
| SQS / SNS | the IaC that connects the queue to the consumer (lambda event source, subscription policy) |
| In-process event bus | the `on(`/`subscribe(` registration in the composition root |

A producer with no consumer, or a consumer subscribed to a topic nobody publishes to, is
a broken seam even though both sides compile.

## Seam 5: observable effect

The effect must be observable from outside the process that produced it. Acceptable
evidence, in decreasing order of strength:

1. A response body, rendered value, or file whose content reflects the new behavior
2. A downstream consumer that received the event or read the row
3. A log line or metric emitted specifically by the new path (name it; "the logs look
   fine" is not evidence)

Reading a value back through the same in-memory object that wrote it proves nothing.

## Feature flags

```bash
# 1. Find the lookup site
rg -n "flagName\|isEnabled\(\|getFlag\(\|featureFlags\[" src/ --glob '!*.test.*'
# 2. Find the default
rg -n "flagName" config/ .env.example 2>/dev/null
```

Record three facts for a flag-gated path: the flag name, its default value in the target
environment, and who or what can turn it on. Missing any of the three makes the reachability claim FAIL,
because nobody can state that the behavior is reachable.

## Environment variables and config keys

A new env var is wired when something reads it AND the deployment defines it. Check both:

```bash
rg -n "MY_VAR" src/ --glob '!*.test.*'
rg -n "MY_VAR" .env.example docker-compose*.y*ml k8s/ helm/ 2>/dev/null
```

A variable read by the code and absent from every deployment definition will be undefined
in production, which usually surfaces as a silent fallback rather than an error.

## Static-only fallback

When no environment is available to probe at runtime, the static chain is still a real
result: the symbol exists, a non-test caller exists, the registration exists, and the
chain terminates at a reachable entry point. Score that **NO_VERDICT**, not PASS, and write
the one command that would settle it once an environment exists. The distinction matters
because a static chain can be complete and still not run (a guard rejects every request, a
config value is absent, an upstream never calls).
