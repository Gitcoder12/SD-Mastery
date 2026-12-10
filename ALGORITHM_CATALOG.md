# Systems Design Algorithm Catalogue

For each implementation, document assumptions, failure modes, guarantees, and operational trade-offs.

Maturity: **Established**, **Production technique**, **Research/experimental**, **Theory**.

## Data placement, lookup, caching
| Algorithm / pattern | Real-world application |
|---|---|
| Consistent hashing | Distributing keys across cache/database nodes |
| Rendezvous hashing | Stable shard and service assignment |
| Jump consistent hash | Low-memory bucket assignment |
| Hash / range partitioning | Database sharding |
| LRU / LFU / ARC / TinyLFU | Cache eviction |
| Write-through / write-back / cache-aside | Cache/database coordination |
| Bloom / Cuckoo filters | Avoiding unnecessary disk/network lookups |
| HyperLogLog | Approximate unique counts |
| Count-Min Sketch | Approximate hot-key tracking |
| Merkle trees | Replica comparison and integrity |

## Distributed coordination and consistency
| Algorithm / pattern | Real-world application |
|---|---|
| Lamport clocks | Ordering distributed events |
| Vector clocks | Detecting concurrent updates |
| Leader election | Coordinating replicated services |
| Raft | Replicated logs and metadata services |
| Paxos | Consensus and replicated state |
| Quorum reads/writes | Replica consistency/availability trade-offs |
| Gossip / SWIM-style membership | Cluster membership and failure suspicion |
| CRDTs | Conflict-tolerant collaborative data |
| Two-phase commit | Atomic transactions across participants |
| Sagas | Long-running distributed workflows |

## Storage engines and databases
| Algorithm / structure | Real-world application |
|---|---|
| B-tree / B+ tree | Database indexes |
| Log-structured merge tree | Write-optimized storage |
| Compaction: leveled/tiered | LSM maintenance |
| WAL | Crash recovery and durability |
| MVCC | Concurrent transactions |
| OCC | Low-contention transaction processing |
| Locking and deadlock detection | Safe concurrent updates |
| External merge sort | Large-scale database sorting |
| SSTable Bloom filters | Reducing storage reads |
| Columnar encoding/compression | Analytics warehouses |

## Traffic, queues, and resource control
| Algorithm / pattern | Real-world application |
|---|---|
| Round robin / weighted round robin | Basic load balancing |
| Least connections / least requests | Adaptive traffic distribution |
| Power of two choices | Low-overhead load balancing |
| Consistent-hash routing | Session and cache affinity |
| Token bucket / leaky bucket | API rate limiting |
| FIFO / priority / fair queuing | Network and job scheduling |
| Backpressure | Preventing overload propagation |
| Exponential backoff with jitter | Resilient retries |
| Circuit breaker / bulkhead | Containing dependency failures |
| Work stealing | Parallel task scheduling |

## Messaging and stream processing
| Algorithm / pattern | Real-world application |
|---|---|
| Producer-consumer queues | Background processing |
| Partitioned logs | Scalable event streaming |
| At-most/at-least-once delivery | Messaging semantics |
| Idempotency keys and deduplication | Safe payment/order retries |
| Transactional outbox / CDC | Reliable event publication |
| Tumbling/sliding/session windows | Real-time analytics |
| Event-time watermarks | Late-arriving event handling |
| MapReduce / dataflow | Large-scale batch computation |
| Stream joins and state stores | Real-time enrichment |

## Reliability and networking
| Algorithm / pattern | Real-world application |
|---|---|
| Failure detectors and heartbeats | Detecting unhealthy nodes |
| Replication and anti-entropy | Repairing replica divergence |
| Checkpointing and replay | Restoring long-running jobs |
| Read repair | Healing replicated data |
| Hedged requests | Reducing tail latency with load safeguards |
| Graceful degradation / admission control | Preserving critical paths |
| Consistent snapshots | Backups and distributed state capture |
| TCP Reno / CUBIC / BBR | Adapting send rate to network conditions |
| Link-state / distance-vector routing | Network path discovery |
| CDN placement, anycast, service discovery | Global content and traffic routing |

## Modern AI infrastructure
| Technique | Real-world application | Maturity |
|---|---|---|
| Continuous batching | Accelerator utilization for inference | Production technique |
| Prefill/decode disaggregation | Separate prompt processing from token generation | Emerging/research |
| KV-cache paging and block management | Long-context inference | Production technique / active research |
| Prefix caching | Reuse shared prompt computation | Production technique |
| Tensor/pipeline/data parallelism | Scale training and inference | Production technique |
| GPU-aware scheduling | Allocate heterogeneous accelerators | Production technique / active research |
| Speculative decoding | Reduce autoregressive latency | Production technique / active research |
| Quantization | Reduce model memory and compute | Production technique |
| Edge-cloud placement | Balance latency, privacy, and capacity | Research/experimental |

## Research watch
Track new work in LLM serving and scheduling; heterogeneous compute and memory tiering; checkpoint/KV-cache storage; decentralized and edge learning; adaptive load balancing; consensus failure diagnosis; and cloud-native distributed systems for AI. Reproduce results against a baseline before calling a technique effective.

## Required record for every topic
Small simulator/reference implementation; correctness tests; failure-injection tests where applicable; workload generator; latency percentiles, throughput, memory and availability metrics; trade-off notes; stable references. For consensus and replication test partitions, crashes, restarts, duplicate/delayed messages, and stale reads.
