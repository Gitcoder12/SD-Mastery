# SD-Mastery

An implementation-first map of the algorithms and engineering patterns behind reliable, scalable software systems—from one machine to distributed and AI-serving infrastructure.

## Start
1. Read ALGORITHM_CATALOG.md.
2. Build a small simulator for one concept.
3. Complete a matching lab in PRACTICAL_LABS.md.
4. Measure correctness, latency, throughput, resource use, and failure recovery.

## Learning tracks
- Foundations: processes, threads, networking, storage, databases, concurrency.
- Distributed coordination: clocks, elections, consensus, replication, quorum.
- Data systems: indexes, LSM trees, caching, partitioning, transactions, streaming.
- Reliability: retries, idempotency, circuit breakers, backpressure, recovery.
- Infrastructure: schedulers, load balancing, service discovery, CDN, observability.
- AI systems: GPU scheduling, inference routing, batching, KV-cache management, parallelism, edge-cloud.

## Quality rules
For distributed algorithms document assumptions, safety, liveness, consistency, and trade-offs. Test normal operation and injected failures. Label methods Established, Production technique, Research/experimental, or Theory. A simulator does not prove production safety.

## Run it (Windows PowerShell 5.1)

```powershell
.\go.ps1 help
.\go.ps1 setup
.\go.ps1 run
.\go.ps1 test
.\go.ps1 check
```

The runner uses Python's standard library; no third-party packages are required for the starter labs. You can also run the cross-platform entry point with `python go.py help`, `python go.py run`, `python go.py test`, or `python go.py check`.

## Command reference
- help — show available tracks and catalogue.
- setup — install the selected lab's dependencies.
- run — run the selected simulator or lab.
- test — run correctness and failure-injection tests.
- check — run configured formatting and static checks.

See COMMANDS.md for the command contract. This repository currently contains the catalogue and lab plan; do not claim executable commands until launchers and tests have been added.
