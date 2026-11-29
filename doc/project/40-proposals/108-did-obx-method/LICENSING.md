# License and source attribution for the did:obx package

Copyright 2026 Paweł Wilk. The rights holder approved these file-level grants
on 2026-11-29 for the material he has authority to license.

| Files | SPDX license |
| --- | --- |
| [Specification text](../108-did-obx-method.md) | [CC-BY-4.0](CC-BY-4.0.txt) |
| `did-obx-v1.jsonld`, `vectors-v1.json`, `vectors-v1.gen.py`, `jsonld-check.mjs`, `jsonld-check.rb`, `registry-entry.json` and their byte-identical integration copies | [Apache-2.0](Apache-2.0.txt) |

The initial method text, context, generator, corpus and registration template
were introduced in Orbidocs `63ae5ad4`. The processor checks were introduced
in `8bce1d21`. Revisions through the workstream baseline `0c8013b6` in the
history of these paths are attributed to Paweł Wilk. The generator defines
synthetic seeds, inputs and expected outputs. The public corpus includes values
derived from those inputs by OpenSSL and protocol calculations.

The scripts use external OpenSSL, jsonld.js, or the Ruby json-ld gem as
independent implementations. Their software remains separately distributed
under its own terms. The W3C DID context is an external test input. The
registration entry uses the field names of the W3C example. References and
vocabulary IRIs do not convey rights in external specifications or software.
Keep applicable upstream attribution and notices with any external material
distributed alongside this package.

Keep this attribution and the applicable license with copied files. For the
context and fixtures, attach the notices as separate files so the distributed
bytes and their published digests remain stable. Additional package files
require their own license decision. This record covers the listed grants.
