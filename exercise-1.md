# Exercise 1 — Organise and evolve an API

The Campus Room Booking API serves a mobile app, reception and digital signage. Add a second representation while those clients continue to receive the original response.

**Time** 40 minutes (25 guided/supported, 15 independent)  
**Work** Individual, with a peer check if available  
**Prerequisites** FastAPI routes, Pydantic models, HTTP status codes, pytest and Git branches  
**Starting point** The room lab starter on `main` in your own lab repository  
**Outcome** Both API versions work over the same room service, with tests and a migration note.

[Lab overview](README.md) · [Exercise 2](exercise-2.md)

## Learning outcomes

1. Explain what an existing consumer relies on and which changes could break it.
2. Compose versioned FastAPI routers and keep version-specific schemas near the HTTP interface.
3. Extend v2 and demonstrate that v1 still meets its contract.

## Before you start

### Key idea

An `APIRouter` groups operations. `include_router` registers them with the application or another router. The router prefix combines with the decorator path to form the URL. Tags group operations in Swagger UI. A Pydantic response model describes and validates the public JSON. For example, a bare decorator `@router.get("/items/{item_id}")` in a router with prefix `/api/v3` exposes `/api/v3/items/{item_id}`.

```mermaid
flowchart LR
    V1["v1 routes and schema"] --> S["Shared room service"]
    V2["v2 routes and schema"] --> S
    S --> R["Room repository"]
```

Each version translates one shared room record into its own JSON. The service talks to the repository. It has no dependency on either public schema.

### Check your starting environment

Open your own repository from the [lab overview](README.md). Start from the repository root with `app/` and `requirements.txt`. In a Codespace, use the existing environment. For local work, create and activate a virtual environment using Python 3.14 first.

```sh
python --version
# Local only
python -m venv .venv
# Activate on macOS/Linux
source .venv/bin/activate
# On PowerShell instead: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -q
git status -sb
```

**Initial checkpoint:** Expect Python 3.14, three passing starter tests and a clean `main` branch. These establish a working baseline before you move the routes. If imports fail, check `python --version`, the active environment and your current directory. See [Codespace help](README-codespace.md).

Create your working branch with `git switch -c week11-versioning`.

## Part 1 — Guided walkthrough (5 minutes)

1. Open `app/main.py`. Find the route module registration, its prefix and its tag. Predict the full URL for the decorator in `app/api/routes/rooms.py`.
2. Trace the route’s import of `app/api/schemas/room.py` and the call into `app/services/room_service.py`. Find the repository fixture for room 12 and the optional building.
3. Run `python -m uvicorn app.main:app --host 0.0.0.0 --port 8000` with the port kept private in Codespaces. Open `/docs` at the forwarded URL, or `http://localhost:8000/docs` locally.

### Checkpoint 1

Use Swagger UI to call `GET /api/v1/rooms/12`. Expect HTTP 200 and exactly:

```json
{"id":12,"room":"A204","capacity":30,"available":true}
```

Room 999 returns 404. Find the test that would fail if `room` changed to `room_number`.

## Part 2 — Guided application (8 minutes)

1. Move the existing route to `app/api/v1/routes/rooms.py` and the schema to `app/api/v1/schemas/room.py`. Add `__init__.py` to new Python packages. Update the route’s schema import.
2. Create `app/api/v1/router.py`. Instantiate an `APIRouter` with prefix `/api/v1` and a v1 tag, import the resource router and include it. Leave the decorator path `/rooms/{room_id}`.
3. Register the aggregator from `app/main.py` and remove the previous registration and obsolete modules. Add the prefix once.

### Checkpoint 2

Run `python -m pytest -q`. The three original tests still pass and the existing URL and JSON still work. If you get a 404, list paths in `/openapi.json` and compare the actual prefix with the expected one.

## Part 3 — Supported practice (12 minutes)

Create `app/api/v2/router.py`, `app/api/v2/routes/rooms.py` and `app/api/v2/schemas/room.py` with the relevant package markers. Keep the v2 prefix and tag at the aggregator. Use the same room lookup. Keep the representation change in the v2 route/schema and handle missing rooms as in v1.

| Request | Expected |
| --- | --- |
| `GET /api/v2/rooms/12` | `200` and `{"id":12,"room_number":"A204","capacity":30,"status":"available"}` |
| `GET /api/v2/rooms/13` | `200` with `status` set to `"unavailable"` |
| `GET /api/v2/rooms/999` | `404` |

### Checkpoint 3

Restart Uvicorn after changes. Try both versions in `/docs` and locate their different tags. Add a test in `tests/contract/test_v2_contract.py` using the supplied `client` fixture. Follow the v1 contract test pattern (request, status, JSON) and write assertions against the published v2 contract. Add an unavailable or missing-room test under `tests/integration/`.

## Part 4 — Partially independent task (required, 15 minutes)

Extend v2 to return `building`. Room 12 has `"A"` and room 13 has an unknown building. Decide how your API represents an unknown building (omitted or `null`), document it and test it. Keep v1’s exact keys. Consider clients that reject new response fields.

Mark the v1 GET operation deprecated and keep serving it. In `CHANGELOG.md` write a short consumer notice with affected URLs/fields, one mapping example, a hypothetical support period and retirement date, and a contact channel. Add or extend tests to cover the v2 building extension, v2 404, the v1 contract and OpenAPI deprecation.

## Finish and reflect

### Core completion checklist

- [ ] Existing v1 URL, exact response and tests still pass.
- [ ] v2 maps both availability states and shows the chosen building behaviour.
- [ ] OpenAPI lists both versions and marks v1 deprecated.
- [ ] One shared lookup and repository serve both versions. No old route or schema remains active.
- [ ] The changelog explains how to migrate. Commit and explain one decision to a peer or tutor.

Run `python -m pytest -q`. Save your passing versioned baseline for Exercise 2.

```sh
git add -A -- app tests CHANGELOG.md
git diff --staged
git commit -m "Add v2 while preserving the room API contract"
```

Review the diff before committing. Keep the commit SHA, test results and migration note for review. In two or three sentences, explain how you represented an unknown building and which test gives you confidence that the older clients can continue working.

## If you get stuck

### Progressive hints

1. Check the composed path before opening the response code.
2. Use the v1 response model and exact-response test as a pattern for a new, separate v2 model and test.
3. A `deprecated=True` decorator option affects OpenAPI. Check the `get` operation under the exact path.
4. The repository already exposes building. Decide where that internal field becomes public.

### Troubleshooting and recovery

A 422 on a URL with a placeholder usually indicates an invalid path value. A 404 for room 12 after a move often means the router was omitted or the prefix was repeated. A response validation error points to a mismatch between the returned data and the response model. Compare with the last passing commit before editing the tests. If time runs out, ask the tutor for the CI checkpoint after attempting the independent task.

## Optional extension

Write one test that checks both versions return the same capacity for the same room. Explain which part of the behaviour it protects.

## What comes next?

Use your working versioned project or the tutor-issued checkpoint in [Exercise 2](exercise-2.md).

> **AI use** Follow the [lab’s Copilot instructions](.github/copilot-instructions.md) and your module’s guidance. Use the tutor for explanations and troubleshooting. Design your changes and write the application implementation yourself. Keep credentials and personal data out of prompts.
