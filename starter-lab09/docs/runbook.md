# Runbook - Study Assistant

## Environments
| Environment | Who uses it | Data | Where |
|---|---|---|---|
| development | developer | fake / seeded | laptop, `docker compose up` |
| staging | team and testers | realistic, not real | university VM or free platform |
| production | real students | real | faculty server |

The same image moves from staging to production; only `.env` changes.

## Build, release, run
1. **Build**: CI builds `study-assistant-api:<sha>` from a commit.
2. **Release**: give it a version tag (e.g. `0.9`) together with a configuration (`.env`).
3. **Run**: start containers from that exact release.

## Start (local, with Docker)
```
cp .env.example .env          # edit values; never commit .env
docker compose up --build     # UI http://localhost:8501, API http://localhost:8000/docs
docker compose logs -f api    # follow API logs
docker compose down           # stop (the database volume is kept)
```

## Start (without Docker)
```
pip install -r requirements.txt && pip install -e .
uvicorn assistant_api.main:create_app --factory       # terminal 1
streamlit run ui/app.py                               # terminal 2
```

## Deploy to a server (staging / production)
```
ssh student@staging.example.edu.vn
git clone git@github.com:csc10014-team04/CSC10014-Assistant-Core-Team04.git && cd CSC10014-Assistant-Core-Team04/starter-lab09
nano .env                     # create the real configuration on the server
docker compose up -d --build
docker compose ps
```
Update an existing server: `git pull && docker compose up -d --build`.

## Health
| Check | Command | Healthy |
|---|---|---|
| API alive | `curl localhost:8000/health` | `{"status":"ok"}` |
| API ready (from Lab 10) | `curl localhost:8000/ready` | HTTP 200 |
| Containers | `docker compose ps` | `api` is `healthy`, `ui` is `running` |

Check after every deploy. If a check fails, the release is bad: roll back.

## Common problems
| Symptom | Likely cause | Action |
|---|---|---|
| UI says backend not reachable | API container not healthy, or wrong `ASSISTANT_API_URL` | `docker compose ps`, `docker compose logs api` |
| every answer "I don't know" | knowledge base not in the image | check `data/kb/` is copied (`COPY data/ data/`) |
| 500 on `/v1/chat` | bad `.env` value | `docker compose logs api`; compare with `.env.example` |

## Release and rollback
1. Merge to `main` only when CI is green.
2. Tag the release: `git tag -a v0.9 -m "Lab 9 release" && git push origin v0.9`.
3. Build images with the tag: `docker build -t study-assistant-api:0.9 .`
4. **Rollback** (every release is an immutable image, so this takes seconds):
   ```
   API_TAG=0.8 docker compose up -d      # start the previous image tag
   curl localhost:8000/health            # confirm it is healthy
   ```
   Or `git revert` the bad commit and let CI rebuild. Keep `API_TAG` in `.env` in sync afterwards.

## Where can we deploy? (bonus)
| Target | Idea | Notes |
|---|---|---|
| university VM | ssh, `git pull`, `docker compose up -d` | ask the TA for access |
| PaaS | connect the GitHub repo; the platform builds the Dockerfile | check limits and sleep rules |
| container service | push the image to a registry; the service runs it | used in industry |

## Secrets
- `.env` on the machine that runs the service; GitHub **Actions secrets** for CI.
- Never in the image, the repository, logs or screenshots.

