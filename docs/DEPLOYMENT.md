# GitHub Pages deployment

Target URL: https://brajesh31-dev.github.io/Diabetes-Prediction/

The only published output may be these eight files:

- index.html (includes the repository MIT notice)
- style.css
- app.js
- assets/logo.svg (original artwork)
- robots.txt
- sitemap.xml
- metrics.json (generated synthetic aggregates only)
- build-info.json (source commit and scope)

The repository root must never be deployed. The supplied notebook, CSV, archive, record-level data and all model weights are excluded. The builder stages only explicit files, validates the aggregate schema and verifies the complete artifact allowlist.

## Administrator steps

1. In [Pages settings](https://github.com/brajesh31-dev/Diabetes-Prediction/settings/pages), set Build and deployment Source to GitHub Actions. Do not deploy from a branch or root.
2. In repository Environments, restrict github-pages deployment to main. Keep repository visibility unchanged. Use the workflow's scoped permissions.
3. Once all four required push workflows succeed on the exact main SHA, manually dispatch [Publish synthetic showcase](https://github.com/brajesh31-dev/Diabetes-Prediction/actions/workflows/pages.yml) on main. The build checks those workflow results, then runs local browser and artifact checks.
4. Confirm deployment and live verification jobs succeed; check the build-info.json SHA. Only then apply the homepage URL and advertise live availability.

The live verifier uses the fixed project URL, expected SHA, strict request allowlist and both Chromium viewport sizes. A passing local build does not establish live deployment. A future release requires a fresh exact-SHA check, rights confirmation and explicit publication authorization. The workflow creates no release. Pages activation alone does not establish a successful deployment.

The project's robots.txt is supplementary; the host-root crawler policy is controlled by github.io hosting, not this project subpath.
