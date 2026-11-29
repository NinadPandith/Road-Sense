# Contributing to RoadSense

Thanks for your interest. RoadSense is a final-year B.Tech project, so issues and suggestions are
very welcome; larger pull requests are best discussed in an issue first.

## Before you start

The specs in [`docs/`](docs) are the source of truth: requirements in the PRD, screens in the app
flow, tables and API shapes in the backend schema, and every word of UI text in the content
guidelines. Where they disagree: Backend Schema > Tech Stack > App Flow > PRD.

## Set up

See [Run it locally](README.md#run-it-locally). With Docker it's one command.

## Making a change

1. Branch from the default branch.
2. One task per commit, message `<ID>: <what>` using an ID from
   [`docs/implementation-plan.md`](docs/implementation-plan.md), e.g. `B6: merge reports within 5 m`.
3. Backend: type hints everywhere, Pydantic models for every request and response, errors in the
   shared `{"error": {"code", "message"}}` shape, and pytest tests for every service.
4. Frontend: all UI text goes in `frontend/src/locales/en.json`; sentence case, British spelling,
   no exclamation marks except "Thanks!". Every icon button needs an `aria-label`.
5. Weights, thresholds and radii come from the `settings_versions` table, never hard-coded.
6. Run the checks before opening a pull request:

```bash
cd backend && uv run pytest && uv run ruff check . && uv run ruff format --check .
```

```bash
cd frontend && pnpm lint && pnpm test && pnpm build
```

## Never commit secrets

Configuration comes from environment variables (see `.env.example`). Deployment keys live only in
the GitHub `production` environment.
