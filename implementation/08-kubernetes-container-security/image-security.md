# Image and registry security

Start with an approved minimal base image, pin its digest, update OS and application dependencies through a controlled build, and run the resulting container as a dedicated non-root user. Avoid unnecessary build tools in the runtime stage. Use multi-stage builds where appropriate. Do not pass secrets through Dockerfile ARG, ENV, copied files or build logs; use supported secret mounts and workload identity. Do not mount the Docker socket or run privileged containers.

Registry access enables supported image vulnerability assessment. Check actual registry integration, image digest, scan freshness, affected package, fix availability and runtime deployment context. A scan of a mutable tag is not evidence that the running digest was scanned. Verify the exact image digest in the registry and the Pod imageID, allowing for multiarchitecture manifest/index differences. Confirm registry and feature support for ACR, ECR, GAR/GCR and other approved registries.

Prioritize exploitable vulnerabilities in deployed, exposed and critical workloads. Build and scan a fixed replacement image, review provenance/signatures with the organization's trusted verification tooling, test compatibility, and promote the new digest. Verify the running workload and reassessment. Never patch running ephemeral containers as the durable fix.

Gated deployment in Defender for Containers is separate from native Kubernetes Pod Security Admission. Enable only supported gating components and cluster versions, validate policy behavior in the pilot, define exception ownership and rollback, and avoid bypassing admission when scan data is missing. The offline checker is not an image scanner or signature verifier.

References:
- https://docs.docker.com/build/building/best-practices/
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/support-matrix-defender-for-containers
