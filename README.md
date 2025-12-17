# tools

## GitHub Pages

This repository is configured to publish static content from `docs/` via GitHub Pages using a GitHub Actions workflow.

### Viewing locally

Open `docs/index.html` directly in a browser or serve the folder with a simple server, e.g.:

```bash
python -m http.server --directory docs 8000
```

Then visit http://localhost:8000.

### Deploying

1. Push changes to the `main` branch.
2. The **Deploy static content to Pages** workflow builds and deploys the `docs/` folder automatically.
3. Check the workflow run for the published Pages URL.

> Note: GitHub Pages sites from private repositories are public unless your organization has Private Pages enabled. Use a different host if you need authentication.
