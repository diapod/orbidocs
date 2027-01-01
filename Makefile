SHELL := /bin/sh

OUTPUT_DIR     ?= output
PANDOC         ?= pandoc
PDF_ENGINE     ?= weasyprint
PDF_CSS        ?= styles/pdf.css
PANDOC_FLAGS   ?= --standalone --from=gfm+smart --pdf-engine=$(PDF_ENGINE) --pdf-engine-opt=--presentational-hints --css=$(PDF_CSS)
PANDOC_LANG    ?= en-US
PANDOC_FILTERS ?=
PYTHON         ?= python3
MKDOCS         ?= mkdocs
NODE_SRC       ?= ../node

# Opt in once. Shell validators and MkDocs must use the same installation.
DOCS_ENV := $(CURDIR)/local/docs-venv
ifneq (,$(wildcard $(DOCS_ENV)/.ready))
export PATH := $(DOCS_ENV)/bin:$(PATH)
endif

# Space-separated Markdown source patterns to render into PDF.
PDF_SOURCE_PATTERNS ?= \
	doc/normative/20-vision/pl/*.md \
	doc/normative/20-vision/en/*.md \
	doc/normative/20-vision/cs/*.md \
	doc/normative/30-core-values/pl/*.md \
	doc/normative/30-core-values/en/*.md \
	doc/normative/30-core-values/cs/*.md \
	doc/normative/40-constitution/pl/*.md \
	doc/normative/40-constitution/en/*.md \
	doc/normative/50-constitutional-ops/pl/*.md \
	doc/normative/50-constitutional-ops/en/*.md \
	doc/normative/90-supplementary/pl/*.md \
	doc/normative/90-supplementary/en/*.md \
	doc/normative/90-supplementary/cs/*.md \

PDF_SOURCES := $(sort $(foreach pattern,$(PDF_SOURCE_PATTERNS),$(wildcard $(pattern))))
PDF_OUTPUTS := $(patsubst %.md,$(OUTPUT_DIR)/pdf/%.pdf,$(PDF_SOURCES))

.PHONY: check-json-syntax check-no-absolute-local-paths check-capability-registry check-constitution check-mermaid-links check-sync-schema-targets check-schema-mirrors validate-schemas sync-schemas pdf one-pdf pdf-list output-clean pdf-clean constitution-docs schema-docs coverage-docs solutions-docs docs-gen site-docs i18n-docs html html-dev html-serve html-dev-serve html-i18n html-i18n-serve

check-json-syntax:
	./scripts/validate-json-schemas.sh --syntax-only

ZENSICAL_ENV ?= $(CURDIR)/local/zensical-venv
ZENSICAL_PY := $(ZENSICAL_ENV)/bin/python
ZENSICAL_SITE := output/html-zensical
MATERIAL_SITE ?= output/html-i18n
ZENSICAL_PORT ?= 8001

.PHONY: zensical-env
zensical-env:
	test -x "$(ZENSICAL_PY)" || python3.12 -m venv "$(ZENSICAL_ENV)"
	"$(ZENSICAL_PY)" -m pip install -r scripts/zensical/requirements-build.txt
	"$(ZENSICAL_PY)" -m pip check

.PHONY: html-zensical html-zensical-serve check-zensical check-zensical-node
html-zensical: i18n-docs
	@test -x "$(ZENSICAL_PY)" || { echo "Run make zensical-env first." >&2; exit 1; }
	"$(ZENSICAL_PY)" scripts/zensical/build.py

html-zensical-serve: html-zensical
	"$(ZENSICAL_PY)" scripts/zensical/serve.py --port "$(ZENSICAL_PORT)"

check-zensical-node: i18n-docs
	"$(ZENSICAL_PY)" scripts/zensical/node_links.py "$(NODE_SRC)"

.PHONY: check-zensical-parity check-zensical-size check-pages-size
check-zensical-parity:
	"$(ZENSICAL_PY)" scripts/zensical/parity.py "$(MATERIAL_SITE)" "$(ZENSICAL_SITE)"

check-zensical-size:
	"$(ZENSICAL_PY)" scripts/zensical/pages_size.py "$(MATERIAL_SITE)" "$(ZENSICAL_SITE)"

check-pages-size:
	$(PYTHON) scripts/zensical/pages_size.py "$(OUTPUT_DIR)/html-i18n"

# Keep the independent search, discovery and link tests when skipping Material.
.PHONY: check-zensical-only
check-zensical-only: check-zensical
	$(PYTHON) -m unittest discover -s scripts/search-morphology -p 'test_*.py'
	$(PYTHON) -m unittest discover -s scripts -p 'test_published_links.py'
	PYTHONPATH=scripts $(PYTHON) -m unittest test_site_discovery.SearchField

check-zensical:
	"$(ZENSICAL_PY)" -m unittest discover -s scripts/zensical -p '*tests.py'
	"$(ZENSICAL_PY)" -m unittest discover -s scripts/zensical -p 'test_*.py'
	"$(ZENSICAL_PY)" scripts/site_discovery.py build/i18n-docs "$(ZENSICAL_SITE)"
	node scripts/check_published_search.mjs "$(ZENSICAL_SITE)"
	"$(ZENSICAL_PY)" scripts/check_published_links.py --unique-fragments --site "$(ZENSICAL_SITE)"
	"$(ZENSICAL_PY)" scripts/check_document_privacy.py --site "$(ZENSICAL_SITE)"

.PHONY: docs-env
docs-env:
	test -x "$(DOCS_ENV)/bin/python" || python3.12 -m venv "$(DOCS_ENV)"
	"$(DOCS_ENV)/bin/python" -m pip install -r requirements-docs.txt
	"$(DOCS_ENV)/bin/python" -m pip check
	"$(DOCS_ENV)/bin/python" -c 'from importlib.metadata import files; files("mkdocs") or exit("Missing MkDocs distribution file list")'
	touch "$(DOCS_ENV)/.ready"

test-document-privacy:
	$(PYTHON) -m unittest discover -s scripts -p 'test_document_privacy.py'

check-published-privacy:
	$(PYTHON) scripts/check_document_privacy.py --site "$(OUTPUT_DIR)/html-i18n"

.PHONY: check-published-search
check-published-search:
	$(PYTHON) -m unittest discover -s scripts/search-morphology -p 'test_*.py'
	node scripts/check_published_search.mjs "$(OUTPUT_DIR)/html-i18n"

.PHONY: check-published-links check-schema-pages
check-published-links:
	$(PYTHON) -m unittest discover -s scripts -p 'test_published_links.py'
	$(PYTHON) -m unittest discover -s scripts -p 'test_site_discovery.py'
	$(PYTHON) scripts/site_discovery.py build/i18n-docs "$(OUTPUT_DIR)/html-i18n"
	$(PYTHON) scripts/check_published_links.py --site "$(OUTPUT_DIR)/html-i18n"

check-schema-pages:
	$(PYTHON) -m unittest discover -s scripts -p 'test_schema_pages.py'
	$(PYTHON) scripts/generate-schema-docs.py --check-pages

check-no-absolute-local-paths:
	./scripts/check-no-absolute-local-paths.sh

check-capability-registry:
	$(PYTHON) ./scripts/check-capability-registry.py

.PHONY: capability-registry-docs check-capability-registry-docs test-capability-registry-docs check-operator-task-refusal-codes

capability-registry-docs:
	$(PYTHON) ./scripts/generate-capability-registry-docs.py --node-src "$(NODE_SRC)"

check-capability-registry-docs:
	$(PYTHON) ./scripts/generate-capability-registry-docs.py --node-src "$(NODE_SRC)" --check

test-capability-registry-docs:
	$(PYTHON) -m unittest scripts/test_capability_registry_docs.py

check-operator-task-refusal-codes:
	$(PYTHON) -m unittest scripts/test_operator_task_refusal_codes.py

check-constitution:
	$(PYTHON) ./scripts/check-constitution.py

check-mermaid-links:
	$(PYTHON) ./scripts/check-mermaid-links.py

.PHONY: check-mermaid-syntax
check-mermaid-syntax:
	$(PYTHON) -m unittest discover -s scripts -p 'test_mermaid_syntax.py'
	$(PYTHON) ./scripts/check_mermaid_syntax.py

check-sync-schema-targets:
	$(PYTHON) -m unittest scripts/test_sync_node_schemas.py

check-schema-mirrors:
	$(PYTHON) ./scripts/sync-node-schemas.py --check --node-src "$(NODE_SRC)"

validate-schemas:
	./scripts/validate-json-schemas.sh

sync-schemas:
	$(PYTHON) ./scripts/sync-node-schemas.py --node-src "$(NODE_SRC)"

constitution-docs:
	$(PYTHON) ./scripts/check-constitution.py --write-index

schema-docs:
	$(PYTHON) ./scripts/generate-schema-docs.py

coverage-docs:
	$(PYTHON) ./scripts/generate-workflow-coverage.py

solutions-docs:
	$(PYTHON) ./scripts/generate-solution-caps.py

docs-gen: constitution-docs schema-docs coverage-docs solutions-docs

site-docs: docs-gen check-mermaid-links
	$(PYTHON) ./scripts/build-site-docs.py

i18n-docs: docs-gen check-mermaid-links
	$(PYTHON) ./scripts/build-i18n-docs.py

html: html-dev

html-dev: site-docs
	@command -v "$(MKDOCS)" >/dev/null 2>&1 || { \
		echo "Missing mkdocs. Install mkdocs and mkdocs-material to build HTML." >&2; \
		exit 1; \
	}
	$(MKDOCS) build -f mkdocs.yml

html-serve: html-dev-serve

html-dev-serve: site-docs
	@command -v "$(MKDOCS)" >/dev/null 2>&1 || { \
		echo "Missing mkdocs. Install mkdocs and mkdocs-material to serve HTML." >&2; \
		exit 1; \
	}
	$(MKDOCS) serve -f mkdocs.yml

html-i18n: i18n-docs
	@command -v "$(MKDOCS)" >/dev/null 2>&1 || { \
		echo "Missing mkdocs. Install mkdocs, mkdocs-material, and mkdocs-static-i18n to build multilingual HTML." >&2; \
		exit 1; \
	}
	$(MKDOCS) build -f mkdocs.i18n.generated.yml
	$(PYTHON) scripts/zensical/compact.py "$(OUTPUT_DIR)/html-i18n"
	$(PYTHON) scripts/zensical/legacy_fragments.py "$(OUTPUT_DIR)/html-i18n"

html-i18n-serve: i18n-docs
	@command -v "$(MKDOCS)" >/dev/null 2>&1 || { \
		echo "Missing mkdocs. Install mkdocs, mkdocs-material, and mkdocs-static-i18n to serve multilingual HTML." >&2; \
		exit 1; \
	}
	$(MKDOCS) serve -f mkdocs.i18n.generated.yml

pdf: $(PDF_OUTPUTS)

pdf-list:
	@printf '%s\n' $(PDF_OUTPUTS)

one-pdf:
	@test -n "$(FILE)" || { echo "Usage: make one-pdf FILE=path/to/file.md" >&2; exit 1; }
	@test -f "$(FILE)" || { echo "Missing source file: $(FILE)" >&2; exit 1; }
	@case "$(FILE)" in \
		*.md) ;; \
		*) echo "FILE must point to a Markdown source (*.md): $(FILE)" >&2; exit 1 ;; \
	esac
	@$(MAKE) "$(patsubst %.md,$(OUTPUT_DIR)/pdf/%.pdf,$(FILE))"

output-clean:
	@if [ -d "$(OUTPUT_DIR)" ]; then \
		find "$(OUTPUT_DIR)" -type f ! -name '.gitkeep' -delete; \
		find "$(OUTPUT_DIR)" -depth -type d ! -path "$(OUTPUT_DIR)" -empty -delete; \
	fi

pdf-clean:
	@if [ -d "$(OUTPUT_DIR)/pdf" ]; then \
		find "$(OUTPUT_DIR)/pdf" -type f ! -name '.gitkeep' -delete; \
		find "$(OUTPUT_DIR)/pdf" -depth -type d ! -path "$(OUTPUT_DIR)/pdf" -empty -delete; \
	fi

$(OUTPUT_DIR)/pdf/%.pdf: %.md $(PDF_CSS)
	@mkdir -p "$(dir $@)"
	$(PANDOC) $(PANDOC_FLAGS) $(PANDOC_FILTERS) --metadata=lang:$(PANDOC_LANG) -o "$@" "$<"

$(OUTPUT_DIR)/pdf/%.pl.pdf: PANDOC_LANG = pl-PL
$(OUTPUT_DIR)/pdf/%.en.pdf: PANDOC_LANG = en-US
$(OUTPUT_DIR)/pdf/%.pl.pdf: PANDOC_FILTERS = --lua-filter=styles/polish-typography.lua

.PHONY: test-document-privacy check-published-privacy
