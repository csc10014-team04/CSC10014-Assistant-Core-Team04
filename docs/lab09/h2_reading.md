# Lab 9 Homework H2 — Reading (Docker, GitHub Actions, Twelve-Factor App)

- **Factor V (Build, release, run)**: Our project separates the build stage (CI building immutable Docker images tagged with `${{ github.sha }}`), the release stage (combining an image tag with environment-specific `.env` configuration), and the run stage (`docker compose up` starting the containers).
- **Factor X (Dev/prod parity)**: Running the exact same `Dockerfile` and `compose.yaml` locally in development and on staging/production servers ensures identical Python versions, dependencies, and runtime behavior across all environments.
