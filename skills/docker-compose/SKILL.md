---
name: docker-compose
description: "Use when a change must run against the repo's own Compose project (service won't start, ports, volumes). Reuse `docker compose -p <project>`. Test selection -> layered-testing-executor."
license: Apache-2.0
metadata:
  author: coding-agent
  version: "2.4.9"
  category: infrastructure
  subcategory: cloud-ops
  vendor: universal
  lifecycle: active
  coding_agent: true
  tags:
  - docker
  - compose
  - dev
  - workflow
  - production
  - hardening
  - security
  audience: developer
  output_format: markdown
  modality: text
---

# Use the project's existing Compose workflow

## Reuse, don't recreate
1. **One Compose project per repo.** Everything the agent needs — dependencies, test runners, one-off tools — runs inside the repo's own `compose.yaml`/`docker-compose.yml` and project name. Never a loose `docker run`, never a second `-p <name>`, never a parallel compose file for the same stack, unless the repo already declares it as an override that the base file merges. Every example below names the project: `<project>` is the name the repo already declares (`name:` in its compose file, `COMPOSE_PROJECT_NAME` in its env, or its wrapper), and `-p` repeats it. Precedence is `-p`, then `COMPOSE_PROJECT_NAME`, then `name:`, then the project directory's base name (https://docs.docker.com/compose/how-tos/project-name/, read 2026-10-24), so a bare `docker compose` run where none of the first three is set can address a different project.
2. **Look before you create.** Run `docker compose -p <project> ps` (and `docker compose -p <project> ps -a` for stopped containers).
   - A running service is reused with `docker compose -p <project> exec <service> <cmd>`.
   - A stopped one is restarted alone with `docker compose -p <project> up -d --no-deps --no-recreate <service>`, which starts that existing container and none of its dependencies. `start <service>` and `up` without `--no-deps` also start what it depends on, in dependency order (https://github.com/docker/compose/blob/v5.6.1/pkg/compose/start.go, read 2026-11-05), so a one-shot dependency that already completed, such as a migrator, runs again: use them only to start that whole set on purpose.
   - After a start whose result is uncertain (a timeout, a non-zero exit), reconcile before retrying: compare every service's state and start time (`docker inspect -f '{{.State.StartedAt}}' <container>`) with what you recorded before. An unchanged container ID does not prove the container did not restart, and a graceful stop may exit non-zero by the service's own contract (143 after SIGTERM).
   - Only a missing service is started, with `docker compose -p <project> up -d --no-recreate <service>`: plain `up` stops and recreates an existing container whose configuration or image changed (https://docs.docker.com/reference/cli/docker/compose/up/, read 2026-10-24), and `--no-recreate` rules that out. Add `--build` only when the image inputs changed, and never `--force-recreate`.
   - Recreate only a service you own whose inputs (image, build context, config) changed, with `docker compose -p <project> up -d --build <service>`, keeping its volumes; never recreate or duplicate a service that is merely running, nor one another writer owns.
3. **One-offs:** use `docker compose -p <project> run --rm <service> <cmd>` in the SAME project, so nothing is left behind. For a long test step, give the command its own deadline (for example `timeout <s> pytest …`) shorter than any outer lock wall, so the container dies with it.
4. **A tool the stack lacks** becomes a service in the repo's compose (with a profile such as `profiles: [tools]` when it should not start by default), never an ad-hoc `docker run`.
5. **Cleanup:** stop and remove only what you created (`run --rm` does it for one-offs). Never `docker compose down -v` or `docker system prune` on a shared stack. Check `docker system df` before adding images or volumes.

If the repo's own stack cannot come up (daemon unreachable, a port or volume held by another owner), report the blocker with the command and its output: a second project, a loose `docker run`, `--force-recreate` or a prune is the workaround this skill rules out. Publish host ports on loopback (`127.0.0.1:<host>:<container>`) unless another machine must reach the stack, which is the owner's decision.

Read the canonical Compose files, wrappers, project identity, profiles, env-file order and runner. Files may live outside the root; absence of a root file does not prove no Compose workflow exists.

## Verify the code actually running
Check the image, mount or watch synchronization relevant to the test. A green run on an old copied source tree is not evidence for the new diff. Health checks demonstrate their readiness contract, not that a feature works. For configuration edits, validate the effective selected configuration without exposing secrets.
Honor machine resource admission and locks. Orphan removal is not taking the whole stack down, and none of this implies a Docker install, daemon change or global prune.

Start from `assets/docker-compose.base.yml` when the project has no stack yet. A setting outside the stack (env var, port, flag) keeps one versioned home with what, why and rollback recorded; when the failure is the Windows shell around Docker, use `windows-shell-interop`. On Windows, call `docker` and `docker compose` directly, never through `wsl` or `bash`.

## Reference files
Read `references/buildkit-multistage-cache.md` when hardening a Dockerfile with multi-stage builds and BuildKit cache mounts. Read `references/dev/DOCKER_COMPOSE_DEV_WINDOWS.md` when the dev loop runs on Docker Desktop for Windows. Read `references/production/COMPOSE_HARDENING_CHECKLIST.md` before shipping a production Compose stack. Read `references/freshness-sources.md` when a Compose, BuildKit or base-image fact in this skill needs a current primary source.
