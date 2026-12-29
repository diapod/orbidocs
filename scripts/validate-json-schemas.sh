#!/bin/sh

set -eu

ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
SCHEMAS_DIR="$ROOT/doc/schemas"
VALID_EXAMPLES_DIR="$SCHEMAS_DIR/examples"
INVALID_EXAMPLES_DIR="$VALID_EXAMPLES_DIR/invalid"
MODE=${1:-all}

if [ "$MODE" != "all" ] && [ "$MODE" != "--syntax-only" ]; then
  echo "Usage: $0 [--syntax-only]" >&2
  exit 1
fi

choose_validator() {
  if command -v check-jsonschema >/dev/null 2>&1; then
    echo "check-jsonschema"
    return 0
  fi

  if command -v ajv >/dev/null 2>&1; then
    echo "ajv"
    return 0
  fi

  echo ""
}

schema_for_file() {
  case "$1" in
    *.whisper-release-commit-statement.v1.json) echo "$SCHEMAS_DIR/whisper-release-commit-statement.v1.schema.json" ;;
    */whisper-release-commit-statement.v1.json) echo "$SCHEMAS_DIR/whisper-release-commit-statement.v1.schema.json" ;;
    *.whisper-embargo-attestation.v1.json|*/whisper-embargo-attestation.v1.json) echo "$SCHEMAS_DIR/whisper-embargo-attestation.v1.schema.json" ;;
    *.whisper-adc-proposal-request.v1.json|*/whisper-adc-proposal-request.v1.json) echo "$SCHEMAS_DIR/whisper-adc-proposal-request.v1.schema.json" ;;
    *.whisper-adc-author-basis-request.v1.json|*/whisper-adc-author-basis-request.v1.json) echo "$SCHEMAS_DIR/whisper-adc-author-basis-request.v1.schema.json" ;;
    *.whisper-adc-author-basis-reply.v1.json|*/whisper-adc-author-basis-reply.v1.json) echo "$SCHEMAS_DIR/whisper-adc-author-basis-reply.v1.schema.json" ;;
    *.whisper-adc-author-basis-operation.local.v1.json|*/whisper-adc-author-basis-operation.local.v1.json) echo "$SCHEMAS_DIR/whisper-adc-author-basis-operation.local.v1.schema.json" ;;
    *.whisper-adc-author-basis-result.local.v1.json|*/whisper-adc-author-basis-result.local.v1.json) echo "$SCHEMAS_DIR/whisper-adc-author-basis-result.local.v1.schema.json" ;;
    *.whisper-adc-source-evaluation.local.v1.json) echo "$SCHEMAS_DIR/whisper-adc-source-evaluation.local.v1.schema.json" ;;
    */whisper-adc-source-evaluation.local.v1.json) echo "$SCHEMAS_DIR/whisper-adc-source-evaluation.local.v1.schema.json" ;;
    *.whisper-adc-original-basis.local.v1.json) echo "$SCHEMAS_DIR/whisper-adc-original-basis.local.v1.schema.json" ;;
    */whisper-adc-original-basis.local.v1.json) echo "$SCHEMAS_DIR/whisper-adc-original-basis.local.v1.schema.json" ;;
    *.room-release-audience.v1.json) echo "$SCHEMAS_DIR/room-release-audience.v1.schema.json" ;;
    */room-release-audience.v1.json) echo "$SCHEMAS_DIR/room-release-audience.v1.schema.json" ;;
    *.whisper-embargo-original.v1.json) echo "$SCHEMAS_DIR/whisper-embargo-original.v1.schema.json" ;;
    */whisper-embargo-original.v1.json) echo "$SCHEMAS_DIR/whisper-embargo-original.v1.schema.json" ;;
    *.whisper-embargo-audience-manifest.v1.json) echo "$SCHEMAS_DIR/whisper-embargo-audience-manifest.v1.schema.json" ;;
    */whisper-embargo-audience-manifest.v1.json) echo "$SCHEMAS_DIR/whisper-embargo-audience-manifest.v1.schema.json" ;;
    *.whisper-release-execution.v1.json) echo "$SCHEMAS_DIR/whisper-release-execution.v1.schema.json" ;;
    */whisper-release-execution.v1.json) echo "$SCHEMAS_DIR/whisper-release-execution.v1.schema.json" ;;
    *.whisper-release-intent.v1.json) echo "$SCHEMAS_DIR/whisper-release-intent.v1.schema.json" ;;
    */whisper-release-intent.v1.json) echo "$SCHEMAS_DIR/whisper-release-intent.v1.schema.json" ;;
    *.whisper-release-intent.v2.json|*/whisper-release-intent.v2.json)
      echo "$SCHEMAS_DIR/whisper-release-intent.v2.schema.json" ;;
    *.whisper-release-intent.v3.json|*/whisper-release-intent.v3.json)
      echo "$SCHEMAS_DIR/whisper-release-intent.v3.schema.json" ;;
    *.whisper-case-adc-request.v3.json)
      echo "$SCHEMAS_DIR/whisper-case-adc-request.v3.schema.json" ;;
    *.agora-detached-admission.v1.json|*/agora-detached-admission.v1.json)
      echo "$SCHEMAS_DIR/agora-detached-admission.v1.schema.json" ;;
    *.memarium-admission-custody-request.local.v1.json) echo "$SCHEMAS_DIR/memarium-admission-custody-request.local.v1.schema.json" ;;
    *.memarium-admission-custody-request.local.v2.json) echo "$SCHEMAS_DIR/memarium-admission-custody-request.local.v2.schema.json" ;;
    *.memarium-admission-custody-export.v2.json) echo "$SCHEMAS_DIR/memarium-admission-custody-export.v2.schema.json" ;;
    *.whisper-case-command.v2.json) echo "$SCHEMAS_DIR/whisper-case-command.v2.schema.json" ;;
    *.whisper-case-succession-presentation.v2.json) echo "$SCHEMAS_DIR/whisper-case-succession-presentation.v2.schema.json" ;;
    *.agora-source-attestation-request.local.v1.json) echo "$SCHEMAS_DIR/agora-source-attestation-request.local.v1.schema.json" ;;
    *.agora-admission-write-result.local.v2.json) echo "$SCHEMAS_DIR/agora-admission-write-result.local.v2.schema.json" ;;
    *.agora-admission-readback.v3.json) echo "$SCHEMAS_DIR/agora-admission-readback.v3.schema.json" ;;
    *.witness-signing-request.local.v2.json) echo "$SCHEMAS_DIR/witness-signing-request.local.v2.schema.json" ;;
    *.witness-signing-request.local.v3.json) echo "$SCHEMAS_DIR/witness-signing-request.local.v3.schema.json" ;;
    *.witness-signing-request.local.v4.json|*/witness-signing-request.local.v4.json)
      echo "$SCHEMAS_DIR/witness-signing-request.local.v4.schema.json" ;;
    *.witness-signing-request.local.v1.json) echo "$SCHEMAS_DIR/witness-signing-request.local.v1.schema.json" ;;
    *.agora-admission-material.v3.json) echo "$SCHEMAS_DIR/agora-admission-material.v3.schema.json" ;;
    *.agora-admission-source-policy.v1.json) echo "$SCHEMAS_DIR/agora-admission-source-policy.v1.schema.json" ;;
    *.agora-matrix-homeserver-admission.v1.json) echo "$SCHEMAS_DIR/agora-matrix-homeserver-admission.v1.schema.json" ;;
    *.agora-admission-receipt.v1.json) echo "$SCHEMAS_DIR/agora-admission-receipt.v1.schema.json" ;;
    *.agora-admission-receipt.v2.json) echo "$SCHEMAS_DIR/agora-admission-receipt.v2.schema.json" ;;
    *.agora-slice-recovery.local.v1.json) echo "$SCHEMAS_DIR/agora-slice-recovery.local.v1.schema.json" ;;
    *.agora-topic-slice-core.v1.json) echo "$SCHEMAS_DIR/agora-topic-slice-core.v1.schema.json" ;;
    *.agora-topic-slice-manifest.v1.json) echo "$SCHEMAS_DIR/agora-topic-slice-manifest.v1.schema.json" ;;
    *.agora-topic-slice-page.v1.json) echo "$SCHEMAS_DIR/agora-topic-slice-page.v1.schema.json" ;;
    *.agora-topic-slice-request.v1.json) echo "$SCHEMAS_DIR/agora-topic-slice-request.v1.schema.json" ;;
    *.agora-admission-receipt.v3.json) echo "$SCHEMAS_DIR/agora-admission-receipt.v3.schema.json" ;;
    # Explicit versioned P084 fixture families; legacy aliases remain below.
    *.artifact-custody-configuration.local.v1.json) echo "$SCHEMAS_DIR/artifact-custody-configuration.local.v1.schema.json" ;;
    *.artifact-custody-policy.v1.json) echo "$SCHEMAS_DIR/artifact-custody-policy.v1.schema.json" ;;
    *.artifact-delivery-extend-result.v1.json) echo "$SCHEMAS_DIR/artifact-delivery-extend-result.v1.schema.json" ;;
    *.artifact-delivery-retain-request.v2.json) echo "$SCHEMAS_DIR/artifact-delivery-retain-request.v2.schema.json" ;;
    *.artifact-delivery-retain-result.v2.json) echo "$SCHEMAS_DIR/artifact-delivery-retain-result.v2.schema.json" ;;
    *.bounded-http-fetch-capture-read-request.v1.json) echo "$SCHEMAS_DIR/bounded-http-fetch-capture-read-request.v1.schema.json" ;;
    *.bounded-http-fetch-capture-read-result.v1.json) echo "$SCHEMAS_DIR/bounded-http-fetch-capture-read-result.v1.schema.json" ;;
    *.bounded-http-fetch-request.v2.json) echo "$SCHEMAS_DIR/bounded-http-fetch-request.v2.schema.json" ;;
    *.bounded-http-fetch-result.v2.json) echo "$SCHEMAS_DIR/bounded-http-fetch-result.v2.schema.json" ;;
    *.nym-authorship-preview.local.v2.json) echo "$SCHEMAS_DIR/nym-authorship-preview.local.v2.schema.json" ;;
    *.nym-authorship-readback-response.local.v1.json) echo "$SCHEMAS_DIR/nym-authorship-readback-response.local.v1.schema.json" ;;
    *.nym-authorship-readback.local.v2.json) echo "$SCHEMAS_DIR/nym-authorship-readback.local.v2.schema.json" ;;
    *.nym-authorship-readback.local.v3.json) echo "$SCHEMAS_DIR/nym-authorship-readback.local.v3.schema.json" ;;
    *.nym-authorship-sign.local.v2.json) echo "$SCHEMAS_DIR/nym-authorship-sign.local.v2.schema.json" ;;
    *.nym-exchange-sealed.v2.json) echo "$SCHEMAS_DIR/nym-exchange-sealed.v2.schema.json" ;;
    *.nym-issuance-decision-sealed.v2.json) echo "$SCHEMAS_DIR/nym-issuance-decision-sealed.v2.schema.json" ;;
    *.nym-issuance-decision.v2.json) echo "$SCHEMAS_DIR/nym-issuance-decision.v2.schema.json" ;;
    *.nym-issuance-delivery-response.local.v1.json) echo "$SCHEMAS_DIR/nym-issuance-delivery-response.local.v1.schema.json" ;;
    *.nym-issuance-delivery.local.v2.json) echo "$SCHEMAS_DIR/nym-issuance-delivery.local.v2.schema.json" ;;
    *.nym-issuance-readback-response.local.v1.json) echo "$SCHEMAS_DIR/nym-issuance-readback-response.local.v1.schema.json" ;;
    *.nym-issuance-readback.local.v2.json) echo "$SCHEMAS_DIR/nym-issuance-readback.local.v2.schema.json" ;;
    *.nym-issuance-reply-offer-request.local.v1.json) echo "$SCHEMAS_DIR/nym-issuance-reply-offer-request.local.v1.schema.json" ;;
    *.nym-issuance-reply-offer.local.v2.json) echo "$SCHEMAS_DIR/nym-issuance-reply-offer.local.v2.schema.json" ;;
    *.nym-issuance-request-sealed.v2.json) echo "$SCHEMAS_DIR/nym-issuance-request-sealed.v2.schema.json" ;;
    *.nym-issuance-request.v2.json) echo "$SCHEMAS_DIR/nym-issuance-request.v2.schema.json" ;;
    *.nym-issuer-consent-request.local.v1.json) echo "$SCHEMAS_DIR/nym-issuer-consent-request.local.v1.schema.json" ;;
    *.nym-issuer-consent.local.v2.json) echo "$SCHEMAS_DIR/nym-issuer-consent.local.v2.schema.json" ;;
    *.nym-source-status-acquire-request.local.v1.json) echo "$SCHEMAS_DIR/nym-source-status-acquire-request.local.v1.schema.json" ;;
    *.nym-source-status-acquire.local.v2.json) echo "$SCHEMAS_DIR/nym-source-status-acquire.local.v2.schema.json" ;;
    *.public-gossip-promotion.local.v2.json) echo "$SCHEMAS_DIR/public-gossip-promotion.local.v2.schema.json" ;;
    *.public-gossip.v2.json) echo "$SCHEMAS_DIR/public-gossip.v2.schema.json" ;;
    *.sensorium-web-document-snapshot.v2.json) echo "$SCHEMAS_DIR/sensorium-web-document-snapshot.v2.schema.json" ;;
    *.sensorium-web-durable-source.v2.json) echo "$SCHEMAS_DIR/sensorium-web-durable-source.v2.schema.json" ;;
    *.sensorium-web-latest-response.v1.json) echo "$SCHEMAS_DIR/sensorium-web-latest-response.v1.schema.json" ;;
    *.sensorium-web-latest-state.v2.json) echo "$SCHEMAS_DIR/sensorium-web-latest-state.v2.schema.json" ;;
    *.weak-signal-custody-extend.local.v1.json) echo "$SCHEMAS_DIR/weak-signal-custody-extend.local.v1.schema.json" ;;
    *.weak-signal-original-read.local.v1.json) echo "$SCHEMAS_DIR/weak-signal-original-read.local.v1.schema.json" ;;
    *.weak-signal-original-result.local.v1.json) echo "$SCHEMAS_DIR/weak-signal-original-result.local.v1.schema.json" ;;
    *.weak-signal-review-request.local.v1.json) echo "$SCHEMAS_DIR/weak-signal-review-request.local.v1.schema.json" ;;
    *.weak-signal-review-result.local.v1.json) echo "$SCHEMAS_DIR/weak-signal-review-result.local.v1.schema.json" ;;
    *.weak-signal-review.v1.json) echo "$SCHEMAS_DIR/weak-signal-review.v1.schema.json" ;;
    *.weak-signal-whisper-draft.local.v2.json) echo "$SCHEMAS_DIR/weak-signal-whisper-draft.local.v2.schema.json" ;;
    *.whisper-origin-lineage.v1.json) echo "$SCHEMAS_DIR/whisper-origin-lineage.v1.schema.json" ;;
    *.whisper-origin.v1.json) echo "$SCHEMAS_DIR/whisper-origin.v1.schema.json" ;;
    *.whisper-reviewed-publication-check.local.v1.json) echo "$SCHEMAS_DIR/whisper-reviewed-publication-check.local.v1.schema.json" ;;
    *.whisper-reviewed-publication-result.local.v1.json) echo "$SCHEMAS_DIR/whisper-reviewed-publication-result.local.v1.schema.json" ;;
    *.whisper-signal-draft.local.v2.json) echo "$SCHEMAS_DIR/whisper-signal-draft.local.v2.schema.json" ;;
    *.whisper-signal.v3.json) echo "$SCHEMAS_DIR/whisper-signal.v3.schema.json" ;;
    *.whisper-signal.v4.json) echo "$SCHEMAS_DIR/whisper-signal.v4.schema.json" ;;
    *.whisper-signal.v5.json) echo "$SCHEMAS_DIR/whisper-signal.v5.schema.json" ;;
    *.whisper-source-certificate.v3.json) echo "$SCHEMAS_DIR/whisper-source-certificate.v3.schema.json" ;;
    *.whisper-source-profile.v3.json) echo "$SCHEMAS_DIR/whisper-source-profile.v3.schema.json" ;;
    *.whisper-source-profile.v6.json) echo "$SCHEMAS_DIR/whisper-source-profile.v6.schema.json" ;;
    *artifact-delivery-relay-header.v1.json) echo "$SCHEMAS_DIR/artifact-delivery-relay-header.v1.schema.json" ;;
    *whisper-case-continuation-decision.local.v1.json) echo "$SCHEMAS_DIR/whisper-case-continuation-decision.local.v1.schema.json" ;;
    *whisper-case-reception.v1.json) echo "$SCHEMAS_DIR/whisper-case-reception.v1.schema.json" ;;
    *whisper-case-result.v1.json) echo "$SCHEMAS_DIR/whisper-case-result.v1.schema.json" ;;
    *whisper-case-status-request.v1.json) echo "$SCHEMAS_DIR/whisper-case-status-request.v1.schema.json" ;;
    *whisper-case-workflow-request.local.v2.json) echo "$SCHEMAS_DIR/whisper-case-workflow-request.local.v2.schema.json" ;;
    *whisper-case-workflow-request.local.v1.json) echo "$SCHEMAS_DIR/whisper-case-workflow-request.local.v1.schema.json" ;;
    *whisper-case-workflow-result.local.v2.json) echo "$SCHEMAS_DIR/whisper-case-workflow-result.local.v2.schema.json" ;;
    *whisper-case-workflow-result.local.v1.json) echo "$SCHEMAS_DIR/whisper-case-workflow-result.local.v1.schema.json" ;;
    *whisper-case-command.v1.json) echo "$SCHEMAS_DIR/whisper-case-command.v1.schema.json" ;;
    *whisper-case-registration.v1.json) echo "$SCHEMAS_DIR/whisper-case-registration.v1.schema.json" ;;
    *.whisper-case-publication-registration.local.v1.json|*/whisper-case-publication-registration.local.v1.json)
      echo "$SCHEMAS_DIR/whisper-case-publication-registration.local.v1.schema.json" ;;
    *whisper-case-adc-request.v1.json) echo "$SCHEMAS_DIR/whisper-case-adc-request.v1.schema.json" ;;
    *whisper-case-adc-request.v2.json) echo "$SCHEMAS_DIR/whisper-case-adc-request.v2.schema.json" ;;
    *whisper-case-closure.v1.json) echo "$SCHEMAS_DIR/whisper-case-closure.v1.schema.json" ;;
    *whisper-case-acceptance.v1.json) echo "$SCHEMAS_DIR/whisper-case-acceptance.v1.schema.json" ;;
    *whisper-case-status.v1.json) echo "$SCHEMAS_DIR/whisper-case-status.v1.schema.json" ;;
    *whisper-case-succession-presentation.v1.json) echo "$SCHEMAS_DIR/whisper-case-succession-presentation.v1.schema.json" ;;
    *whisper-private-exchange-header.v2.json) echo "$SCHEMAS_DIR/whisper-private-exchange-header.v2.schema.json" ;;
    *whisper-pex-key-offer.v2.json) echo "$SCHEMAS_DIR/whisper-pex-key-offer.v2.schema.json" ;;
    *whisper-pex-key-offer.v1.json) echo "$SCHEMAS_DIR/whisper-pex-key-offer.v1.schema.json" ;;
    *whisper-case-authority-policy.v1.json) echo "$SCHEMAS_DIR/whisper-case-authority-policy.v1.schema.json" ;;
    *.whisper-case-authorities.local.v1.json) echo "$SCHEMAS_DIR/whisper-case-authorities.local.v1.schema.json" ;;
    *.nym-case-key-operation.local.v1.json) echo "$SCHEMAS_DIR/nym-case-key-operation.local.v1.schema.json" ;;
    *.nym-case-key-state.local.v1.json) echo "$SCHEMAS_DIR/nym-case-key-state.local.v1.schema.json" ;;
    *.nym-authorship-preview.local.v1.json) echo "$SCHEMAS_DIR/nym-authorship-preview.local.v1.schema.json" ;;
    *.whisper-signal.v2.json) echo "$SCHEMAS_DIR/whisper-signal.v2.schema.json" ;;
    *.nym-source-status-acquire.local.v1.json) echo "$SCHEMAS_DIR/nym-source-status-acquire.local.v1.schema.json" ;;
    *.nym-source-status-result.local.v1.json) echo "$SCHEMAS_DIR/nym-source-status-result.local.v1.schema.json" ;;
    *.whisper-contextual-source-view.local.v1.json) echo "$SCHEMAS_DIR/whisper-contextual-source-view.local.v1.schema.json" ;;
    *.whisper-contextual-source-view.local.v2.json|*/whisper-contextual-source-view.local.v2.json)
      echo "$SCHEMAS_DIR/whisper-contextual-source-view.local.v2.schema.json" ;;
    *.inac-admission-status.query.json) echo "$SCHEMAS_DIR/inac-admission-status.query.v1.schema.json" ;;
    *.inac-admission-status.result.json) echo "$SCHEMAS_DIR/inac-admission-status.result.v1.schema.json" ;;
    *.agent-outcome.v4.json) echo "$SCHEMAS_DIR/agent.outcome.v4.schema.json" ;;
    *.agent-supplied-input-manifest.v3.json) echo "$SCHEMAS_DIR/agent.supplied-input-manifest.v3.schema.json" ;;
    *.agent-binding.v3.json)
      echo "$SCHEMAS_DIR/agent.binding.v3.schema.json"
      ;;
    *.agent-outcome.v3.json)
      echo "$SCHEMAS_DIR/agent.outcome.v3.schema.json"
      ;;
    *.agent-supplied-input-manifest.v2.json)
      echo "$SCHEMAS_DIR/agent.supplied-input-manifest.v2.schema.json"
      ;;
    *.operator-consent.request.v1.json)
      echo "$SCHEMAS_DIR/operator-consent.request.v1.schema.json"
      ;;
    *.responsibility-maintenance-grant.local.v1.json)
      echo "$SCHEMAS_DIR/responsibility-maintenance-grant.local.v1.schema.json"
      ;;
    *.responsibility-maintenance-plan.local.v1.json)
      echo "$SCHEMAS_DIR/responsibility-maintenance-plan.local.v1.schema.json"
      ;;
    *.responsibility-maintenance-retention-hold.local.v1.json)
      echo "$SCHEMAS_DIR/responsibility-maintenance-retention-hold.local.v1.schema.json"
      ;;
    *.responsibility-maintenance-bindings.local.v2.json)
      echo "$SCHEMAS_DIR/responsibility-maintenance-bindings.local.v2.schema.json"
      ;;
    *.responsibility-maintenance-report.local.v2.json)
      echo "$SCHEMAS_DIR/responsibility-maintenance-report.local.v2.schema.json"
      ;;
    *.responsibility-maintenance-request.local.v1.json)
      echo "$SCHEMAS_DIR/responsibility-maintenance-request.local.v1.schema.json"
      ;;
    *.responsibility-maintenance-result.local.v1.json)
      echo "$SCHEMAS_DIR/responsibility-maintenance-result.local.v1.schema.json"
      ;;
    *.responsibility-maintenance-generation.local.v1.json)
      echo "$SCHEMAS_DIR/responsibility-maintenance-generation.local.v1.schema.json"
      ;;
    *.responsibility-maintenance-abandoned.local.v1.json)
      echo "$SCHEMAS_DIR/responsibility-maintenance-abandoned.local.v1.schema.json"
      ;;
    *.responsibility-maintenance-alert.local.v1.json)
      echo "$SCHEMAS_DIR/responsibility-maintenance-alert.local.v1.schema.json"
      ;;
    *.responsibility-maintenance-index.local.v1.json)
      echo "$SCHEMAS_DIR/responsibility-maintenance-index.local.v1.schema.json"
      ;;
    *.responsibility-maintenance-archive.local.v1.json)
      echo "$SCHEMAS_DIR/responsibility-maintenance-archive.local.v1.schema.json"
      ;;
    *.responsibility-maintenance-bindings.local.v1.json)
      echo "$SCHEMAS_DIR/responsibility-maintenance-bindings.local.v1.schema.json"
      ;;
    *.responsibility-maintenance-report.local.v1.json)
      echo "$SCHEMAS_DIR/responsibility-maintenance-report.local.v1.schema.json"
      ;;
    *.capability-issuance-delegation.v1.json)
      echo "$SCHEMAS_DIR/capability-issuance-delegation.v1.schema.json"
      ;;
    *.capability-issuance-request.v1.json)
      echo "$SCHEMAS_DIR/capability-issuance-request.v1.schema.json"
      ;;
    *.capability-passport.v2.json)
      echo "$SCHEMAS_DIR/capability-passport.v2.schema.json"
      ;;
    *.issuance-revocation-status.v1.json)
      echo "$SCHEMAS_DIR/issuance-revocation-status.v1.schema.json"
      ;;
    *.messaging-issuance-request-create.local.json)
      echo "$SCHEMAS_DIR/messaging-issuance-request-create.local.v1.schema.json"
      ;;
    *.messaging-issuance-request-result.local.json)
      echo "$SCHEMAS_DIR/messaging-issuance-request-result.local.v1.schema.json"
      ;;
    *.messaging-issuance-status.local.json)
      echo "$SCHEMAS_DIR/messaging-issuance-status.local.v1.schema.json"
      ;;
    *.messaging-issuance-unlock.local.json)
      echo "$SCHEMAS_DIR/messaging-issuance-unlock.local.v1.schema.json"
      ;;
    *.messaging-issuance-withdraw.local.json)
      echo "$SCHEMAS_DIR/messaging-issuance-withdraw.local.v1.schema.json"
      ;;
    *.messaging-issuance-consent-withdraw.local.json)
      echo "$SCHEMAS_DIR/messaging-issuance-consent-withdraw.local.v1.schema.json"
      ;;
    *.messaging-readiness.local.json)
      echo "$SCHEMAS_DIR/messaging-readiness.local.v2.schema.json"
      ;;
    *.messaging-mailbox-storage.local.json)
      echo "$SCHEMAS_DIR/messaging-mailbox-storage.local.v1.schema.json"
      ;;
    *.sensorium-device-discovery-request.json)
      echo "$SCHEMAS_DIR/sensorium-device-discovery.request.v1.schema.json"
      ;;
    *.sensorium-device-discovery-candidate.json)
      echo "$SCHEMAS_DIR/sensorium-device-discovery-candidate.v1.schema.json"
      ;;
    *.sensorium-device-discovery-result.json)
      echo "$SCHEMAS_DIR/sensorium-device-discovery-result.v1.schema.json"
      ;;
    *.deferred-operation-status-v2.json)
      echo "$SCHEMAS_DIR/deferred-operation-status.v2.schema.json"
      ;;
    *.panel-input-statement.local.json)
      echo "$SCHEMAS_DIR/panel-input-statement.local.v1.schema.json"
      ;;
    *.panel-input-signed-command.local.json)
      echo "$SCHEMAS_DIR/panel-input-signed-command.local.v1.schema.json"
      ;;
    *.panel-signed-command.local.json)
      echo "$SCHEMAS_DIR/panel-signed-command.local.v1.schema.json"
      ;;
    *.panel-procedure.local.json)
      echo "$SCHEMAS_DIR/panel-procedure.local.v1.schema.json"
      ;;
    *.membership-admission-policy.json)
      echo "$SCHEMAS_DIR/membership-admission-policy.v1.schema.json"
      ;;
    *.membership-entry-source.json)
      echo "$SCHEMAS_DIR/membership-entry-source.v1.schema.json"
      ;;
    *.membership-command.json)
      echo "$SCHEMAS_DIR/membership-command.v1.schema.json"
      ;;
    *.membership-signed-command.json)
      echo "$SCHEMAS_DIR/membership-signed-command.v1.schema.json"
      ;;
    *.corpus-task-pack-phase-rule.json)
      echo "$SCHEMAS_DIR/corpus-task-pack-phase-rule.v1.schema.json"
      ;;
    *.corpus-task-pack-phase.json)
      echo "$SCHEMAS_DIR/corpus-task-pack-phase.v1.schema.json"
      ;;
    *.inquirium.model-package.chat-template-proof.json)
      echo "$SCHEMAS_DIR/inquirium.model-package.chat-template-proof.v1.schema.json"
      ;;
    *.scheduled-module-job-request.v1.json)
      echo "$SCHEMAS_DIR/scheduled-module-job-request.v1.schema.json"
      ;;
    *.scheduled-module-job-result.v1.json)
      echo "$SCHEMAS_DIR/scheduled-module-job-result.v1.schema.json"
      ;;
    *.middleware-instance-plan.json)
      echo "$SCHEMAS_DIR/middleware-instance-plan.v1.schema.json"
      ;;
    *.sensorium-biosignal-buffer.json)
      echo "$SCHEMAS_DIR/sensorium-biosignal-buffer.v1.schema.json"
      ;;
    *.sensorium-biosignal-capture.json)
      echo "$SCHEMAS_DIR/sensorium-biosignal-capture.v1.schema.json"
      ;;
    *.sensorium-biosignal-sample-block.json)
      echo "$SCHEMAS_DIR/sensorium-biosignal-sample-block.v1.schema.json"
      ;;
    *.sensorium-biosignal-stream-descriptor.json)
      echo "$SCHEMAS_DIR/sensorium-biosignal-stream-descriptor.v1.schema.json"
      ;;
    *.sensorium-brainflow-acquisition-scope.json)
      echo "$SCHEMAS_DIR/sensorium-brainflow-acquisition-scope.v1.schema.json"
      ;;
    *.sensorium-brainflow-budget-profile.json)
      echo "$SCHEMAS_DIR/sensorium-brainflow-budget-profile.v1.schema.json"
      ;;
    *.sensorium-brainflow-device-binding.json)
      echo "$SCHEMAS_DIR/sensorium-brainflow-device-binding.v1.schema.json"
      ;;
    *.sensorium-brainflow-instance.json)
      echo "$SCHEMAS_DIR/sensorium-brainflow-instance.v1.schema.json"
      ;;
    *.sensorium-brainflow-lab-observation.json)
      echo "$SCHEMAS_DIR/sensorium-brainflow-lab-observation.v1.schema.json"
      ;;
    *.sensorium-brainflow-model-profile.json)
      echo "$SCHEMAS_DIR/sensorium-brainflow-model-profile.v1.schema.json"
      ;;
    *.sensorium-brainflow-status.json)
      echo "$SCHEMAS_DIR/sensorium-brainflow-status.v1.schema.json"
      ;;
    *.sensorium-brainflow-qualification-tuple.json)
      echo "$SCHEMAS_DIR/sensorium-brainflow-qualification-tuple.v1.schema.json"
      ;;
    *.participant-restriction-source.json|*.participant-restriction-source.*.json)
      echo "$SCHEMAS_DIR/participant-restriction-source.v1.schema.json"
      ;;
    *.participant-restriction-lifecycles.json)
      echo "$SCHEMAS_DIR/participant-restriction-lifecycles.v2.schema.json"
      ;;
    *.responsibility-lifecycle-execution.local.v2.json)
      echo "$SCHEMAS_DIR/responsibility-lifecycle-execution.local.v2.schema.json"
      ;;
    *.participant-restriction-lifecycle-request.json)
      echo "$SCHEMAS_DIR/participant-restriction-lifecycle-request.v2.schema.json"
      ;;
    *.responsibility-effect-receipt-v2.json)
      echo "$SCHEMAS_DIR/responsibility-effect-receipt.v2.schema.json"
      ;;
    *.responsibility-lifecycle-readiness.local.json)
      echo "$SCHEMAS_DIR/responsibility-lifecycle-readiness.local.v1.schema.json"
      ;;
    *.responsibility-policy.json)
      echo "$SCHEMAS_DIR/responsibility-policy.v1.schema.json"
      ;;
    *.responsibility-signed-command.json|*.responsibility-signed-command.*.json)
      echo "$SCHEMAS_DIR/responsibility-signed-command.v1.schema.json"
      ;;
    *.responsibility-command.json|*.responsibility-command.*.json)
      echo "$SCHEMAS_DIR/responsibility-command.v1.schema.json"
      ;;
    *.config-setting-descriptor.json)
      echo "$SCHEMAS_DIR/config-setting-descriptor.v1.schema.json"
      ;;
    *.config-source-binding.json)
      echo "$SCHEMAS_DIR/config-source-binding.v1.schema.json"
      ;;
    *.config-resolution.json)
      echo "$SCHEMAS_DIR/config-resolution.v1.schema.json"
      ;;
    *.config-derivation.json)
      echo "$SCHEMAS_DIR/config-derivation.v1.schema.json"
      ;;
    *.config-describe.request.json)
      echo "$SCHEMAS_DIR/config-describe.request.v1.schema.json"
      ;;
    *.config-describe.response.json)
      echo "$SCHEMAS_DIR/config-describe.response.v1.schema.json"
      ;;
    *.config-explain.request.json)
      echo "$SCHEMAS_DIR/config-explain.request.v1.schema.json"
      ;;
    *.config-explain.response.json)
      echo "$SCHEMAS_DIR/config-explain.response.v1.schema.json"
      ;;
    *.config-change-plan.json)
      echo "$SCHEMAS_DIR/config-change-plan.v1.schema.json"
      ;;
    *.config-change.plan.request.json)
      echo "$SCHEMAS_DIR/config-change.plan.request.v1.schema.json"
      ;;
    *.config-change.plan.response.json)
      echo "$SCHEMAS_DIR/config-change.plan.response.v1.schema.json"
      ;;
    *.config-change.commit.request.json)
      echo "$SCHEMAS_DIR/config-change.commit.request.v1.schema.json"
      ;;
    *.config-change.commit.response.json)
      echo "$SCHEMAS_DIR/config-change.commit.response.v1.schema.json"
      ;;
    *.config-commit-receipt.json)
      echo "$SCHEMAS_DIR/config-commit-receipt.v1.schema.json"
      ;;
    *.config-activation.apply.request.json)
      echo "$SCHEMAS_DIR/config-activation.apply.request.v1.schema.json"
      ;;
    *.config-activation.apply.response.json)
      echo "$SCHEMAS_DIR/config-activation.apply.response.v1.schema.json"
      ;;
    *.config-activation-receipt.json)
      echo "$SCHEMAS_DIR/config-activation-receipt.v1.schema.json"
      ;;
    *.config-launch-snapshot.json)
      echo "$SCHEMAS_DIR/config-launch-snapshot.v1.schema.json"
      ;;
    *.config-offline.request.json)
      echo "$SCHEMAS_DIR/config-offline.request.v1.schema.json"
      ;;
    *.config-offline.response.json)
      echo "$SCHEMAS_DIR/config-offline.response.v1.schema.json"
      ;;
    *.operator-task-binding-sources.json)
      echo "$SCHEMAS_DIR/operator-task-binding-sources.v1.schema.json"
      ;;
    *.operator-task-binding-proposal.json)
      echo "$SCHEMAS_DIR/operator-task-binding-proposal.v1.schema.json"
      ;;
    *.operator-task-binding-maintenance.request.json)
      echo "$SCHEMAS_DIR/operator-task-binding-maintenance.request.v1.schema.json"
      ;;
    *.operator-task-binding-maintenance.response.json)
      echo "$SCHEMAS_DIR/operator-task-binding-maintenance.response.v1.schema.json"
      ;;
    *.operator-task-profile.json)
      echo "$SCHEMAS_DIR/operator-task-profile.v1.schema.json"
      ;;
    *.operator-task-local-binding.json)
      echo "$SCHEMAS_DIR/operator-task-local-binding.v1.schema.json"
      ;;
    *.operator-task-readiness.json)
      echo "$SCHEMAS_DIR/operator-task-readiness.v1.schema.json"
      ;;
    *.operator-task-offer-draft.json)
      echo "$SCHEMAS_DIR/operator-task-offer-draft.v1.schema.json"
      ;;
    *.operator-task-offer-draft.request.json)
      echo "$SCHEMAS_DIR/operator-task-offer-draft.request.v1.schema.json"
      ;;
    *.operator-task-offer-publication.request.json)
      echo "$SCHEMAS_DIR/operator-task-offer-publication.request.v1.schema.json"
      ;;
    *.operator-task-offer-publication.json)
      echo "$SCHEMAS_DIR/operator-task-offer-publication.v1.schema.json"
      ;;
    *.operator-task-order-input.json)
      echo "$SCHEMAS_DIR/operator-task-order-input.v1.schema.json"
      ;;
    *.operator-task-order-inspection.json)
      echo "$SCHEMAS_DIR/operator-task-order-inspection.v1.schema.json"
      ;;
    *.operator-task-order-collection.json)
      echo "$SCHEMAS_DIR/operator-task-order-collection.v1.schema.json"
      ;;
    *.operator-task-order-link.request.json)
      echo "$SCHEMAS_DIR/operator-task-order-link.request.v1.schema.json"
      ;;
    *.operator-task-verified-recipe.json)
      echo "$SCHEMAS_DIR/operator-task-verified-recipe.v1.schema.json"
      ;;
    *.operator-task-recipe-draft.json)
      echo "$SCHEMAS_DIR/operator-task-recipe-draft.v1.schema.json"
      ;;
    *.operator-task-order-complete.request.json)
      echo "$SCHEMAS_DIR/operator-task-order-complete.request.v1.schema.json"
      ;;
    *.operator-task-order-completion.json)
      echo "$SCHEMAS_DIR/operator-task-order-completion.v1.schema.json"
      ;;
    *.operator-task-experiment-candidate.json)
      echo "$SCHEMAS_DIR/operator-task-experiment-candidate.v1.schema.json"
      ;;
    *.operator-task-experiment-draft.json)
      echo "$SCHEMAS_DIR/operator-task-experiment-draft.v1.schema.json"
      ;;
    *.operator-task-experiment-plan.json)
      echo "$SCHEMAS_DIR/operator-task-experiment-plan.v1.schema.json"
      ;;
    *.operator-task-loop-mandate-payload.v1.json)
      echo "$SCHEMAS_DIR/operator-task-loop-mandate-payload.v1.schema.json"
      ;;
    *.operator-task-loop-mandate.v1.json)
      echo "$SCHEMAS_DIR/operator-task-loop-mandate.v1.schema.json"
      ;;
    *.operator-task-delegated-confirmation.v1.json)
      echo "$SCHEMAS_DIR/operator-task-delegated-confirmation.v1.schema.json"
      ;;
    *.operator-task-plan-consent.v1.json)
      echo "$SCHEMAS_DIR/operator-task-plan-consent.v1.schema.json"
      ;;
    *.operator-task-delegation.request.v1.json)
      echo "$SCHEMAS_DIR/operator-task-delegation.request.v1.schema.json"
      ;;
    *.operator-task-delegation-preview.v1.json)
      echo "$SCHEMAS_DIR/operator-task-delegation-preview.v1.schema.json"
      ;;
    *.operator-task-delegation-status.v1.json)
      echo "$SCHEMAS_DIR/operator-task-delegation-status.v1.schema.json"
      ;;
    *.operator-task-verifier.json)
      echo "$SCHEMAS_DIR/operator-task-verifier.v1.schema.json"
      ;;
    *.operator-task-verifier-result.json)
      echo "$SCHEMAS_DIR/operator-task-verifier-result.v1.schema.json"
      ;;
    *.operator-task-verifier-evaluation.json)
      echo "$SCHEMAS_DIR/operator-task-verifier-evaluation.v1.schema.json"
      ;;
    *.operator-task-refusal-corpus.json)
      echo "$SCHEMAS_DIR/operator-task-refusal-corpus.v1.schema.json"
      ;;
    *.operator-task-run-admit.json)
      echo "$SCHEMAS_DIR/operator-task-run-admit.v1.schema.json"
      ;;
    *.operator-task-run-cancel.json)
      echo "$SCHEMAS_DIR/operator-task-run-cancel.v1.schema.json"
      ;;
    *.operator-task-run-status.json)
      echo "$SCHEMAS_DIR/operator-task-run-status.v1.schema.json"
      ;;
    *.operator-task-run-fact.json)
      echo "$SCHEMAS_DIR/operator-task-run-fact.v1.schema.json"
      ;;
    *.operator-task-patch.json)
      echo "$SCHEMAS_DIR/operator-task-patch.v1.schema.json"
      ;;
    *.operator-task-plan-compile.json)
      echo "$SCHEMAS_DIR/operator-task-plan-compile.v1.schema.json"
      ;;
    *.operator-task-patch-receipt.json)
      echo "$SCHEMAS_DIR/operator-task-patch-receipt.v1.schema.json"
      ;;
    *.operator-task-hil-issue.json)
      echo "$SCHEMAS_DIR/operator-task-hil-issue.v1.schema.json"
      ;;
    *.operator-task-hil-status.json)
      echo "$SCHEMAS_DIR/operator-task-hil-status.v1.schema.json"
      ;;
    *.operator-task-hil-request.json)
      echo "$SCHEMAS_DIR/operator-task-hil-request.v1.schema.json"
      ;;
    *.operator-task-hil-answer.json)
      echo "$SCHEMAS_DIR/operator-task-hil-answer.v1.schema.json"
      ;;
    *.operator-task-hil-decision.json)
      echo "$SCHEMAS_DIR/operator-task-hil-decision.v1.schema.json"
      ;;
    *.operator-task-experiment-result.json)
      echo "$SCHEMAS_DIR/operator-task-experiment-result.v1.schema.json"
      ;;
    *.operator-task-conformance-report.json)
      echo "$SCHEMAS_DIR/operator-task-conformance-report.v1.schema.json"
      ;;
    *.operator-task-pack-facts-evidence.json)
      echo "$SCHEMAS_DIR/operator-task-pack-facts-evidence.v1.schema.json"
      ;;
    *.operator-task-pack-conformance-run.json)
      echo "$SCHEMAS_DIR/operator-task-pack-conformance-run.v1.schema.json"
      ;;
    *.operator-task-pack-conformance-run-result.json)
      echo "$SCHEMAS_DIR/operator-task-pack-conformance-run-result.v1.schema.json"
      ;;
    *.operator-task-refusal.json)
      echo "$SCHEMAS_DIR/operator-task-refusal.v1.schema.json"
      ;;
    *.operator-task-binding-preparation.json)
      echo "$SCHEMAS_DIR/operator-task-binding-preparation.v1.schema.json"
      ;;
    *.corpus-authority-epoch.json)
      echo "$SCHEMAS_DIR/corpus-authority-epoch.v1.schema.json"
      ;;
    *.corpus-authority-epoch.*.v1.json|*.corpus-task-pack-candidate-adoption*.v1.json)
      family=$(basename "$1" .json | sed 's/^[^.]*\.//')
      echo "$SCHEMAS_DIR/$family.schema.json"
      ;;
    *.corpus-chair-mandate.json)
      echo "$SCHEMAS_DIR/corpus-chair-mandate.v1.schema.json"
      ;;
    *.operator-task-binding-create.json)
      echo "$SCHEMAS_DIR/operator-task-binding-create.v1.schema.json"
      ;;
    *.operator-task-binding-state.json)
      echo "$SCHEMAS_DIR/operator-task-binding-state.v1.schema.json"
      ;;
    *.operator-task-profile-change.json)
      echo "$SCHEMAS_DIR/operator-task-profile-change.v1.schema.json"
      ;;
    *.operator-task-profile-change-result.json)
      echo "$SCHEMAS_DIR/operator-task-profile-change-result.v1.schema.json"
      ;;
    *.operator-task-binding-emergency-pause.json)
      echo "$SCHEMAS_DIR/operator-task-binding-emergency-pause.v1.schema.json"
      ;;
    *.operator-task-binding-change.json)
      echo "$SCHEMAS_DIR/operator-task-binding-change.v1.schema.json"
      ;;
    *.operator-task-binding-list.json)
      echo "$SCHEMAS_DIR/operator-task-binding-list.v1.schema.json"
      ;;
    *.operator-task-binding-inspection.json)
      echo "$SCHEMAS_DIR/operator-task-binding-inspection.v1.schema.json"
      ;;
    *.middleware-observed-result.v1.json)
      echo "$SCHEMAS_DIR/middleware-observed-result.v1.schema.json"
      ;;
    *.room-live-message.v4.json)
      echo "$SCHEMAS_DIR/room-live-message.v4.schema.json"
      ;;
    *.room-inference-assertion.v1.json)
      echo "$SCHEMAS_DIR/room-inference-assertion.v1.schema.json"
      ;;
    *.corpus-agent-answer-draft.v2.json)
      echo "$SCHEMAS_DIR/corpus-agent-answer-draft.v2.schema.json"
      ;;
    *.service-order-result.v2.json)
      echo "$SCHEMAS_DIR/service-order-result.v2.schema.json"
      ;;
    *.service-dispatch-result.v2.json)
      echo "$SCHEMAS_DIR/service-dispatch-result.v2.schema.json"
      ;;
    *.service-order.result.prepare.request.v1.json)
      echo "$SCHEMAS_DIR/service-order.result.prepare.request.v1.schema.json"
      ;;
    *.inference-policy.evaluate.request.v1.json)
      echo "$SCHEMAS_DIR/inference-policy.evaluate.request.v1.schema.json"
      ;;
    *.inference-policy.evaluate.response.v1.json)
      echo "$SCHEMAS_DIR/inference-policy.evaluate.response.v1.schema.json"
      ;;
    *.inference-consumption-policy.v1.json)
      echo "$SCHEMAS_DIR/inference-consumption-policy.v1.schema.json"
      ;;
    *.inquirium.assistant.disclosure.v1.json)
      echo "$SCHEMAS_DIR/inquirium.assistant.disclosure.v1.schema.json"
      ;;
    *.inquirium.assistant.turn.request.v2.json)
      echo "$SCHEMAS_DIR/inquirium.assistant.turn.request.v2.schema.json"
      ;;
    *.agent-supplied-input-manifest.v1.json)
      echo "$SCHEMAS_DIR/agent.supplied-input-manifest.v1.schema.json"
      ;;
    *.agent-passage-input-manifest.v1.json)
      echo "$SCHEMAS_DIR/agent.passage-input-manifest.v1.schema.json"
      ;;
    *.agent.controller-execution-provenance.v1.json)
      echo "$SCHEMAS_DIR/agent.controller-execution-provenance.v1.schema.json"
      ;;
    *.communication-boundary-registry.json)
      echo "$SCHEMAS_DIR/communication-boundary-registry.v1.schema.json"
      ;;
    *.component-communication-observation.json)
      echo "$SCHEMAS_DIR/component-communication-observation.v1.schema.json"
      ;;
    *.component-communication-report.json)
      echo "$SCHEMAS_DIR/component-communication-report.v1.schema.json"
      ;;
    *.component-trace-policy.json)
      echo "$SCHEMAS_DIR/component-trace-policy.v1.schema.json"
      ;;
    *.component-trace-session.json)
      echo "$SCHEMAS_DIR/component-trace-session.v1.schema.json"
      ;;
    *.component-trace-gap.json)
      echo "$SCHEMAS_DIR/component-trace-gap.v1.schema.json"
      ;;
    *.component-trace-record.json)
      echo "$SCHEMAS_DIR/component-trace-record.v1.schema.json"
      ;;
    *.component-trace-manifest.json)
      echo "$SCHEMAS_DIR/component-trace-manifest.v1.schema.json"
      ;;
    *.component-trace-recording-list.json)
      echo "$SCHEMAS_DIR/component-trace-recording-list.v1.schema.json"
      ;;
    *.component-trace-read-model.json)
      echo "$SCHEMAS_DIR/component-trace-read-model.v1.schema.json"
      ;;
    *.learning-outcome.json)
      echo "$SCHEMAS_DIR/learning-outcome.v1.schema.json"
      ;;
    *.curation-decision.json)
      echo "$SCHEMAS_DIR/curation-decision.v1.schema.json"
      ;;
    *.corpus-entry.json)
      echo "$SCHEMAS_DIR/corpus-entry.v1.schema.json"
      ;;
    *.classification.json)
      echo "$SCHEMAS_DIR/classification.v1.schema.json"
      ;;
    *.memarium-host-api.json)
      echo "$SCHEMAS_DIR/memarium-host-api.v1.schema.json"
      ;;
    *.memarium-fact-rumor-link.v1.json) echo "$SCHEMAS_DIR/memarium-fact-rumor-link.v1.schema.json" ;;
    *.memarium-personal-record.v1.json) echo "$SCHEMAS_DIR/memarium-personal-record.v1.schema.json" ;;
    *.memarium-blob.json)
      echo "$SCHEMAS_DIR/memarium-blob.v1.schema.json"
      ;;
    *.artifact-delivery-envelope.json)
      echo "$SCHEMAS_DIR/artifact-delivery-envelope.v1.schema.json"
      ;;
    *.artifact-delivery-retain-request.json)
      echo "$SCHEMAS_DIR/artifact-delivery-retain-request.v1.schema.json"
      ;;
    *.artifact-delivery-retain-result.json)
      echo "$SCHEMAS_DIR/artifact-delivery-retain-result.v1.schema.json"
      ;;
    *.artifact-delivery-result.json)
      echo "$SCHEMAS_DIR/artifact-delivery-result.v1.schema.json"
      ;;
    *.artifact-delivery-reconcile.local.v1.json)
      echo "$SCHEMAS_DIR/artifact-delivery-reconcile.local.v1.schema.json"
      ;;
    *.messaging-push-settle.local.v1.json)
      echo "$SCHEMAS_DIR/messaging-push-settle.local.v1.schema.json"
      ;;
    *.messaging-push-settlement.local.v1.json)
      echo "$SCHEMAS_DIR/messaging-push-settlement.local.v1.schema.json"
      ;;
    *.messaging-admission-identity.v1.json)
      echo "$SCHEMAS_DIR/messaging-admission-identity.v1.schema.json"
      ;;
    *.messaging-push-check.local.v1.json)
      echo "$SCHEMAS_DIR/messaging-push-check.local.v1.schema.json"
      ;;
    *.artifact-delivery-reconciliation.local.v1.json)
      echo "$SCHEMAS_DIR/artifact-delivery-reconciliation.local.v1.schema.json"
      ;;
    *.artifact-delivery-status.json)
      echo "$SCHEMAS_DIR/artifact-delivery-status.v1.schema.json"
      ;;
    *.artifact-object-pointer.json)
      echo "$SCHEMAS_DIR/artifact-object-pointer.v1.schema.json"
      ;;
    *.portable-artifact-package.json)
      echo "$SCHEMAS_DIR/portable-artifact-package.v1.schema.json"
      ;;
    *.artifact-source.json)
      echo "$SCHEMAS_DIR/artifact-source.v1.schema.json"
      ;;
    *.artifact-extraction-profile.json)
      echo "$SCHEMAS_DIR/artifact-extraction-profile.v1.schema.json"
      ;;
    *.artifact-location-advice.json)
      echo "$SCHEMAS_DIR/artifact-location-advice.v1.schema.json"
      ;;
    *.artifact-acquisition-record.json)
      echo "$SCHEMAS_DIR/artifact-acquisition-record.v1.schema.json"
      ;;
    *.middleware-channel-hello.json)
      echo "$SCHEMAS_DIR/middleware-channel-hello.v1.schema.json"
      ;;
    *.middleware-channel-accepted.json)
      echo "$SCHEMAS_DIR/middleware-channel-accepted.v1.schema.json"
      ;;
    *.middleware-channel-frame.json)
      echo "$SCHEMAS_DIR/middleware-channel-frame.v1.schema.json"
      ;;
    *.middleware-channel-host-capability-call.json)
      echo "$SCHEMAS_DIR/middleware-channel-host-capability-call.v1.schema.json"
      ;;
    *.middleware-channel-call-result.json)
      echo "$SCHEMAS_DIR/middleware-channel-call-result.v1.schema.json"
      ;;
    *.middleware-channel-request-cancel.json)
      echo "$SCHEMAS_DIR/middleware-channel-request-cancel.v1.schema.json"
      ;;
    *.middleware-channel-heartbeat.json)
      echo "$SCHEMAS_DIR/middleware-channel-heartbeat.v1.schema.json"
      ;;
    *.middleware-channel-session-shutdown.json)
      echo "$SCHEMAS_DIR/middleware-channel-session-shutdown.v1.schema.json"
      ;;
    *.middleware-component-contract.json)
      echo "$SCHEMAS_DIR/middleware-component-contract.v1.schema.json"
      ;;
    *.package-capability-contract.json)
      echo "$SCHEMAS_DIR/package-capability-contract.v1.schema.json"
      ;;
    *.package-capability-declaration.json)
      echo "$SCHEMAS_DIR/package-capability-declaration.v1.schema.json"
      ;;
    *.package-capability-invoke.json)
      echo "$SCHEMAS_DIR/package-capability-invoke.v1.schema.json"
      ;;
    *.package-capability-invoke-result.json)
      echo "$SCHEMAS_DIR/package-capability-invoke-result.v1.schema.json"
      ;;
    *.package-capability-status-request.json)
      echo "$SCHEMAS_DIR/package-capability-status.request.v1.schema.json"
      ;;
    *.package-capability-status-response.json)
      echo "$SCHEMAS_DIR/package-capability-status.response.v1.schema.json"
      ;;
    *.package-capability-reconciliation-evidence.json)
      echo "$SCHEMAS_DIR/package-capability-reconciliation-evidence.v1.schema.json"
      ;;
    *.package-capability-invocation.json)
      echo "$SCHEMAS_DIR/package-capability-invocation.v1.schema.json"
      ;;
    *.package-capability-view.json)
      echo "$SCHEMAS_DIR/package-capability-view.v1.schema.json"
      ;;
    *.package-capability-diagnostic.json)
      echo "$SCHEMAS_DIR/package-capability-diagnostic.v1.schema.json"
      ;;
    *.middleware-module-http-request.json)
      echo "$SCHEMAS_DIR/middleware-module-http-request.v1.schema.json"
      ;;
    *.middleware-module-http-response.json)
      echo "$SCHEMAS_DIR/middleware-module-http-response.v1.schema.json"
      ;;
    *.deferred-operation.json)
      echo "$SCHEMAS_DIR/deferred-operation.v1.schema.json"
      ;;
    *.deferred-operation-status.json)
      echo "$SCHEMAS_DIR/deferred-operation-status.v1.schema.json"
      ;;
    *.causal-context.json)
      echo "$SCHEMAS_DIR/causal-context.v1.schema.json"
      ;;
    *.execution-receipt.json)
      echo "$SCHEMAS_DIR/execution-receipt.v1.schema.json"
      ;;
    *.replication-summary.json)
      echo "$SCHEMAS_DIR/replication-summary.v1.schema.json"
      ;;
    *.replication-delta-request.json)
      echo "$SCHEMAS_DIR/replication-delta-request.v1.schema.json"
      ;;
    *.replication-delta-batch.json)
      echo "$SCHEMAS_DIR/replication-delta-batch.v1.schema.json"
      ;;
    *.replication-apply-report.json)
      echo "$SCHEMAS_DIR/replication-apply-report.v1.schema.json"
      ;;
    *.scoped-claim-request.json)
      echo "$SCHEMAS_DIR/scoped-claim-request.v1.schema.json"
      ;;
    *.scoped-claim-presentation.json)
      echo "$SCHEMAS_DIR/scoped-claim-presentation.v1.schema.json"
      ;;
    *.scoped-claim-type-registry.json)
      echo "$SCHEMAS_DIR/scoped-claim-type-registry.v1.schema.json"
      ;;
    *.trace-event.json)
      echo "$SCHEMAS_DIR/trace-event.v1.schema.json"
      ;;
    *.trace-link.json)
      echo "$SCHEMAS_DIR/trace-link.v1.schema.json"
      ;;
    *.orbiplex-acceptance-storage-policy.json)
      echo "$SCHEMAS_DIR/orbiplex-acceptance-storage-policy.v1.schema.json"
      ;;
    *.orbiplex-acceptance-topology.json)
      echo "$SCHEMAS_DIR/orbiplex-acceptance-topology.v1.schema.json"
      ;;
    *.federation-scenario.json)
      echo "$SCHEMAS_DIR/federation-scenario.v1.schema.json"
      ;;
    *.federation-node.json)
      echo "$SCHEMAS_DIR/federation-node.v1.schema.json"
      ;;
    *.federation-run.json)
      echo "$SCHEMAS_DIR/federation-run.v1.schema.json"
      ;;
    *.interaction-broker-watch.json)
      echo "$SCHEMAS_DIR/interaction-broker-watch.v1.schema.json"
      ;;
    *.interaction-broker-wait.request.json)
      echo "$SCHEMAS_DIR/interaction-broker-wait.request.v1.schema.json"
      ;;
    *.interaction-broker-wait.outcome.json)
      echo "$SCHEMAS_DIR/interaction-broker-wait.outcome.v1.schema.json"
      ;;
    *.interaction-broker-probe.json)
      echo "$SCHEMAS_DIR/interaction-broker-probe.v1.schema.json"
      ;;
    *.sensorium-relative-path-address.json)
      echo "$SCHEMAS_DIR/sensorium-relative-path-address.v1.schema.json"
      ;;
    *.sensorium-command-profile.json)
      echo "$SCHEMAS_DIR/sensorium-command-profile.v1.schema.json"
      ;;
    *.sensorium-patch-policy.json)
      echo "$SCHEMAS_DIR/sensorium-patch-policy.v1.schema.json"
      ;;
    *.sensorium-action-semantics.json)
      echo "$SCHEMAS_DIR/sensorium-action-semantics.v1.schema.json"
      ;;
    *.sensorium-command-intent.json)
      echo "$SCHEMAS_DIR/sensorium-command-intent.v1.schema.json"
      ;;
    *.sensorium-pty-resource-caps.json)
      echo "$SCHEMAS_DIR/sensorium-pty-resource-caps.v1.schema.json"
      ;;
    *.sensorium-workbench-environment.json)
      echo "$SCHEMAS_DIR/sensorium-workbench-environment.v1.schema.json"
      ;;
    *.sensorium-operational-context.json)
      echo "$SCHEMAS_DIR/sensorium-operational-context.v1.schema.json"
      ;;
    *.bounded-http-fetch-request.json)
      echo "$SCHEMAS_DIR/bounded-http-fetch-request.v1.schema.json"
      ;;
    *.bounded-http-fetch-result.json)
      echo "$SCHEMAS_DIR/bounded-http-fetch-result.v1.schema.json"
      ;;
    *.bounded-http-fetch-artifact-read-request.json)
      echo "$SCHEMAS_DIR/bounded-http-fetch-artifact-read-request.v1.schema.json"
      ;;
    *.bounded-http-fetch-artifact-read-result.json)
      echo "$SCHEMAS_DIR/bounded-http-fetch-artifact-read-result.v1.schema.json"
      ;;
    *.bounded-http-fetch-error-codes.json)
      echo "$SCHEMAS_DIR/bounded-http-fetch-error-codes.v1.schema.json"
      ;;
    *.bounded-http-fetch-operator-snapshot.json)
      echo "$SCHEMAS_DIR/bounded-http-fetch-operator-snapshot.v1.schema.json"
      ;;
    *.limit-classification.json)
      echo "$SCHEMAS_DIR/limit-classification.v1.schema.json"
      ;;
    *.enum-classification.json)
      echo "$SCHEMAS_DIR/enum-classification.v1.schema.json"
      ;;
    *.dispatch-classification.json)
      echo "$SCHEMAS_DIR/dispatch-classification.v1.schema.json"
      ;;
    *.semantic-registry-binding.json)
      echo "$SCHEMAS_DIR/semantic-registry-binding.v1.schema.json"
      ;;
    *.semantic-registry-inspection.json)
      echo "$SCHEMAS_DIR/semantic-registry-inspection.v1.schema.json"
      ;;
    *.dator-dispatch-entry.json)
      echo "$SCHEMAS_DIR/dator-dispatch-entry.v1.schema.json"
      ;;
    *.corpus-semantic-entry.json)
      echo "$SCHEMAS_DIR/corpus-semantic-entry.v1.schema.json"
      ;;
    *.corpus-thematic-profile.v1.json)
      echo "$SCHEMAS_DIR/corpus-thematic-profile.v1.schema.json"
      ;;
    *.arca-strategy-entry.json)
      echo "$SCHEMAS_DIR/arca-strategy-entry.v1.schema.json"
      ;;
    *.agent-semantic-entry.json)
      echo "$SCHEMAS_DIR/agent-semantic-entry.v1.schema.json"
      ;;
    *.agent.inference-flow-binding.json)
      echo "$SCHEMAS_DIR/agent.inference-flow-binding.v1.schema.json"
      ;;
    *.agent.inference-flow-inspection.json)
      echo "$SCHEMAS_DIR/agent.inference-flow-inspection.v1.schema.json"
      ;;
    *.agent.inference-passage-input.json)
      echo "$SCHEMAS_DIR/agent.inference-passage-input.v1.schema.json"
      ;;
    *.agent.inference-passage-invoke.json)
      echo "$SCHEMAS_DIR/agent.inference-passage-invoke.v1.schema.json"
      ;;
    *.agent.inference-passage-product.json)
      echo "$SCHEMAS_DIR/agent.inference-passage-product.v1.schema.json"
      ;;
    *.agent.inference-terminal-selection.json)
      echo "$SCHEMAS_DIR/agent.inference-terminal-selection.v1.schema.json"
      ;;
    *.agent.inference-passage-trace.json)
      echo "$SCHEMAS_DIR/agent.inference-passage-trace.v1.schema.json"
      ;;
    *.agent.external-runtime.profile.json)
      echo "$SCHEMAS_DIR/agent.external-runtime.profile.v1.schema.json"
      ;;
    *.agent.external-runtime.binding.json)
      echo "$SCHEMAS_DIR/agent.external-runtime.binding.v1.schema.json"
      ;;
    *.agent.external-runtime.turn-request.json)
      echo "$SCHEMAS_DIR/agent.external-runtime.turn-request.v1.schema.json"
      ;;
    *.agent.external-runtime.event.json)
      echo "$SCHEMAS_DIR/agent.external-runtime.event.v1.schema.json"
      ;;
    *.agent.external-runtime.product.json)
      echo "$SCHEMAS_DIR/agent.external-runtime.product.v1.schema.json"
      ;;
    *.agent.external-runtime.turn-outcome.json)
      echo "$SCHEMAS_DIR/agent.external-runtime.turn-outcome.v1.schema.json"
      ;;
    *.inference-provider-registry.v1.json)
      echo "$SCHEMAS_DIR/inference-provider-registry.v1.schema.json"
      ;;
    *.inference-execution-posture.json)
      echo "$SCHEMAS_DIR/inference-execution-posture.v1.schema.json"
      ;;
    *.inference-provenance-dag.v1.json)
      echo "$SCHEMAS_DIR/inference-provenance-dag.v1.schema.json"
      ;;
    *.inference-execution-provenance.json)
      echo "$SCHEMAS_DIR/inference-execution-provenance.v1.schema.json"
      ;;
    *.inquirium-operation-descriptor.json)
      echo "$SCHEMAS_DIR/inquirium-operation-descriptor.v1.schema.json"
      ;;
    *.dator.dispatch-entry-deactivation-result.json)
      echo "$SCHEMAS_DIR/dator.dispatch-entry-deactivation-result.v1.schema.json"
      ;;
    *.dator.dispatch-entry-deactivation.json)
      echo "$SCHEMAS_DIR/dator.dispatch-entry-deactivation.v1.schema.json"
      ;;
    *.inquirium-resource-profile.json)
      echo "$SCHEMAS_DIR/inquirium-resource-profile.v1.schema.json"
      ;;
    *.inquirium-federated-resource-profile.json)
      echo "$SCHEMAS_DIR/inquirium-federated-resource-profile.v1.schema.json"
      ;;
    *.operator-resource-envelope-revocation.json)
      echo "$SCHEMAS_DIR/operator-resource-envelope-revocation.v1.schema.json"
      ;;
    *.operator-resource-envelope.json)
      echo "$SCHEMAS_DIR/operator-resource-envelope.v1.schema.json"
      ;;
    *.capability-derived.json)
      echo "$SCHEMAS_DIR/capability-derived.v1.schema.json"
      ;;
    *.operator-guard-hook.json)
      echo "$SCHEMAS_DIR/operator-guard-hook.v1.schema.json"
      ;;
    *.operator-attention-budget.json)
      echo "$SCHEMAS_DIR/operator-attention-budget.v1.schema.json"
      ;;
    *.federated-envelope-declaration.v2.json)
      echo "$SCHEMAS_DIR/federated-envelope-declaration.v2.schema.json"
      ;;
    *.federated-envelope-declaration.json)
      echo "$SCHEMAS_DIR/federated-envelope-declaration.v1.schema.json"
      ;;
    *.node-extension-federation-publication.json)
      echo "$SCHEMAS_DIR/node-extension-federation-publication.v1.schema.json"
      ;;
    *.node-extension-posture-evaluation.json)
      echo "$SCHEMAS_DIR/node-extension-posture-evaluation.v1.schema.json"
      ;;
    *.node-extension-posture.json)
      echo "$SCHEMAS_DIR/node-extension-posture.v1.schema.json"
      ;;
    *.sensorium-web-source.json)
      echo "$SCHEMAS_DIR/sensorium-web-source.v1.schema.json"
      ;;
    *.sensorium-web-extraction-request.json)
      echo "$SCHEMAS_DIR/sensorium-web-extraction-request.v1.schema.json"
      ;;
    *.sensorium-web-document-blocks.json)
      echo "$SCHEMAS_DIR/sensorium-web-document-blocks.v1.schema.json"
      ;;
    *.sensorium-web-extraction-result.json)
      echo "$SCHEMAS_DIR/sensorium-web-extraction-result.v1.schema.json"
      ;;
    *.sensorium-web-document-snapshot.json)
      echo "$SCHEMAS_DIR/sensorium-web-document-snapshot.v1.schema.json"
      ;;
    *.sensorium-web-durable-source.json)
      echo "$SCHEMAS_DIR/sensorium-web-durable-source.v1.schema.json"
      ;;
    *.sensorium-web-refresh-claim.json)
      echo "$SCHEMAS_DIR/sensorium-web-refresh-claim.v1.schema.json"
      ;;
    *.sensorium-web-refresh-status.json)
      echo "$SCHEMAS_DIR/sensorium-web-refresh-status.v1.schema.json"
      ;;
    *.sensorium-web-refresh-sweep.json)
      echo "$SCHEMAS_DIR/sensorium-web-refresh-sweep.v1.schema.json"
      ;;
    *.sensorium-web-refresh-sweep-outcome.json)
      echo "$SCHEMAS_DIR/sensorium-web-refresh-sweep-outcome.v1.schema.json"
      ;;
    *.sensorium-web-operator-snapshot.json)
      echo "$SCHEMAS_DIR/sensorium-web-operator-snapshot.v1.schema.json"
      ;;
    *.sensorium-web-latest-state.json)
      echo "$SCHEMAS_DIR/sensorium-web-latest-state.v1.schema.json"
      ;;
    *.sensorium-interface-descriptor.json)
      echo "$SCHEMAS_DIR/sensorium-interface-descriptor.v1.schema.json"
      ;;
    *.sensorium-interface-status.json)
      echo "$SCHEMAS_DIR/sensorium-interface-status.v1.schema.json"
      ;;
    *.sensorium-interface-frame.json)
      echo "$SCHEMAS_DIR/sensorium-interface-frame.v1.schema.json"
      ;;
    *.sensorium-interface-read-request.json)
      echo "$SCHEMAS_DIR/sensorium-interface-read-request.v1.schema.json"
      ;;
    *.sensorium-interface-read-result.json)
      echo "$SCHEMAS_DIR/sensorium-interface-read-result.v1.schema.json"
      ;;
    *.sensorium-interface-remote-feed-request.json)
      echo "$SCHEMAS_DIR/sensorium-interface-remote-feed-request.v1.schema.json"
      ;;
    *.sensorium-interface-subscribe-request.json)
      echo "$SCHEMAS_DIR/sensorium-interface-subscribe-request.v1.schema.json"
      ;;
    *.sensorium-interface-subscription-status.json)
      echo "$SCHEMAS_DIR/sensorium-interface-subscription-status.v1.schema.json"
      ;;
    *.sensorium-interface-subscription-command.json)
      echo "$SCHEMAS_DIR/sensorium-interface-subscription-command.v1.schema.json"
      ;;
    *.sensorium-terminal-session.json)
      echo "$SCHEMAS_DIR/sensorium-terminal-session.v1.schema.json"
      ;;
    *.sensorium-terminal-command.json)
      echo "$SCHEMAS_DIR/sensorium-terminal-command.v1.schema.json"
      ;;
    *.sensorium-terminal-input.json)
      echo "$SCHEMAS_DIR/sensorium-terminal-input.v1.schema.json"
      ;;
    *.sensorium-terminal-event.json)
      echo "$SCHEMAS_DIR/sensorium-terminal-event.v1.schema.json"
      ;;
    *.sensorium-terminal-screen-snapshot.json)
      echo "$SCHEMAS_DIR/sensorium-terminal-screen-snapshot.v1.schema.json"
      ;;
    *.sensorium-file-snapshot.json)
      echo "$SCHEMAS_DIR/sensorium-file-snapshot.v1.schema.json"
      ;;
    *.sensorium-file-read-result.json)
      echo "$SCHEMAS_DIR/sensorium-file-read-result.v1.schema.json"
      ;;
    *.sensorium-workbench-patch.json)
      echo "$SCHEMAS_DIR/sensorium-workbench-patch.v1.schema.json"
      ;;
    *.sensorium-workbench-patch-apply-result.json)
      echo "$SCHEMAS_DIR/sensorium-workbench-patch-apply-result.v1.schema.json"
      ;;
    *.sensorium-workbench-patch-stage-result.json)
      echo "$SCHEMAS_DIR/sensorium-workbench-patch-stage-result.v1.schema.json"
      ;;
    *.sensorium-workbench-process-run-result.json)
      echo "$SCHEMAS_DIR/sensorium-workbench-process-run-result.v1.schema.json"
      ;;
    *.sensorium-workbench-patch-install-result.json)
      echo "$SCHEMAS_DIR/sensorium-workbench-patch-install-result.v1.schema.json"
      ;;
    *.sensorium-workbench-instance.json)
      echo "$SCHEMAS_DIR/sensorium-workbench-instance.v1.schema.json"
      ;;
    *.sensorium-workbench-outcome.json)
      echo "$SCHEMAS_DIR/sensorium-workbench-outcome.v1.schema.json"
      ;;
    *.sensorium-os.action-catalog-sidecar.json)
      echo "$SCHEMAS_DIR/sensorium-os.action-catalog-sidecar.v1.schema.json"
      ;;
    *.sensorium-actuation.bridge.request.json)
      echo "$SCHEMAS_DIR/sensorium-actuation.bridge.request.v1.schema.json"
      ;;
    *.sensorium-actuation.bridge.response.json)
      echo "$SCHEMAS_DIR/sensorium-actuation.bridge.response.v1.schema.json"
      ;;
    *.sensorium-virt-workspace-export.json)
      echo "$SCHEMAS_DIR/sensorium-virt-workspace-export.v1.schema.json"
      ;;
    *.sensorium-virt-export-result.json)
      echo "$SCHEMAS_DIR/sensorium-virt-export-result.v1.schema.json"
      ;;
    *.sensorium-virt-teardown-result.json)
      echo "$SCHEMAS_DIR/sensorium-virt-teardown-result.v1.schema.json"
      ;;
    *.sensorium-virt-backend-capabilities.json)
      echo "$SCHEMAS_DIR/sensorium-virt-backend-capabilities.v1.schema.json"
      ;;
    *.sensorium-virt-environment-plan.json)
      echo "$SCHEMAS_DIR/sensorium-virt-environment-plan.v1.schema.json"
      ;;
    *.sensorium-virt-image-manifest.json)
      echo "$SCHEMAS_DIR/sensorium-virt-image-manifest.v1.schema.json"
      ;;
    *.sensorium-virt-prepared-system.json)
      echo "$SCHEMAS_DIR/sensorium-virt-prepared-system.v1.schema.json"
      ;;
    *.sensorium-interface-actuation-descriptor.json)
      echo "$SCHEMAS_DIR/sensorium-interface-actuation-descriptor.v1.schema.json"
      ;;
    *.sensorium-virt-recovery-record.json)
      echo "$SCHEMAS_DIR/sensorium-virt-recovery-record.v1.schema.json"
      ;;
    *.sensorium-virt-guest-frame.json)
      echo "$SCHEMAS_DIR/sensorium-virt-guest-frame.v1.schema.json"
      ;;
    *.sensorium-virt-host-request.json)
      echo "$SCHEMAS_DIR/sensorium-virt.host.request.v1.schema.json"
      ;;
    *.sensorium-virt-vfkit-deployment-report.json)
      echo "$SCHEMAS_DIR/sensorium-virt-vfkit-deployment-report.v1.schema.json"
      ;;
    *.sensorium-virt-cloud-hypervisor-deployment-report.json)
      echo "$SCHEMAS_DIR/sensorium-virt-cloud-hypervisor-deployment-report.v1.schema.json"
      ;;
    *.story-012-vfkit-full-system-report.json)
      echo "$SCHEMAS_DIR/story-012-vfkit-full-system-report.v1.schema.json"
      ;;
    *.story-012-cloud-hypervisor-full-system-report.json)
      echo "$SCHEMAS_DIR/story-012-cloud-hypervisor-full-system-report.v1.schema.json"
      ;;
    *.story-012-powerdns-full-system-report.json)
      echo "$SCHEMAS_DIR/story-012-powerdns-full-system-report.v1.schema.json"
      ;;
    *.story-012-powerdns-critique-gated-full-system-report.json)
      echo "$SCHEMAS_DIR/story-012-powerdns-critique-gated-full-system-report.v1.schema.json"
      ;;
    *.story-012-powerdns-discovery-full-system-report.json)
      echo "$SCHEMAS_DIR/story-012-powerdns-discovery-full-system-report.v1.schema.json"
      ;;
    *.story-012-delegated-adaptive-executor-profile.json)
      echo "$SCHEMAS_DIR/story-012-delegated-adaptive-executor-profile.v1.schema.json"
      ;;
    *.story-012-delegated-adaptive-executor-report.v2.json)
      echo "$SCHEMAS_DIR/story-012-delegated-adaptive-executor-report.v2.schema.json"
      ;;
    *.story-012-delegated-adaptive-executor-report.json)
      echo "$SCHEMAS_DIR/story-012-delegated-adaptive-executor-report.v1.schema.json"
      ;;
    *.sensorium-workbench-tool-request.json)
      echo "$SCHEMAS_DIR/sensorium-workbench-tool-request.v1.schema.json"
      ;;
    *.inac-control.json)
      echo "$SCHEMAS_DIR/inac-control.v1.schema.json"
      ;;
    *.inquirium.adapter.response.json)
      echo "$SCHEMAS_DIR/inquirium.adapter.response.v1.schema.json"
      ;;
    *.inquirium.model-package.provider-key-endorsement.json)
      echo "$SCHEMAS_DIR/inquirium.model-package.provider-key-endorsement.v1.schema.json"
      ;;
    *.inquirium.local-model-acceptance-report.json)
      echo "$SCHEMAS_DIR/inquirium.local-model-acceptance-report.v1.schema.json"
      ;;
    *.nse-hook-offer.json)
      echo "$SCHEMAS_DIR/nse-hook-offer.v1.schema.json"
      ;;
    *.daemon.nse-offer-resolution-trace.json)
      echo "$SCHEMAS_DIR/daemon.nse-offer-resolution-trace.v1.schema.json"
      ;;
    *.nse-hook-decision.json)
      echo "$SCHEMAS_DIR/nse-hook-decision.v1.schema.json"
      ;;
    *.nse-policy-table.json)
      echo "$SCHEMAS_DIR/nse-policy-table.v1.schema.json"
      ;;
    *.nse-select-turn-order-table.json)
      echo "$SCHEMAS_DIR/nse-select-turn-order-table.v1.schema.json"
      ;;
    *.nse-middleware-evidence.json)
      echo "$SCHEMAS_DIR/nse-middleware-evidence.v1.schema.json"
      ;;
    *.operator-experiment-package.json)
      echo "$SCHEMAS_DIR/operator-experiment-package.v1.schema.json"
      ;;
    *.operator-extension-activation.json)
      echo "$SCHEMAS_DIR/operator-extension-activation.v1.schema.json"
      ;;
    *.operator-extension-session-activation.json)
      echo "$SCHEMAS_DIR/operator-extension-session-activation.v1.schema.json"
      ;;
    *.operator-extension-session-deactivation.json)
      echo "$SCHEMAS_DIR/operator-extension-session-deactivation.v1.schema.json"
      ;;
    *.operator-extension-safe-mode-action.json)
      echo "$SCHEMAS_DIR/operator-extension-safe-mode-action.v1.schema.json"
      ;;
    *.operator-extension-transition.json)
      echo "$SCHEMAS_DIR/operator-extension-transition.v1.schema.json"
      ;;
    *.operator-extension-revocation.json)
      echo "$SCHEMAS_DIR/operator-extension-revocation.v1.schema.json"
      ;;
    *.operator-extension-conformance-report.json)
      echo "$SCHEMAS_DIR/operator-extension-conformance-report.v1.schema.json"
      ;;
    *.operator-extension-conformance-run.json)
      echo "$SCHEMAS_DIR/operator-extension-conformance-run.v1.schema.json"
      ;;
    *.operator-extension-conformance-run-result.json)
      echo "$SCHEMAS_DIR/operator-extension-conformance-run-result.v1.schema.json"
      ;;
    *.operator-extension-loose-import.json)
      echo "$SCHEMAS_DIR/operator-extension-loose-import.v1.schema.json"
      ;;
    *.operator-extension-import-receipt.json)
      echo "$SCHEMAS_DIR/operator-extension-import-receipt.v1.schema.json"
      ;;
    *.operator-extension-inspection.json)
      echo "$SCHEMAS_DIR/operator-extension-inspection.v1.schema.json"
      ;;
    *.operator-effective-policy-inspection-input.json)
      echo "$SCHEMAS_DIR/operator-effective-policy-inspection-input.v1.schema.json"
      ;;
    *.operator-effective-policy-inspection.json)
      echo "$SCHEMAS_DIR/operator-effective-policy-inspection.v1.schema.json"
      ;;
    *.operator-extension-refusal-code.json)
      echo "$SCHEMAS_DIR/operator-extension-refusal-code.v1.schema.json"
      ;;
    *.operator-extension-refusal.json)
      echo "$SCHEMAS_DIR/operator-extension-refusal.v1.schema.json"
      ;;
    *.training-job.json)
      echo "$SCHEMAS_DIR/training-job.v1.schema.json"
      ;;
    *.eval-report.json)
      echo "$SCHEMAS_DIR/eval-report.v1.schema.json"
      ;;
    *.adapter-artifact.json)
      echo "$SCHEMAS_DIR/adapter-artifact.v1.schema.json"
      ;;
    *.agora-record.json)
      echo "$SCHEMAS_DIR/agora-record.v1.schema.json"
      ;;
    *.agora-query-attestation.json)
      echo "$SCHEMAS_DIR/agora-query-attestation.v1.schema.json"
      ;;
    *.agora-authority-policy.json)
      echo "$SCHEMAS_DIR/agora-authority-policy.v1.schema.json"
      ;;
    *.agora-public-rejection.json)
      echo "$SCHEMAS_DIR/agora-public-rejection.v1.schema.json"
      ;;
    *.reputation-snapshot.json)
      echo "$SCHEMAS_DIR/reputation-snapshot.v1.schema.json"
      ;;
    *.org-custody-policy.json)
      echo "$SCHEMAS_DIR/org-custody-policy.v1.schema.json"
      ;;
    *.org-custody-decision.json)
      echo "$SCHEMAS_DIR/org-custody-decision.v1.schema.json"
      ;;
    *.resource-ref.json)
      echo "$SCHEMAS_DIR/resource-ref.v1.schema.json"
      ;;
    *.assessment-exposure-profile.json)
      echo "$SCHEMAS_DIR/assessment-exposure-profile.v1.schema.json"
      ;;
    *.assessment-exposure-fact.json)
      echo "$SCHEMAS_DIR/assessment-exposure-fact.v1.schema.json"
      ;;
    *.assessment-exposure-command.json)
      echo "$SCHEMAS_DIR/assessment-exposure-command.v1.schema.json"
      ;;
    *.resource-assessment-view.json)
      echo "$SCHEMAS_DIR/resource-assessment-view.v1.schema.json"
      ;;
    *.resource-opinion.json)
      echo "$SCHEMAS_DIR/resource-opinion.v1.schema.json"
      ;;
    *.public-gossip.json)
      echo "$SCHEMAS_DIR/public-gossip.v1.schema.json"
      ;;
    *.moderation-marker.json)
      echo "$SCHEMAS_DIR/moderation-marker.v1.schema.json"
      ;;
    *.comment-thread-policy.json)
      echo "$SCHEMAS_DIR/comment-thread-policy.v1.schema.json"
      ;;
    *.contact-claim.json)
      echo "$SCHEMAS_DIR/contact-claim.v1.schema.json"
      ;;
    *.contact-lookup-result.json)
      echo "$SCHEMAS_DIR/contact-lookup-result.v1.schema.json"
      ;;
    *.contact-request.json)
      echo "$SCHEMAS_DIR/contact-request.v1.schema.json"
      ;;
    *.message-envelope.json)
      echo "$SCHEMAS_DIR/message-envelope.v1.schema.json"
      ;;
    *.agora-vault-entry.json)
      echo "$SCHEMAS_DIR/agora-vault-entry.v1.schema.json"
      ;;
    *.agora-vault-ref.json)
      echo "$SCHEMAS_DIR/agora-vault-ref.v1.schema.json"
      ;;
    *.messaging-send-provenance-sync.local.json)
      echo "$SCHEMAS_DIR/messaging-send-provenance-sync.local.v1.schema.json"
      ;;
    *.messaging-send-authorize.local.json)
      echo "$SCHEMAS_DIR/messaging-send-authorize.local.v1.schema.json"
      ;;
    *.messaging-receive-decision.local.json)
      echo "$SCHEMAS_DIR/messaging-receive-decision.local.v2.schema.json"
      ;;
    *.messaging-send-decision.local.json)
      echo "$SCHEMAS_DIR/messaging-send-decision.local.v2.schema.json"
      ;;
    *.messaging-send-audit.local.json)
      echo "$SCHEMAS_DIR/messaging-send-audit.local.v2.schema.json"
      ;;
    *.messaging.passport-issued.json)
      echo "$SCHEMAS_DIR/messaging.passport-issued.v1.schema.json"
      ;;
    *.messaging.passport-revoked.json)
      echo "$SCHEMAS_DIR/messaging.passport-revoked.v1.schema.json"
      ;;
    *.messaging.retention-decided.json)
      echo "$SCHEMAS_DIR/messaging.retention-decided.v1.schema.json"
      ;;
    *.messaging.crisis-marked.json)
      echo "$SCHEMAS_DIR/messaging.crisis-marked.v1.schema.json"
      ;;
    *.local-contact.json)
      echo "$SCHEMAS_DIR/local-contact.v1.schema.json"
      ;;
    *.contact-attestation-request.json)
      echo "$SCHEMAS_DIR/contact-attestation-request.v1.schema.json"
      ;;
    *.contact-attestation-result.json)
      echo "$SCHEMAS_DIR/contact-attestation-result.v1.schema.json"
      ;;
    *.node-identity.json)
      echo "$SCHEMAS_DIR/node-identity.v1.schema.json"
      ;;
    *.node-operator-binding.json)
      echo "$SCHEMAS_DIR/node-operator-binding.v1.schema.json"
      ;;
    *.routing-subject-binding.json)
      echo "$SCHEMAS_DIR/routing-subject-binding.v1.schema.json"
      ;;
    *.pseudonym-vault.json)
      echo "$SCHEMAS_DIR/pseudonym-vault.v1.schema.json"
      ;;
    *.relationship-class.json)
      echo "$SCHEMAS_DIR/relationship-class.v1.schema.json"
      ;;
    *.relationship-class-changed.json)
      echo "$SCHEMAS_DIR/relationship-class-changed.v1.schema.json"
      ;;
    *.relationship-membership-fact.json)
      echo "$SCHEMAS_DIR/relationship-membership-fact.v1.schema.json"
      ;;
    *.pairwise-nym-binding-fact.json)
      echo "$SCHEMAS_DIR/pairwise-nym-binding-fact.v1.schema.json"
      ;;
    *.pairwise-nym-binding.json)
      echo "$SCHEMAS_DIR/pairwise-nym-binding.v1.schema.json"
      ;;
    *.relationship-policy-predicate.json)
      echo "$SCHEMAS_DIR/relationship-policy-predicate.v1.schema.json"
      ;;
    *.relationship-policy-candidate.json)
      echo "$SCHEMAS_DIR/relationship-policy-candidate.v1.schema.json"
      ;;
    *.relationship-policy-decision.json)
      echo "$SCHEMAS_DIR/relationship-policy-decision.v1.schema.json"
      ;;
    *.node-advertisement.json)
      echo "$SCHEMAS_DIR/node-advertisement.v1.schema.json"
      ;;
    *.node-succession.json)
      echo "$SCHEMAS_DIR/node-succession.v1.schema.json"
      ;;
    *.node-address-attestation.json)
      echo "$SCHEMAS_DIR/node-address-attestation.v1.schema.json"
      ;;
    *.service-ca-material.json)
      echo "$SCHEMAS_DIR/service-ca-material.v1.schema.json"
      ;;
    *.service-ca-revocation.json)
      echo "$SCHEMAS_DIR/service-ca-revocation.v1.schema.json"
      ;;
    *.service-offer.json)
      echo "$SCHEMAS_DIR/service-offer.v1.schema.json"
      ;;
    *.topic-taxonomy.json)
      echo "$SCHEMAS_DIR/topic-taxonomy.v1.schema.json"
      ;;
    *.topic-resolution.json)
      echo "$SCHEMAS_DIR/topic-resolution.v1.schema.json"
      ;;
    *.corpus-reasoning-query.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-query.v1.schema.json"
      ;;
    *.corpus-reasoning-bid.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-bid.v1.schema.json"
      ;;
    *.corpus-reasoning-answer.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-answer.v1.schema.json"
      ;;
    *.corpus-reasoning-bid-state.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-bid-state.v1.schema.json"
      ;;
    *.corpus-reasoning-chair-control-policy.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-chair-control-policy.v1.schema.json"
      ;;
    *.corpus-task-pack-turn.*.v1.json)
      family=$(basename "$1" .json | sed 's/^[^.]*\.//')
      echo "$SCHEMAS_DIR/$family.schema.json"
      ;;
    *.corpus-local-round.*.v1.json)
      family=$(basename "$1" .json | sed 's/^[^.]*\.//')
      echo "$SCHEMAS_DIR/$family.schema.json"
      ;;
    *.corpus-reasoning-room-policy-v4.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-room-policy.v4.schema.json"
      ;;
    *.corpus-reasoning-room-policy-v3.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-room-policy.v3.schema.json"
      ;;
    *.corpus-reasoning-room-policy-v2.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-room-policy.v2.schema.json"
      ;;
    *.corpus-reasoning-room-policy.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-room-policy.v1.schema.json"
      ;;
    *.corpus-reasoning-room-invite.v2.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-room-invite.v2.schema.json"
      ;;
    *.corpus-reasoning-room-invite.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-room-invite.v1.schema.json"
      ;;
    *.corpus-reasoning-turn-proposal.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-turn-proposal.v1.schema.json"
      ;;
    *.corpus-turn-order-offer.json)
      echo "$SCHEMAS_DIR/corpus-turn-order-offer.v1.schema.json"
      ;;
    *.corpus-turn-order-decision.json)
      echo "$SCHEMAS_DIR/corpus-turn-order-decision.v1.schema.json"
      ;;
    *.corpus-task-pack-review-verdict.json)
      echo "$SCHEMAS_DIR/corpus-task-pack-review-verdict.v1.schema.json"
      ;;
    *.corpus-task-pack-proposal.author.request.json)
      echo "$SCHEMAS_DIR/corpus-task-pack-proposal.author.request.v1.schema.json"
      ;;
    *.corpus-task-pack-review.author.request.json)
      echo "$SCHEMAS_DIR/corpus-task-pack-review.author.request.v1.schema.json"
      ;;
    *.corpus-task-pack-chair-decision.author.request.json)
      echo "$SCHEMAS_DIR/corpus-task-pack-chair-decision.author.request.v1.schema.json"
      ;;
    *.corpus-task-pack-step.request.json)
      echo "$SCHEMAS_DIR/corpus-task-pack-step.request.v1.schema.json"
      ;;
    *.corpus-task-pack-chain.admit.request.json)
      echo "$SCHEMAS_DIR/corpus-task-pack-chain.admit.request.v1.schema.json"
      ;;
    *.corpus-task-pack-position.json)
      echo "$SCHEMAS_DIR/corpus-task-pack-position.v1.schema.json"
      ;;
    *.corpus-task-pack-loop.open.request.json)
      echo "$SCHEMAS_DIR/corpus-task-pack-loop.open.request.v1.schema.json"
      ;;
    *.corpus-task-pack-loop.renew.request.json)
      echo "$SCHEMAS_DIR/corpus-task-pack-loop.renew.request.v1.schema.json"
      ;;
    *.corpus-task-pack-loop.cancel.request.json)
      echo "$SCHEMAS_DIR/corpus-task-pack-loop.cancel.request.v1.schema.json"
      ;;
    *.corpus-task-pack-loop.json)
      echo "$SCHEMAS_DIR/corpus-task-pack-loop.v1.schema.json"
      ;;
    *.corpus-passage-evidence.prepare.request.json)
      echo "$SCHEMAS_DIR/corpus-passage-evidence.prepare.request.v1.schema.json"
      ;;
    *.corpus-passage-evidence-manifest.json)
      echo "$SCHEMAS_DIR/corpus-passage-evidence-manifest.v1.schema.json"
      ;;
    *.corpus-passage-evidence-binding.json)
      echo "$SCHEMAS_DIR/corpus-passage-evidence-binding.v1.schema.json"
      ;;
    *.corpus-passage-evidence-inspection.json)
      echo "$SCHEMAS_DIR/corpus-passage-evidence-inspection.v1.schema.json"
      ;;
    *.corpus-task-pack-candidate.publish.request.json)
      echo "$SCHEMAS_DIR/corpus-task-pack-candidate.publish.request.v1.schema.json"
      ;;
    *.corpus-task-pack-candidate.publish.response.json)
      echo "$SCHEMAS_DIR/corpus-task-pack-candidate.publish.response.v1.schema.json"
      ;;
    *.corpus-task-pack-experiment.admit.request.json)
      echo "$SCHEMAS_DIR/corpus-task-pack-experiment.admit.request.v1.schema.json"
      ;;
    *.corpus-task-pack-experiment.admit.response.json)
      echo "$SCHEMAS_DIR/corpus-task-pack-experiment.admit.response.v1.schema.json"
      ;;
    *.corpus-task-pack-executions.json)
      echo "$SCHEMAS_DIR/corpus-task-pack-executions.v1.schema.json"
      ;;
    *.corpus-task-pack-chain-inspection.v1.json)
      echo "$SCHEMAS_DIR/corpus-task-pack-chain-inspection.v1.schema.json"
      ;;
    *.corpus-task-pack-artifact.json)
      echo "$SCHEMAS_DIR/corpus-task-pack-artifact.v1.schema.json"
      ;;
    *.corpus-reasoning-experiment-proposal.v2.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-experiment-proposal.v2.schema.json"
      ;;
    *.corpus-reasoning-experiment-review.v4.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-experiment-review.v4.schema.json"
      ;;
    *.corpus-reasoning-chair-experiment-decision.v2.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-chair-experiment-decision.v2.schema.json"
      ;;
    *.corpus-experiment-task-pack-execution.json)
      echo "$SCHEMAS_DIR/corpus-experiment-task-pack-execution.v1.schema.json"
      ;;
    *.corpus-reasoning-experiment-proposal.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-experiment-proposal.v1.schema.json"
      ;;
    *.corpus-reasoning-chair-experiment-decision.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-chair-experiment-decision.v1.schema.json"
      ;;
    *.corpus-reasoning-experiment-regeneration.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-experiment-regeneration.v1.schema.json"
      ;;
    *.corpus-deliberation-review-claims.v1.json)
      echo "$SCHEMAS_DIR/corpus-deliberation-review-claims.v1.schema.json"
      ;;
    *.corpus-reasoning-experiment-review.v3.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-experiment-review.v3.schema.json"
      ;;
    *.corpus-reasoning-experiment-review.v2.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-experiment-review.v2.schema.json"
      ;;
    *.corpus-reasoning-experiment-review.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-experiment-review.v1.schema.json"
      ;;
    *.inquirium.candidate-plan.json)
      echo "$SCHEMAS_DIR/inquirium.candidate-plan.v1.schema.json"
      ;;
    *.corpus-reasoning-role-assignment.json|*corpus-reasoning-role-assignment-widening.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-role-assignment.v1.schema.json"
      ;;
    *.corpus-reasoning-instruction-overlay.json|*corpus-reasoning-instruction-overlay-ambient.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-instruction-overlay.v1.schema.json"
      ;;
    *.corpus-reasoning-inference-flow-binding.json)
      echo "$SCHEMAS_DIR/corpus-reasoning-inference-flow-binding.v1.schema.json"
      ;;
    *.service-offer-relay.json)
      echo "$SCHEMAS_DIR/service-offer-relay.v1.schema.json"
      ;;
    *.seed-capability-registration.json)
      echo "$SCHEMAS_DIR/seed-capability-registration.v1.schema.json"
      ;;
    *.seed-directory-trust.json)
      echo "$SCHEMAS_DIR/seed-directory-trust.v1.schema.json"
      ;;
    *.federation-root.json)
      echo "$SCHEMAS_DIR/federation-root.v1.schema.json"
      ;;
    *.federation-service-endorsement.json)
      echo "$SCHEMAS_DIR/federation-service-endorsement.v1.schema.json"
      ;;
    *.federation-service-endorsement-revocation.json)
      echo "$SCHEMAS_DIR/federation-service-endorsement-revocation.v1.schema.json"
      ;;
    *.alliance-policy.json)
      echo "$SCHEMAS_DIR/alliance-policy.v1.schema.json"
      ;;
    *.weak-signal-web-review.json)
      echo "$SCHEMAS_DIR/weak-signal-web-review.v1.schema.json"
      ;;
    *.weak-signal-finding.json)
      echo "$SCHEMAS_DIR/weak-signal-finding.v1.schema.json"
      ;;
    *.seed-directory-query-attestation.json)
      echo "$SCHEMAS_DIR/seed-directory-query-attestation.v1.schema.json"
      ;;
    *.offer-catalog-fetch-request.json)
      echo "$SCHEMAS_DIR/offer-catalog-fetch-request.schema.json"
      ;;
    *.offer-catalog-fetch-response.json)
      echo "$SCHEMAS_DIR/offer-catalog-fetch-response.schema.json"
      ;;
    *.service-order.json)
      echo "$SCHEMAS_DIR/service-order.v1.schema.json"
      ;;
    *.service-order-dispatch-request.json)
      echo "$SCHEMAS_DIR/service-order-dispatch-request.v1.schema.json"
      ;;
    *.service-order-result.json)
      echo "$SCHEMAS_DIR/service-order-result.v1.schema.json"
      ;;
    *.peer-handshake.json)
      echo "$SCHEMAS_DIR/peer-handshake.v1.schema.json"
      ;;
    *.peer-status.json)
      echo "$SCHEMAS_DIR/peer-status.v1.schema.json"
      ;;
    *.nym-issue-request.json)
      echo "$SCHEMAS_DIR/nym-issue-request.v1.schema.json"
      ;;
    *.nym-succession.json)
      echo "$SCHEMAS_DIR/nym-succession.v2.schema.json"
      ;;
    *.whisper-source-profile.json)
      echo "$SCHEMAS_DIR/whisper-source-profile.v1.schema.json"
      ;;
    *.whisper-source-descriptor.json)
      echo "$SCHEMAS_DIR/whisper-source-descriptor.v1.schema.json"
      ;;
    *.whisper-source-certificate.json)
      echo "$SCHEMAS_DIR/whisper-source-certificate.v1.schema.json"
      ;;
    *.nym-issuance-error.local.v1.json)
      echo "$SCHEMAS_DIR/nym-issuance-error.local.v1.schema.json"
      ;;
    *.nym-renewal-approval.local.v1.json)
      echo "$SCHEMAS_DIR/nym-renewal-approval.local.v1.schema.json"
      ;;
    *.nym-renewal-operation.local.v1.json)
      echo "$SCHEMAS_DIR/nym-renewal-operation.local.v1.schema.json"
      ;;
    *.nym-renewal-revoke.local.v1.json)
      echo "$SCHEMAS_DIR/nym-renewal-revoke.local.v1.schema.json"
      ;;
    *.nym-renewal-readback.local.v1.json)
      echo "$SCHEMAS_DIR/nym-renewal-readback.local.v1.schema.json"
      ;;
    *.nym-issuance-readback.local.v1.json)
      echo "$SCHEMAS_DIR/nym-issuance-readback.local.v1.schema.json"
      ;;
    *.nym-issuance-prepare.local.v1.json)
      echo "$SCHEMAS_DIR/nym-issuance-prepare.local.v1.schema.json"
      ;;
    *.nym-issuance-request.json)
      echo "$SCHEMAS_DIR/nym-issuance-request.v1.schema.json"
      ;;
    *.nym-issuance-decision.json)
      echo "$SCHEMAS_DIR/nym-issuance-decision.v1.schema.json"
      ;;
    *.nym-certificate.json)
      echo "$SCHEMAS_DIR/nym-certificate.v1.schema.json"
      ;;
    *.nym-renew-request.json)
      echo "$SCHEMAS_DIR/nym-renew-request.v1.schema.json"
      ;;
    *.nym-renew-rejected.json)
      echo "$SCHEMAS_DIR/nym-renew-rejected.v1.schema.json"
      ;;
    *.participant-bind.json)
      echo "$SCHEMAS_DIR/participant-bind.v1.schema.json"
      ;;
    *.participant-capability-limits.json)
      echo "$SCHEMAS_DIR/participant-capability-limits.v1.schema.json"
      ;;
    *.membership-invitation.json)
      echo "$SCHEMAS_DIR/membership-invitation.v1.schema.json"
      ;;
    *.membership-sponsorship.json)
      echo "$SCHEMAS_DIR/membership-sponsorship.v1.schema.json"
      ;;
    *.membership-acceptance.json)
      echo "$SCHEMAS_DIR/membership-acceptance.v1.schema.json"
      ;;
    *.participant-entry-profile.json)
      echo "$SCHEMAS_DIR/participant-entry-profile.v1.schema.json"
      ;;
    *.participant-effective-limits.json)
      echo "$SCHEMAS_DIR/participant-effective-limits.v1.schema.json"
      ;;
    *.surface-access-policy.json)
      echo "$SCHEMAS_DIR/surface-access-policy.v1.schema.json"
      ;;
    *.coi-declaration.json)
      echo "$SCHEMAS_DIR/coi-declaration.v1.schema.json"
      ;;
    *.exception-record.json)
      echo "$SCHEMAS_DIR/exception-record.v1.schema.json"
      ;;
    *.emergency-signal.json)
      echo "$SCHEMAS_DIR/emergency-signal.v1.schema.json"
      ;;
    *.emergency-activation.json)
      echo "$SCHEMAS_DIR/emergency-activation.v1.schema.json"
      ;;
    *.reputation-signal.json)
      echo "$SCHEMAS_DIR/reputation-signal.v1.schema.json"
      ;;
    *.client-instance-attachment.json)
      echo "$SCHEMAS_DIR/client-instance-attachment.v1.schema.json"
      ;;
    *.client-instance-detachment.json)
      echo "$SCHEMAS_DIR/client-instance-detachment.v1.schema.json"
      ;;
    *.client-instance-recovery.json)
      echo "$SCHEMAS_DIR/client-instance-recovery.v1.schema.json"
      ;;
    *.capability-registry.json)
      echo "$SCHEMAS_DIR/capability-registry.v1.schema.json"
      ;;
    *.capability-authorization-policy.json)
      echo "$SCHEMAS_DIR/capability-authorization-policy.v1.schema.json"
      ;;
    *.capability-advertisement.json)
      echo "$SCHEMAS_DIR/capability-advertisement.v1.schema.json"
      ;;
    *.capability-passport-present.v2.json)
      echo "$SCHEMAS_DIR/capability-passport-present.v2.schema.json"
      ;;
    *.messaging-issuance-presentation-policy.local.json)
      echo "$SCHEMAS_DIR/messaging-issuance-presentation-policy.local.v1.schema.json"
      ;;
    *.capability-passport-present.json)
      echo "$SCHEMAS_DIR/capability-passport-present.v1.schema.json"
      ;;
    *.capability-proof-presentation-batch.json)
      echo "$SCHEMAS_DIR/capability-proof-presentation-batch.v1.schema.json"
      ;;
    *.capability-passport.json)
      echo "$SCHEMAS_DIR/capability-passport.v1.schema.json"
      ;;
    *.capability-schema-present.json)
      echo "$SCHEMAS_DIR/capability-schema-present.v1.schema.json"
      ;;
    *.capability-schema.json)
      echo "$SCHEMAS_DIR/capability-schema.v1.schema.json"
      ;;
    *.signal-marker-envelope.json)
      echo "$SCHEMAS_DIR/signal-marker-envelope.v1.schema.json"
      ;;
    *.signal-marker.json)
      echo "$SCHEMAS_DIR/signal-marker.v1.schema.json"
      ;;
    *.orbiplex.api-descriptor.json)
      echo "$SCHEMAS_DIR/orbiplex.api-descriptor.v1.schema.json"
      ;;
    *.model-card.json)
      echo "$SCHEMAS_DIR/model-card.v1.schema.json"
      ;;
    *.knowledge-artifact.json)
      echo "$SCHEMAS_DIR/knowledge-artifact.v1.schema.json"
      ;;
    *.archival-package.json)
      echo "$SCHEMAS_DIR/archival-package.v1.schema.json"
      ;;
    *.archivist-advertisement.json)
      echo "$SCHEMAS_DIR/archivist-advertisement.v1.schema.json"
      ;;
    *.retrieval-request.json)
      echo "$SCHEMAS_DIR/retrieval-request.v1.schema.json"
      ;;
    *.retrieval-response.json)
      echo "$SCHEMAS_DIR/retrieval-response.v1.schema.json"
      ;;
    *.question-envelope.json)
      echo "$SCHEMAS_DIR/question-envelope.v1.schema.json"
      ;;
    *.procurement-offer.json)
      echo "$SCHEMAS_DIR/procurement-offer.v1.schema.json"
      ;;
    *.procurement-contract.json)
      echo "$SCHEMAS_DIR/procurement-contract.v1.schema.json"
      ;;
    *.procurement-receipt.json)
      echo "$SCHEMAS_DIR/procurement-receipt.v1.schema.json"
      ;;
    *.ledger-account.json)
      echo "$SCHEMAS_DIR/ledger-account.v1.schema.json"
      ;;
    *.ledger-hold.json)
      echo "$SCHEMAS_DIR/ledger-hold.v1.schema.json"
      ;;
    *.ledger-transfer.json)
      echo "$SCHEMAS_DIR/ledger-transfer.v1.schema.json"
      ;;
    *.community-pool-disbursement.json)
      echo "$SCHEMAS_DIR/community-pool-disbursement.v1.schema.json"
      ;;
    *.gateway-receipt.json)
      echo "$SCHEMAS_DIR/gateway-receipt.v1.schema.json"
      ;;
    *.gateway-policy.json)
      echo "$SCHEMAS_DIR/gateway-policy.v1.schema.json"
      ;;
    *.escrow-policy.json)
      echo "$SCHEMAS_DIR/escrow-policy.v1.schema.json"
      ;;
    *.settlement-policy-disclosure.json)
      echo "$SCHEMAS_DIR/settlement-policy-disclosure.v1.schema.json"
      ;;
    *.organization-subject.json)
      echo "$SCHEMAS_DIR/organization-subject.v1.schema.json"
      ;;
    *.response-envelope.json)
      echo "$SCHEMAS_DIR/response-envelope.v1.schema.json"
      ;;
    *.whisper-signal.json)
      echo "$SCHEMAS_DIR/whisper-signal.v1.schema.json"
      ;;
    *.whisper-trace-consent-request.json)
      echo "$SCHEMAS_DIR/whisper-trace-consent-request.v1.schema.json"
      ;;
    *.whisper-trace-publish-request.json)
      echo "$SCHEMAS_DIR/whisper-trace-publish-request.v1.schema.json"
      ;;
    *.whisper-trace-publish-result.json)
      echo "$SCHEMAS_DIR/whisper-trace-publish-result.v1.schema.json"
      ;;
    *.whisper-trace.json)
      echo "$SCHEMAS_DIR/whisper-trace.v1.schema.json"
      ;;
    *.whisper-interest.json)
      echo "$SCHEMAS_DIR/whisper-interest.v1.schema.json"
      ;;
    *.whisper-threshold-reached.json)
      echo "$SCHEMAS_DIR/whisper-threshold-reached.v1.schema.json"
      ;;
    *.whisper-redaction-prepare-request.json)
      echo "$SCHEMAS_DIR/whisper-redaction-prepare-request.v1.schema.json"
      ;;
    *.whisper-redaction-prepare-response.json)
      echo "$SCHEMAS_DIR/whisper-redaction-prepare-response.v1.schema.json"
      ;;
    *.association-room-proposal.json)
      echo "$SCHEMAS_DIR/association-room-proposal.v1.schema.json"
      ;;
    *.room-membership-attestation.json)
      echo "$SCHEMAS_DIR/room-membership-attestation.v1.schema.json"
      ;;
    *.room-membership-attestation-request.json)
      echo "$SCHEMAS_DIR/room-membership-attestation-request.v1.schema.json"
      ;;
    *.room-attestation-audit.json)
      echo "$SCHEMAS_DIR/room-attestation-audit.v1.schema.json"
      ;;
    *.room-relay-endpoint.json)
      echo "$SCHEMAS_DIR/room-relay-endpoint.v1.schema.json"
      ;;
    *.room-relay-sealed-endpoint.json)
      echo "$SCHEMAS_DIR/room-relay-endpoint.v1.schema.json"
      ;;
    *.room-relay-delivery.json)
      echo "$SCHEMAS_DIR/room-relay-delivery.v1.schema.json"
      ;;
    *.room-relay-sealed-delivery.json)
      echo "$SCHEMAS_DIR/room-relay-sealed-delivery.v1.schema.json"
      ;;
    *.room-relay-sender-key-distribution.json)
      echo "$SCHEMAS_DIR/room-relay-sender-key-distribution.v1.schema.json"
      ;;
    *.room-live-message.json)
      echo "$SCHEMAS_DIR/room-live-message.v1.schema.json"
      ;;
    *.room-live-message-v2.json)
      echo "$SCHEMAS_DIR/room-live-message.v2.schema.json"
      ;;
    *.room-access-denial.json)
      echo "$SCHEMAS_DIR/room-access-denial.v1.schema.json"
      ;;
    *.room-floor-policy.json)
      echo "$SCHEMAS_DIR/room-floor-policy.v1.schema.json"
      ;;
    *.room-floor-lease.json)
      echo "$SCHEMAS_DIR/room-floor-lease.v1.schema.json"
      ;;
    *.room-moderation-intent.json)
      echo "$SCHEMAS_DIR/room-moderation-intent.v1.schema.json"
      ;;
    *.room-moderation-audit.json)
      echo "$SCHEMAS_DIR/room-moderation-audit.v1.schema.json"
      ;;
    *.room-membership.json)
      echo "$SCHEMAS_DIR/room-membership.v1.schema.json"
      ;;
    *.room-event.json)
      echo "$SCHEMAS_DIR/room-event.v1.schema.json"
      ;;
    *.room-policy.json)
      echo "$SCHEMAS_DIR/room-policy.v1.schema.json"
      ;;
    *.room.json)
      echo "$SCHEMAS_DIR/room.v1.schema.json"
      ;;
    *.proof-of-personhood-attestation.json)
      echo "$SCHEMAS_DIR/proof-of-personhood-attestation.v1.schema.json"
      ;;
    *.ubc-allocation.json)
      echo "$SCHEMAS_DIR/ubc-allocation.v1.schema.json"
      ;;
    *.ubc-settlement.json)
      echo "$SCHEMAS_DIR/ubc-settlement.v1.schema.json"
      ;;
    *.room-metadata.json)
      echo "$SCHEMAS_DIR/answer-room-metadata.v1.schema.json"
      ;;
    *.segment.json)
      echo "$SCHEMAS_DIR/transcript-segment.v1.schema.json"
      ;;
    *.bundle.json)
      echo "$SCHEMAS_DIR/transcript-bundle.v1.schema.json"
      ;;
    *)
      echo ""
      ;;
  esac
}

validate_with_check_jsonschema() {
  schema_file=$1
  data_file=$2
  check-jsonschema \
    --schemafile "$schema_file" \
    --base-uri "file://$SCHEMAS_DIR/" \
    "$data_file" >/dev/null
}

validate_with_ajv() {
  schema_file=$1
  data_file=$2

  case "$schema_file" in
    *witness-signing-request.local.v4.schema.json)
      ajv validate --spec=draft2020 --strict=false -s "$schema_file" \
        -r "$SCHEMAS_DIR/witness-signing-request.local.v3.schema.json" \
        -d "$data_file" >/dev/null
      ;;
    *agora-topic-slice-manifest.v1.schema.json)
      ajv validate --spec=draft2020 --strict=false -s "$schema_file" \
        -r "$SCHEMAS_DIR/agora-topic-slice-core.v1.schema.json" -d "$data_file" >/dev/null
      ;;
    *agora-admission-receipt.v3.schema.json)
      ajv validate --spec=draft2020 --strict=false -s "$schema_file" \
        -r "$SCHEMAS_DIR/agora-admission-receipt.v2.schema.json" \
        -r "$SCHEMAS_DIR/witness-key-delegation.v1.schema.json" \
        -d "$data_file" >/dev/null
      ;;
    *whisper-embargo-original.v1.schema.json|*whisper-embargo-audience-manifest.v1.schema.json|*whisper-release-intent.v1.schema.json)
      ajv validate --spec=draft2020 --strict=false -s "$schema_file" \
        -r "$SCHEMAS_DIR/room-release-audience.v1.schema.json" -d "$data_file" >/dev/null
      ;;
    *membership-admission-policy.v1.schema.json)
      ajv validate \
        --spec=draft2020 \
        --strict=false \
        -s "$schema_file" \
        -r "$SCHEMAS_DIR/surface-access-policy.v1.schema.json" \
        -r "$SCHEMAS_DIR/_shared/membership-enums.v1.schema.json" \
        -d "$data_file" >/dev/null
      ;;
    *membership-invitation.v1.schema.json|*membership-sponsorship.v1.schema.json|*membership-acceptance.v1.schema.json|*participant-entry-profile.v1.schema.json|*participant-effective-limits.v1.schema.json|*surface-access-policy.v1.schema.json)
      ajv validate \
        --spec=draft2020 \
        --strict=false \
        -s "$schema_file" \
        -r "$SCHEMAS_DIR/_shared/membership-enums.v1.schema.json" \
        -d "$data_file" >/dev/null
      ;;
    *transcript-bundle.v1.schema.json)
      ajv validate \
        --spec=draft2020 \
        --strict=false \
        -s "$schema_file" \
        -r "$SCHEMAS_DIR/transcript-segment.v1.schema.json" \
        -d "$data_file" >/dev/null
      ;;
    *nym-certificate.v1.schema.json|*nym-renew-request.v1.schema.json)
      ajv validate \
        --spec=draft2020 \
        --strict=false \
        -s "$schema_file" \
        -r "$SCHEMAS_DIR/nym-succession.v2.schema.json" \
        -d "$data_file" >/dev/null
      ;;
    *client-instance-attachment.v1.schema.json)
      ajv validate \
        --spec=draft2020 \
        --strict=false \
        -s "$schema_file" \
        -r "$SCHEMAS_DIR/participant-bind.v1.schema.json" \
        -d "$data_file" >/dev/null
      ;;
    *client-instance-detachment.v1.schema.json)
      ajv validate \
        --spec=draft2020 \
        --strict=false \
        -s "$schema_file" \
        -r "$SCHEMAS_DIR/participant-bind.v1.schema.json" \
        -d "$data_file" >/dev/null
      ;;
    *client-instance-recovery.v1.schema.json)
      ajv validate \
        --spec=draft2020 \
        --strict=false \
        -s "$schema_file" \
        -r "$SCHEMAS_DIR/participant-bind.v1.schema.json" \
        -d "$data_file" >/dev/null
      ;;
    *story-012-powerdns-discovery-full-system-report.v1.schema.json)
      ajv validate \
        --spec=draft2020 \
        --strict=false \
        -s "$schema_file" \
        -r "$SCHEMAS_DIR/corpus-reasoning-experiment-proposal.v1.schema.json" \
        -r "$SCHEMAS_DIR/corpus-reasoning-room-policy.v1.schema.json" \
        -r "$SCHEMAS_DIR/sensorium-interface-invoke-receipt.v1.schema.json" \
        -r "$SCHEMAS_DIR/sensorium-operational-context.v1.schema.json" \
        -r "$SCHEMAS_DIR/classification.v1.schema.json" \
        -r "$SCHEMAS_DIR/causal-context.v1.schema.json" \
        -r "$SCHEMAS_DIR/corpus-experiment-authority-events.v1.schema.json" \
        -d "$data_file" >/dev/null
      ;;
    *story-012-delegated-adaptive-executor-report.v2.schema.json)
      ajv validate \
        --spec=draft2020 \
        --strict=false \
        -s "$schema_file" \
        -r "$SCHEMAS_DIR/corpus-experiment-authority-events.v1.schema.json" \
        -d "$data_file" >/dev/null
      ;;
    *)
      ajv validate \
        --spec=draft2020 \
        --strict=false \
        -s "$schema_file" \
        -d "$data_file" >/dev/null
      ;;
  esac
}

validate_contract_semantics() {
  schema_file=$1
  data_file=$2

  case "$schema_file" in
    *responsibility-maintenance-grant.local.v1.schema.json|*responsibility-maintenance-plan.local.v1.schema.json|*responsibility-maintenance-retention-hold.local.v1.schema.json|*responsibility-maintenance-report.local.v2.schema.json)
      python3 "$ROOT/scripts/validate-maintenance-relations.py" "$data_file"
      ;;
    *component-trace-gap.v1.schema.json)
      # Draft 2020-12 cannot compare sibling numeric fields. Keep the portable
      # shape in JSON Schema and enforce the cursor-order invariant here and in
      # the typed Node boundary.
      jq -e '
        ."earliest/available-cursor" <= ."latest/available-cursor"
      ' "$data_file" >/dev/null
      ;;
    *sensorium-operational-context.v1.schema.json)
      # JSON Schema maxLength counts code points, while the wire contract is
      # bounded by encoded bytes so providers cannot bypass the 512-byte cap.
      jq -e '
        (."context/summary"? // null) as $summary
        | ($summary == null or (($summary | utf8bytelength) <= 512))
      ' "$data_file" >/dev/null
      ;;
    *)
      return 0
      ;;
  esac
}

validate_file() {
  validator=$1
  data_file=$2
  expected=$3
  schema_file=$(schema_for_file "$data_file")

  if [ -z "$schema_file" ]; then
    echo "Cannot determine schema for file: $data_file" >&2
    return 1
  fi

  if [ "$validator" = "check-jsonschema" ]; then
    if validate_with_check_jsonschema "$schema_file" "$data_file" \
      && validate_contract_semantics "$schema_file" "$data_file"; then
      status=pass
    else
      status=fail
    fi
  else
    if validate_with_ajv "$schema_file" "$data_file" \
      && validate_contract_semantics "$schema_file" "$data_file"; then
      status=pass
    else
      status=fail
    fi
  fi

  if [ "$status" = "$expected" ]; then
    printf '%s %s\n' "$expected" "$data_file"
    return 0
  fi

  printf 'unexpected-%s %s\n' "$status" "$data_file" >&2
  return 1
}

echo "Checking JSON syntax..."
find "$SCHEMAS_DIR" -type f -name '*.json' -print | sort | while IFS= read -r file; do
  jq empty "$file"
done
echo "JSON syntax OK"

if [ "$MODE" = "--syntax-only" ]; then
  exit 0
fi

VALIDATOR=$(choose_validator)

if [ -z "$VALIDATOR" ]; then
  echo "No supported JSON Schema validator found." >&2
  echo "Install one of: check-jsonschema, ajv-cli" >&2
  exit 2
fi

echo "Using validator: $VALIDATOR"

echo "Validating positive examples..."
find "$VALID_EXAMPLES_DIR" -maxdepth 1 -type f -name '*.json' -print | sort | while IFS= read -r file; do
  validate_file "$VALIDATOR" "$file" pass
done

echo "Validating negative examples..."
find "$INVALID_EXAMPLES_DIR" -maxdepth 1 -type f -name '*.json' -print | sort | while IFS= read -r file; do
  validate_file "$VALIDATOR" "$file" fail
done

echo "Schema validation finished successfully."
