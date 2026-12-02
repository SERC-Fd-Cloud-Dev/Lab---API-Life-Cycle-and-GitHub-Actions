# Lab - API Lifecycle, Versioning and Continuous Integration

Safely evolve the Campus Room Booking API and automate checks that protect its original clients.

**Time**: 1 hour 45 minutes including setup and runner time  
**Prerequisites**: FastAPI routes and Pydantic, HTTP status codes, pytest, Git branches and pull requests

[skip to exercises](#exercises)

---

### Learning Objectives
- Preserve an existing API contract.
- Add a versioned interface over shared application logic.
- Author and diagnose a CI workflow.

---

## Getting Started

<details>
<summary>Option if starting from the template repo</summary>

Use the lab repository supplied by your lecturer. If your lecturer asks you to fork this lab, open your fork and check that it contains `app/`, `tests/` and `requirements.txt` on `main`. You need write access and Actions enabled in your own lab repository for Exercise 2.

</details>

### Option 1: GitHub Codespace (Recommended)
1. Open your lab repository on GitHub.
2. Click Code → Codespaces → Create codespace on main.
3. Wait for the environment to start.
4. Verify you are at the repository root.
5. Follow the exercise instructions in this README.

### Option 2: Local Setup (Clone)
<details>
<summary>Before starting, ensure you have the required tools installed.</summary>
- Runtime: Python 3.14.
- Tools: Git, pip and an editor.
- Services: none for local tests. A GitHub account and an Actions-enabled repository are needed for hosted runs.
</details>

1. Clone your student repository.
2. Confirm you are at the repository root.
3. Open the folder in VS Code.
4. Follow the exercise instructions in this README.

---

## Exercises

| Time | Work |
| --- | --- |
| 10 minutes | Open your own repository and start the Codespace or local environment. |
| 40 minutes | [Exercise 1](exercise-1.md) — Organise and evolve an API. |
| 40 minutes | [Exercise 2](exercise-2.md) — Catch and fix an API regression with GitHub Actions. |
| 15 minutes | Allow for runner delays, troubleshooting and collecting evidence. |

---

## General Tips
- Run commands from the repository root, where `requirements.txt` is located.
- When viewing plain Markdown, use the prose below each Mermaid diagram to follow the same relationships.

---

## Submitting Your Work
Keep your Git commits, test results and any actual Actions run links for discussion with your tutor. Mark local-only evidence clearly.

---

> **AI use notice**: Use the Cloud Dev Tutor for explanations or troubleshooting. Make the required implementation, test-design and workflow decisions yourself. Review and disclose any AI assistance under your tutor’s instructions.

Report any starter or instruction issue to your tutor.
