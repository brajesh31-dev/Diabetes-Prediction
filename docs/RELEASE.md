# Proposed release scope — draft only

A future preview may describe the synthetic-data classification showcase only. It is not a clinical model, diabetes risk service or downloadable fitted estimator.

Required gates: exact main CI, CodeQL, dependency audit and secret scan; native alert and branch review; strict eight-file Pages artifact; live desktop/mobile verification of the exact deployed SHA; confirmed redistribution rights and explicit authorization for the actual distribution tree. Do not tag or publish a GitHub release before these gates pass. GitHub's automatic source archives on a release tag contain the repository tree (subject to export policy), not merely the Pages artifact. The independently authored code and documentation now carry the maintainer-authorized [MIT license](../LICENSE). The supplied archive remains outside that grant; separately obtained dependencies retain their own terms. Confirm the exact tagged tree contains only independently authored or authorized material, including required notices, before publication.

The original notebook, CSV, supplied archive, personal records and source-derived model weights must never be included. The new generator writes no data files and the build outputs aggregates only. Original self-contained geometric branding was authored for the showcase. No supplied or external imagery is used.

The repository MIT grant does not itself publish a release. No release, tag or model package has been created. See [provenance](PROVENANCE.md) and [deployment](DEPLOYMENT.md).

## Exact source archive verification

The CI source-archives job requests GitHub's generated ZIP and tar.gz for the exact immutable commit SHA. It verifies the complete member inventory and byte-level SHA-256 matches against Git blobs, rejects nonregular entries and unknown paths, and requires the MIT notice and provenance files. The check does not extract archives or grant copyright clearance. It complements the independent-source provenance review. After choosing a tag pointing to the verified SHA, inspect the tag-specific generated archives before publishing; their outer directory names may differ. Do not publish if their contents differ from the inspected tree. See [draft release notes](RELEASE_NOTES.md).
