# Lab 9 — deployment evidence

| Item | Evidence (link / screenshot / command output) |
|---|---|
| `docker compose up --build` works on a teammate's laptop | |
| `docker compose ps` shows api healthy | |
| UI answers a question inside containers | |
| CI green on the last PR | |
| image tags used for this release (e.g. 0.9) |  `study-assistant-api:0.9`, `study-assistant-ui:0.9` (CI also tags `<sha>`) |
| where the secrets live (not in the repo!) |  `.env` on the machine running the service (git-ignored, docker-ignored); GitHub Actions secrets for CI |
| (if deployed) public / staging URL | |
