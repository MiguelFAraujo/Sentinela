# Sentinela architecture

Sentinela has two entry surfaces in `app/agente.py`: a FastAPI service and a
CLI. Both call the same orchestration flow: resolve a target, run the scanner,
and pass the resulting text to the local Ollama client.

## Boundaries

- `app/config.py` reads process configuration and resolves platform-specific
  executable candidates.
- `app/scanner.py` owns Nmap execution and local process correlation. This is a
  privileged, side-effectful boundary and must not run in ordinary unit tests.
- `app/llm.py` owns bounded HTTP calls to the configured Ollama endpoint.
- `app/agente.py` exposes the CLI/API and composes scanner plus analysis.
- Docker Compose and the installers are deployment adapters, not domain logic.

## State and mutations

The Python service has no persistent application database. Nmap reads network
state, `psutil` reads process state, and the Ollama call sends the collected
text to the configured endpoint. Install and uninstall scripts mutate user
directories, PATH configuration, containers, packages, and model storage;
they require separate integration validation.

## Current slice

The scanner previously selected a Windows-only Nmap path whenever it ran
outside Docker, contradicting the documented Linux/macOS local workflow.
`resolve_nmap_path` now keeps Unix systems on PATH lookup while retaining both
standard Windows installation locations and a PATH fallback. Offline tests
cover the selection without running Nmap or scanning a network.

## Non-goals

This slice does not run a scan, start Docker/Ollama, install dependencies,
change API behavior, or claim EDR equivalence. Consumer validation is limited
to configuration contracts until an authorized disposable host is available.
