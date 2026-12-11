# Privacy and data handling

The lab generates abstract numerical features and artificial binary labels in memory. It never loads the supplied notebook or CSV. No health measurements, names, account details or patient records are requested. The public website has no form, prediction endpoint, analytics script, cookies implemented by the project or model file.

The browser requests local static assets and two local JSON files containing aggregate metrics and source commit metadata. User interactions select a precomputed aggregate matrix. No submission or browser-side inference takes place. GitHub Pages, GitHub repository links, the browser and network infrastructure may process ordinary access logs independently; the project does not control their policies.

The publication builder validates exact aggregate keys, model names, counts and metric bounds, stages a fresh allowlisted directory and rejects unexpected paths. The tracked-file guard rejects common dataset/model extensions. These are defense-in-depth controls, not a comprehensive privacy or copyright audit.

If health data or secrets are accidentally exposed, stop publication, notify the maintainer privately and assess the entire reachable history, deployment and cached artifacts. Do not copy sensitive values into issue comments. See [security](../SECURITY.md) and [provenance](PROVENANCE.md).
