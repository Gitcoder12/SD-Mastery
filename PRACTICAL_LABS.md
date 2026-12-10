# Systems Design Practical Labs

Build a miniature system first; expand only after correctness is demonstrated.

1. Rate limiter — token/leaky bucket. Application: API burst protection.
2. Cache cluster simulator — LRU/LFU, consistent hashing, node changes. Application: distributed cache.
3. URL shortener storage — key lookup, B-tree/LSM concepts, Bloom filter. Application: high-read lookup.
4. Replicated key-value store — primary/replica and quorum tests. Application: distributed database.
5. Consensus lab — Raft state machine with deterministic network simulation. Application: metadata coordination.
6. Membership lab — heartbeats, gossip, suspicion, recovery. Application: cluster management.
7. Job queue — retries, jitter, idempotency, dead-letter queue, backpressure. Application: background jobs.
8. Reliable event publishing — transactional outbox and deduplication. Application: order/payment events.
9. Storage engine — WAL, SSTables, compaction, Bloom filter. Application: embedded key-value database.
10. AI inference scheduler — batching, queue policies, KV-cache budget, GPU capacity. Application: LLM serving.
11. Failure-injection observability — latency percentiles, throughput, dropped/duplicated/delayed messages. Application: SRE.
12. Research reproduction — recent systems/AI-infrastructure paper against a baseline.

For distributed labs test crashes, network delay, duplicate messages, partitions, restarts, and overload. Record guarantees and non-guarantees.
