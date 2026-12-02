# Decision log

## ADR-001 - Separate the roadmap catalog from the implementation

- **Status:** accepted
- **Decision:** keep study planning and progress tracking in the roadmap
  repository; implement P1 in this repository.
- **Reason:** isolate model code, dependencies, artifacts, CI, and portfolio
  history while preserving a stable link from the roadmap.
- **Consequences:** the roadmap must be updated with implementation, metrics,
  and limitation evidence links after validated milestones.

## ADR-002 - Use a small CPU-compatible baseline

- **Status:** accepted
- **Decision:** the first model and smoke tests must run on CPU. GPU support is
  optional acceleration, not a correctness requirement.
- **Reason:** minimize environment and hardware blockers and establish a
  reproducible baseline before optimization.
- **Consequences:** expensive training or a specialized GPU is deferred until a
  measured bottleneck justifies it.

## Decision template

```text
## ADR-NNN - Title

- Status: proposed | accepted | superseded
- Context:
- Decision:
- Alternatives:
- Consequences:
- Date:
```
