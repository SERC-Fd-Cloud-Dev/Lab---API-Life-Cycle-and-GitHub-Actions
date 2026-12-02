# Exercise 2 — Catch and fix an API regression with GitHub Actions

A change to the Campus Room Booking API can break an existing client even when its request still returns HTTP 200. Set up an automated check that catches a change to the v1 response before it reaches `main`.

**Time** 40 minutes  
**Work** Individual  
**Prerequisites** Git branches and commits, pytest, and a working versioned room API  
**Starting point** Your committed Exercise 1 work or the tutor’s versioned checkpoint  
**Outcome** One pull request with a CI workflow and evidence of a failing contract test and its fix

[Lab overview](README.md) · [Exercise 1](exercise-1.md)

## Learning outcomes

1. Explain how a pull request starts a workflow and how GitHub reports the result.
2. Configure a GitHub Actions job that installs Python dependencies and runs the room API tests.
3. Use a failed test to diagnose and fix a change to the v1 contract.

## Before you start

### Key idea

**Continuous integration (CI)** means integrating changes frequently and running repeatable checks as you do. Here, the check reruns the tests every time someone opens or updates your pull request. GitHub Actions runs the checks in a fresh environment, so your workflow must supply the same Python version, project files and dependencies that your tests need locally.

```mermaid
flowchart TD
    E["Pull request opened or updated"] --> W["GitHub starts a workflow run"]
    W --> J["Runner executes the job steps"]
    J --> T["pytest checks the API contract"]
    T --> C["Pull request shows the check result"]
```

A **workflow** is the YAML recipe stored under `.github/workflows/`. An **event** starts one **run** of the recipe. Each **job** runs on a **runner**, a machine that executes the job’s **steps** in order. In this exercise, a single Ubuntu runner fetches the project files, sets up Python, installs dependencies and runs tests. The job reports a result on the pull request.

### Check your starting environment

Open the root of your own lab repository. Use the same Python 3.14 environment as in [Exercise 1](exercise-1.md). If you have the tutor checkpoint, open its project root and install `requirements.txt` there. If you are catching up without it, use the versioned baseline from Exercise 1’s Checkpoint 3 and return to its independent task afterwards.

```sh
python --version
git status -sb
git remote -v
python -m pytest -q
```

**Initial checkpoint:** Your tests pass. `tests/contract/test_v1_contract.py` contains the exact v1 JSON assertion. Your versioned work is committed, and `origin` points to a lab repository you can push to. If you work in a fork and its **Actions** tab offers to enable workflows, follow the prompt if permitted. Use [Codespace help](README-codespace.md) for environment issues.

## Part 1 — Read the workflow (8 minutes)

Read the YAML below before creating the file. Predict what would fail if the install step ran before checkout. Identify where the Python version and the job timeout are set.

```yaml
name: Room API CI
on: pull_request

permissions:
  contents: read

jobs:
  checks:
    name: Room API checks
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Check out the repository
        uses: actions/checkout@v6
        with:
          persist-credentials: false
      - name: Set up Python
        uses: actions/setup-python@v6
        with:
          python-version: '3.14'
      - name: Install dependencies
        run: python -m pip install -r requirements.txt
```

| YAML | What it does |
| --- | --- |
| `on: pull_request` | Runs when the PR opens, reopens or receives new commits. Pushing a branch before you open a PR leaves this workflow waiting for the PR event. |
| `permissions` | Gives the job’s automatic token read access to repository contents. This job needs to read files and run tests. |
| `jobs`, `checks`, `runs-on` | Defines a job with the internal ID `checks` and assigns it an Ubuntu runner. The job’s visible name is **Room API checks**. |
| `uses` and `with` | Run a reusable action and pass its inputs. `@v6` selects a major version of the action. Checkout makes the files available and `persist-credentials: false` keeps checkout from leaving Git credentials for later steps. Setup Python puts version 3.14 on the job’s command path. |
| `run` | Sends a command to the runner’s shell. The install command reads the same `requirements.txt` you used locally. A command that exits with a nonzero status usually fails the step and stops later steps. |

YAML uses spaces for indentation. Each step starts with `-`. Properties such as `uses` and `run` belong to that step, and inputs are indented under `with`.

### Checkpoint 1

The install step needs the checked-out `requirements.txt`. The job currently installs dependencies, so it could turn green while running zero tests. Decide where the pytest command belongs and why.

## Part 2 — Add the test step and open a pull request (12 minutes)

1. Create your working branch with `git switch -c week11-ci`.
2. Create `.github/workflows/ci.yml` and add the YAML from Part 1. Append a step named `Run tests`. Use `run` with the same `python -m pytest -q` command you ran locally. Align its `-` with the preceding step’s `-`.
3. Commit and push the workflow.

   ```sh
   git add .github/workflows/ci.yml
   git commit -m "Run room API tests in CI"
   git push -u origin week11-ci
   ```

4. On GitHub, open a pull request from `week11-ci` into `main` **in your own lab repository**. If you are working in a fork, select your fork as the base repository. Leave the pull request open for the rest of the exercise.
5. Open the PR’s **Checks** tab or follow the job’s **Details** link. Expand **Run tests** and compare the test count with your local result. Save the run URL. GitHub can test a temporary merge revision for a PR, so record the commit shown on the run as well as your branch commit if it differs.

### Checkpoint 2

Look for a passing **Room API checks** result and test output under **Run tests**. A green setup step only confirms that setup worked. If the job stays queued, use the [local route](#troubleshooting-and-recovery) while it waits.

## Part 3 — Diagnose a failing contract test (12 minutes)

1. On `week11-ci`, change the v1 public response key `room` to `room_number`. Change both the v1 schema in `app/api/v1/schemas/room.py` and the response construction in `app/api/v1/routes/rooms.py`. Keep the same lookup and leave the tests and v2 alone. Predict the output of the exact v1 JSON assertion.
2. Run `python -m pytest -q` locally. The endpoint still responds, but `test_room_12_keeps_the_client_contract` should fail. Review the two file changes, commit them and push to `week11-ci`.
3. In the same PR, open the new red run. Expand **Run tests** and find the first failing assertion. Record the run link and revision. Decide whether the failure came from the environment, installation or the change in public JSON.

### Checkpoint 3

The expected JSON contains `room` and the actual JSON contains `room_number`. If the endpoint returns a validation error, check that the schema and the route use the same field name. If the test still passes, confirm which revision and endpoint it exercised.

## Part 4 — Restore the contract and explain the result (8 minutes)

Use the assertion to decide what to restore in the v1 implementation. Preserve the original test, the URL and v2. Verify the full suite locally, commit your fix and push to the same branch. Find the new run on the PR and compare its result with the red revision.

A reported check gives reviewers evidence about a revision. It becomes a merge requirement when a branch protection rule or ruleset requires that check. A green check means the configured steps passed. Explain one behaviour the exact-response assertion checks and one behaviour it leaves untested. Leave `main` unchanged for this exercise.

## Finish and reflect

### Core completion checklist

- [ ] The workflow runs the room tests on Python 3.14 when the PR opens or updates.
- [ ] I can point to the failing v1 assertion and explain what a client would see.
- [ ] The unchanged tests pass after my fix, and I can explain the result shown on the pull request.
- [ ] I kept the red and green run links with their revisions, or clearly labelled local evidence.

## If you get stuck

### Progressive hints

1. Start with the first failed step in the job. Check which event and revision started the run.
2. If checkout and installation succeed, open **Run tests** and compare the expected and actual JSON.
3. When repairing the response, use the old public key in both v1 HTTP modules. Start from the test’s expected JSON and leave the shared lookup alone.

### Troubleshooting and recovery

| Symptom | First check |
| --- | --- |
| No run on the PR | Check that the PR targets `main` in your own lab repository, Actions is enabled and `.github/workflows/ci.yml` is on the branch you pushed. |
| Invalid workflow or install failure | Compare the YAML indentation with the example. Check step names, Python 3.14 and the spelling of `requirements.txt`. |
| Queued or unavailable runner | Keep going locally. Run `python -m pytest -q` on the broken and repaired revisions, record each commit SHA and keep the assertion and passing count. Label this **local-only** and check the hosted run later if one becomes available. |

To retry, run `git diff LAST_PASSING_SHA -- app/api/v1`, replacing `LAST_PASSING_SHA` with the commit from your passing branch revision. Keep your work on the feature branch. If GitHub reports a merge conflict, resolve it before you rely on the PR check.

## Optional extension

If you finish early, run `python -m ruff check .` locally. Ruff reports code issues such as unused imports. Try adding it as a named CI step and explain how its position affects which logs you see after a failure. Or compare `on: [push, pull_request]` with the PR-only trigger and predict when both runs would appear.

## What comes next?

Use the same approach when changing another API contract. Keep the old client’s test, automate it, and use the failed assertion to guide the fix.

> **AI use** Follow the [lab’s Copilot instructions](.github/copilot-instructions.md) and your module’s guidance. Use the tutor for explanations and troubleshooting. Write and diagnose your own workflow. Keep credentials and personal data out of prompts.
