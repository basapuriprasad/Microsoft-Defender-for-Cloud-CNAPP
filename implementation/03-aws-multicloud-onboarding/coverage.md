# Coverage verification

## Evidence by layer

| Check | Evidence |
|---|---|
| Account and connector | Correct hierarchyIdentifier, connector name and approved region scope |
| Baseline CSPM | EC2, EBS, IAM and supported AWS assets reconciled against native inventory |
| Defender CSPM | Approved risk context, attack paths and selected discovery components |
| Servers P1/P2 | Actual eligible EC2 workload plan coverage; Arc/MDE status where required |
| Agentless | Supported EC2 disks, scanner authorization, exclusions and actual scan/vulnerability results |
| Containers | Eligible EKS clusters, selected audit/runtime components and registry assessment |
| Cost | Actual billed units, enabled plans and AWS-side resource/API costs |

Agentless machine scanning can be enabled through Defender CSPM or Servers P2. Enable it in the connector settings, regenerate CloudFormation and update the owned stack, then complete the connector update. Review encrypted disks and KMS support, snapshots and exclusion tags. Software inventory and vulnerability results are separate evidence from runtime protection.

For EKS, review the actual supported deployment path and component status. A discovered cluster is not proof of audit-log ingestion, runtime sensor operation or image scanning. Verify each individually. Do not deploy additional workload plans simply to make coverage look complete.

## Read-only inspection

Use scripts/inspect.sh with explicit approved scope. It prints AWS identity, stack resource status and the Azure connector snapshot. Output is restricted. Compare selected offerings using the versioned connector API and verify actual assets in Defender inventory. The ARG queries are discovery aids; absence can reflect permission or indexing limits. Do not infer coverage from assessment counts.

To check a generated CloudFormation bundle offline, export a reviewed desired connector document or actual connector GET response with its properties, save an STS caller response, and record the approved artifact hash and offerings in a manifest. The reviewer does not inspect the contents of IAM policies or bind the connector document to a generated template's role definitions. Perform that comparison separately.

```bash
python review_bundle.py /restricted/manifest.json /restricted/caller.json /restricted/connector.json /restricted/generated-template.json
```

The sample fixture can be inspected offline; it is intentionally not a deployable CloudFormation template.
