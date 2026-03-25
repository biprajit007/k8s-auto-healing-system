# k8s-auto-healing-system

## Overview
A lightweight Kubernetes auto-healing research project that watches pod failure patterns and recommends or triggers corrective actions.

## Architecture
- Event feed or log export from cluster
- Rule engine aggregates repeated failures by deployment
- Action generator recommends restart/redeploy action

## Components
- `controller/healer.py`
- `examples/pod_events.json`
- `manifests/rbac.yaml`

## Prerequisites
- Python 3.9+
- Kubernetes access if adapting this from offline analysis to live automation

## Local / Dev Notes
```bash
python3 controller/healer.py --events examples/pod_events.json
```

## Kubernetes Manifests
RBAC example for a future in-cluster controller is included in `manifests/rbac.yaml`.

## Configuration
Failure reasons currently scored: `CrashLoopBackOff`, `OOMKilled`, `ImagePullBackOff`.
Threshold is intentionally simple for lab experimentation.

## Implemented vs Conceptual
Implemented: offline event analysis and remediation recommendation.
Conceptual: live informer/controller runtime with safe automated patching.

## Limitations
- Static JSON input in the MVP
- No cooldowns, maintenance windows, or policy approvals

## Safety Notes
Keep auto-remediation gated in real clusters. Bad restart loops can amplify incidents.
