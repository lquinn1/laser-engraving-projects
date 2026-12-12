# laser-engraving-projects: notes for Claude

Owner: Luke Quinn (GitHub `lquinn1`).

## Commits and pushes

- Committing project work and pushing it **directly to `main`** of this repository is the normal workflow, and the owner pre-approves it. No branch or pull request is needed. Push when a change is complete; don't stop to ask first.
- Never force-push, rewrite published history, or delete other projects' folders.

## Repo conventions

- Every project lives in its own folder under `projects/`, copied from `projects/_template`, with a `README.md` that has the template's front matter.
- After adding or changing a project, rebuild the root index with `python3 scripts/build_index.py` and commit it in the same change.
- Projects are run in LightBurn.
