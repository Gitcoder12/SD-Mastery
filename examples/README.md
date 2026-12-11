# Worked Systems Algorithm Examples

Each guide explains the mechanism through several scenarios, the production use, failure modes, alternatives, and whether the current starter implementation should be retained or upgraded.

**Scope:** the current executable starter package implements a token bucket and a minimal consistent-hash ring. The wider catalogue is a roadmap; a catalogue entry is not evidence of a complete implementation.

## Guides

| Technique | Guide | Current implementation verdict |
|---|---|---|
| Token bucket | [token-bucket/README.md](algorithms/token-bucket/README.md) | Correct basic single-threaded simulator; not thread-safe or distributed |
| Consistent hashing | [consistent-hashing/README.md](algorithms/consistent-hashing/README.md) | Good deterministic teaching baseline; optimize lookup and rebalance behavior only after workload benchmarks |

## Required format for future guides

Problem and assumptions; intuitive explanation; at least three worked scenarios; production application; complexity; failure modes; tests; alternatives; current implementation verdict; benchmark plan and references for research techniques.

A simulator is not a production guarantee. Document the boundary between the simplified model and a deployable distributed system.
