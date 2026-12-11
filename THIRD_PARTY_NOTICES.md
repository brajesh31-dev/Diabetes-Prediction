# Third-party notices and license boundary

The [MIT license](LICENSE) covers the independently authored software and associated documentation in this repository, including the original static showcase and original vector branding. Copyright (c) 2026 Brajesh Kumar. It does not grant rights to any third-party material or to the supplied notebook and CSV, which are excluded from the repository and publication artifacts.

## External dependencies

The repository references NumPy, scikit-learn and their resolved transitive packages; development workflows also use Playwright, pip-audit, GitHub Actions and Gitleaks. These tools are obtained separately under their own applicable licenses. They are not relicensed here. This list describes direct tool references, not a complete third-party software bill of materials or license clearance for a bundled environment.

| Component | Upstream license information |
|---|---|
| NumPy | https://numpy.org/doc/stable/license.html |
| scikit-learn | https://github.com/scikit-learn/scikit-learn/blob/main/COPYING |
| Playwright | https://github.com/microsoft/playwright/blob/main/LICENSE |
| pip-audit | https://github.com/pypa/pip-audit |
| Gitleaks | https://github.com/gitleaks/gitleaks |

Inspect installed package metadata and accompanying notices for the exact resolved versions before redistributing any environment. The Pages artifact contains original static files and generated synthetic aggregates, not these dependencies or their binaries. The build embeds the MIT notice in the generated HTML. The supplied source author and dataset origin remain unverified; no attribution is fabricated or removed. See [provenance](docs/PROVENANCE.md).
