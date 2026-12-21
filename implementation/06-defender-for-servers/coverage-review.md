# Coverage review

Record one expected inventory row per approved Azure or Arc resource ID. Reconcile the effective plan against actual pricing at resource/subscription scope; do not copy the desired plan into observed evidence. Normalize Windows Normal and Linux real_time as active; Passive/passive as passive; Windows EDR Block Mode as edr_block. Other modes and inaccessible state remain review items. Confirm primary antivirus separately from MDE.

The normalized CSV is a reviewer-maintained snapshot, not an Azure export format. Use reporting only after confirming recent actual MDE telemetry and healthy sensor; current only after confirming recent relevant vulnerability or agentless evidence against the locally approved cadence. The timestamp should reflect the oldest evidence used in the row. The illustrative 48-hour default is an operational review threshold, not a Microsoft SLA. Use an explicit UTC review time. Do not treat stale or future timestamps as valid.

An evidence_matches result only means the supplied normalized fields match the specified expectations; it cannot independently verify them. For unsupported agentless scenarios set require_agentless=no only with approved design evidence. A missing or unexpected asset remains an inventory reconciliation issue. No credentials or customer resource IDs belong in Git.

The example has four expected assets and three observed rows: one complete evidence match, one AV mismatch and missing scan evidence, one stale Arc record, and one missing Arc record. Replace fictional inventory before operational use.
