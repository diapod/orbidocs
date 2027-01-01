# Run from the Material checkout. Use separate trees because i18n-docs
# replaces the entire staging directory and writes the generated config.
CLASSIC_ROOT ?= ../classic

.PHONY: verify inputs material classic
verify: material classic
	diff -qr build/i18n-docs "$(CLASSIC_ROOT)/build/i18n-docs"
	cmp mkdocs.i18n.generated.yml "$(CLASSIC_ROOT)/mkdocs.i18n.generated.yml"
	$(MAKE) -C "$(CLASSIC_ROOT)" check-zensical-parity MATERIAL_SITE="$(CURDIR)/output/html-i18n"
	$(MAKE) -C "$(CLASSIC_ROOT)" check-zensical-size MATERIAL_SITE="$(CURDIR)/output/html-i18n"

# Refuse a missing or nested subdirectory of the same checkout before staging.
inputs:
	@set -eu; \
	here=$$(git rev-parse --show-toplevel); \
	other=$$(git -C "$(CLASSIC_ROOT)" rev-parse --show-toplevel); \
	test "$$here" != "$$other" || { echo "Use separate checkouts" >&2; exit 1; }; \
	test "$$other" = "$$(cd "$(CLASSIC_ROOT)" && pwd -P)" || { echo "Expected the Classic checkout root" >&2; exit 1; }; \
	material=$$(git rev-parse HEAD); \
	classic=$$(git -C "$(CLASSIC_ROOT)" rev-parse HEAD); \
	test "$$material" = "$$classic" || { echo "Different revisions: $$material and $$classic" >&2; exit 1; }; \
	echo "Comparing Material and Classic at $$material"

material: inputs
	$(MAKE) html-i18n
	$(MAKE) check-published-search
	$(MAKE) check-published-links
	$(MAKE) check-published-privacy

classic: inputs
	$(MAKE) -C "$(CLASSIC_ROOT)" html-zensical PYTHON=local/zensical-venv/bin/python
	$(MAKE) -C "$(CLASSIC_ROOT)" check-zensical
