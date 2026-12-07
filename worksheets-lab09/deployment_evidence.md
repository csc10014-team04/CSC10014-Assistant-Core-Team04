# Lab 9 — deployment evidence

| Item | Evidence (link / screenshot / command output) |
|---|---|
| `docker compose up --build` works on a teammate's laptop | Yes: `docker compose up -d --build` builds both images and starts api + ui (run 2026-12-07) |
| `docker compose ps` shows api healthy | `starter-lab09-api-1 study-assistant-api:0.9 Up (healthy)` |
| UI answers a question inside containers | UI http://localhost:8501 returns 200; POST /v1/chat `{"message":"hi"}` answers inside the containers |
| CI green on the last PR | CI run #3 on branch lab09: test + docker jobs green (https://github.com/csc10014-team04/CSC10014-Assistant-Core-Team04/actions)<br>![CI green](images/ci-green.png) |
| image tags used for this release (e.g. 0.9) |  `study-assistant-api:0.9` (compose, local); rollback tested with `study-assistant-api:0.8`; CI builds `study-assistant-api:<sha>` and `study-assistant-ui:<sha>` |
| where the secrets live (not in the repo!) |  `.env` on the machine running the service (git-ignored, docker-ignored); GitHub Actions secrets for CI |
| (if deployed) public / staging URL | |
