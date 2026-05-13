## Code Review Guidelines for CodeRabbit

When reviewing PRs in this repository, please follow these instructions:

### What to Focus On
- Helm chart correctness (values.yaml, templates)
- Resource limits and requests (CPU/memory)
- Kubernetes best practices (probes, replicas, namespaces)
- Scaling configuration (static via Helm, future HPA)
- Consistency with existing environments

### What to Ignore
- Spelling or formatting in markdown docs
- Minor style issues in comments
- TODOs that are already tracked in the issue tracker

### Review Language
Respond in English only.

---

## Example Review (for reference)

> 🐰 **CodeRabbit Review** — PR #14: Orchestration and Scaling
>
> **Summary**
> Added Helm chart with static scaling configuration for Apache Hop.
> Includes resource limits, replica count, and namespace setup for dev0 environment.
>
> **Findings**
>
> ⚠️ `replicaCount` is set to `1` in `values.yaml` — consider adding a comment
> explaining this is intentional for dev0.
>
> ⚠️ No `livenessProbe` or `readinessProbe` defined — recommended for Kubernetes deployments.
>
> ✅ CPU and memory `requests`/`limits` are properly defined.
>
> ✅ Namespace is explicitly set — good practice.
>
> ✅ `helm lint` passes with 0 errors.
>
> 💡 HPA is not yet implemented — consider adding a `TODO` in `values.yaml`.
>
> **Verdict:** No blocking issues. Ready for human review.
