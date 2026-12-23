---
name: docker-compose
description: "Use when a change must run against the repo's own Compose project (service won't start, ports, volumes). Reuse `docker compose -p <project>`. Test selection -> layered-testing-executor."
license: Apache-2.0
metadata:
  author: coding-agent
  version: "2.4.10"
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

Read the canonical Compose files, wrappers, profiles, env-file order and runner first; they may live outside the root.

## Reuse, don't recreate
1. **One Compose project per repo.** Dependencies, test runners and one-off tools run inside the repo's own compose file and project name. Never a loose `docker run`, a second `-p <name>` or a parallel compose file, unless the repo already declares it as an override. `<project>` below is the name the repo declares (`name:`, `COMPOSE_PROJECT_NAME` or its wrapper). Always pass it: precedence is `-p`, `COMPOSE_PROJECT_NAME`, `name:`, then the directory's base name (https://docs.docker.com/compose/how-tos/project-name/), so a bare `docker compose` can address a different project.
2. **Look before you create:** `docker compose -p <project> ps -a`.

   | State | Command |
   |---|---|
   | Running | `docker compose -p <project> exec <service> <cmd>` |
   | Stopped | `docker compose -p <project> up -d --no-deps --no-recreate <service>` |
   | Missing | `docker compose -p <project> up -d --no-recreate <service>`, with `--build` only when the image inputs changed |
   | Yours, and its image, build context or config changed | `docker compose -p <project> up -d --build <service>`, keeping its volumes |
   | One-off | `docker compose -p <project> run --rm <service> <cmd>` |

   - `start <service>` and `up` without `--no-deps` also start its dependencies (https://github.com/docker/compose/blob/v5.6.1/pkg/compose/start.go), so a completed one-shot dependency, such as a migrator, runs again.
   - Plain `up` stops and recreates a container whose configuration or image changed (https://docs.docker.com/reference/cli/docker/compose/up/). Never `--force-recreate`, and never recreate a service another writer owns.
   - After a start whose result is uncertain (a timeout, a non-zero exit), reconcile before retrying: compare every service's state and start time (`docker inspect -f '{{.State.StartedAt}}' <container>`) with what you recorded before. An unchanged container ID does not prove it did not restart, and a graceful stop may exit non-zero by contract (143 after SIGTERM).
3. **A long test step** gets its own deadline (`timeout <s> pytest …`) shorter than any outer lock wall, so the container dies with it.
4. **A tool the stack lacks** becomes a service in the repo's compose, with `profiles: [tools]` when it should not start by default.
5. **Cleanup:** remove only what you created. Never `docker compose down -v` or `docker system prune` on a shared stack. Check `docker system df` before adding images or volumes.

If the stack cannot come up (daemon unreachable, a port or volume held by another owner), report the blocker with the command and its output; none of the forbidden forms above is a workaround. Publish host ports on loopback (`127.0.0.1:<host>:<container>`) unless another machine must reach the stack, which is the owner's decision.

## Verify the code actually running
Check that the image, mount or watch sync carries the diff: a green run on an old copied source tree is not evidence. A health check proves its readiness contract, not that a feature works. After a configuration edit, validate the effective selected configuration without exposing secrets.

## Reference files
- `assets/docker-compose.base.yml`: the starting point when the project has no stack yet.
- `references/buildkit-multistage-cache.md`: hardening a Dockerfile with multi-stage builds and BuildKit cache mounts.
- `references/dev/DOCKER_COMPOSE_DEV_WINDOWS.md`: the dev loop on Docker Desktop for Windows. Call `docker` directly there, never through `wsl` or `bash`; shell failures around it belong to `windows-shell-interop`.
- `references/production/COMPOSE_HARDENING_CHECKLIST.md`: before shipping a production Compose stack.
- `references/freshness-sources.md`: when a Compose, BuildKit or base-image fact needs a current primary source.
