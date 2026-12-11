# Architecture and API

```text
synthetic.fixture() -> in-memory arrays -> preprocessing.validate()
  -> evaluation.split() -> stratified training CV inside sklearn Pipeline
  -> select using training CV -> held-out aggregate evaluation
  -> build_site.verify_aggregate() -> strict static allowlist
  -> browser renders metrics.json (no estimator, prediction API or user data)
```

| Interface | Purpose |
|---|---|
| fixture(seed=31415, n=600) | Generated abstract feature matrix and synthetic binary label vector |
| validate(x,y) | Validate internal numeric arrays; not a public input API |
| pipeline(estimator) | Median imputation, scaling and classifier inside a single fit boundary |
| split(x,y) | Return disjoint stratified training/test indices |
| evaluate() | Run fixed synthetic evaluation; return aggregate dictionary only |
| verify_aggregate(data) | Validate exact fields, class/matrix totals, metric bounds and scope |
| build(output) | Build eight-file fresh static directory and write commit provenance |

No HTTP prediction route, storage layer, external API or serialized model is implemented. Site JavaScript uses textContent for rendering and fetches only two local JSON files. Its CSP limits scripts, styles and connections to the same origin and disallows form submissions. Browser tests intercept all unexpected requests. The server used in tests binds only loopback.

The public artifact excludes the repository root, Python sources, tests, docs, requirements, original materials and any weights or record-level outputs. No installation or inference service is required for browsing GitHub Pages. The builder rejects extra JSON keys and mismatched matrix/class totals; the tracked-path guard is supplemental, not a complete content or rights scanner.
