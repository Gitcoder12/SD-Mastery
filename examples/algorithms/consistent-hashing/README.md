# Consistent Hashing

**Status:** Established distributed-systems technique  
**Current verdict:** Keep the current implementation as a deterministic learning baseline. It is not yet a production-grade shard router.

## What problem does it solve?

Map keys to nodes so that adding or removing a node moves only a fraction of keys, rather than remapping almost everything as modulo hashing often does.

A ring places node replicas and keys in a deterministic hash space. A key is assigned to the first ring point clockwise from its hash, wrapping to the first point if necessary.

## Example 1 — cache cluster

Three cache nodes A, B, C own key ranges around a ring. Add node D: only keys in the ring interval now owned by D move to D. Most other keys retain their owner, preserving cache locality.

## Example 2 — node removal

If B fails and is removed, only keys previously assigned to B move to their next clockwise owner. This limits remapping compared with `hash(key) % node_count`, where changing the node count can reshuffle most keys.

## Example 3 — virtual nodes and skew

A physical node receives many virtual positions on the ring. This reduces imbalance from unlucky placement of a small number of node points. More replicas usually improve statistical balance but increase memory and update work.

## Example 4 — heterogeneous capacity

If node A has twice the capacity of B, assign A more virtual nodes (weighted placement). The current implementation gives each node the same replica count, so it does not model heterogeneous capacity.

## Example 5 — hot keys

Consistent hashing does not split a single hot key across nodes. A hot key can overload its owner even if overall key distribution is balanced. Use request-level replication, key salting where semantics permit, or a hot-key-aware routing layer.

## Complexity and limits

With R replicas per node and N nodes, ring construction/update sorts O(NR) points; lookup is O(log(NR)) due to binary search. The current code rebuilds and sorts the full point list on each node addition/removal, which is simple but costly for frequent membership changes.

Hash collisions are not explicitly handled as a distinct tie condition, and the ring uses SHA-256 for deterministic placement rather than a claim of cryptographic security for routing.

## Alternatives: can we do better?

| Requirement | Better fit |
|---|---|
| Simple stable shard placement | Consistent hashing |
| Better balance with arbitrary node weights | Weighted rendezvous hashing or weighted ring |
| Minimal memory and fast bucket mapping | Jump consistent hash (fixed ordered bucket set) |
| Need explicit node weights and straightforward scoring | Rendezvous / highest-random-weight hashing |
| Range scans and ordered keys | Range partitioning, not hash partitioning |
| Hot-key protection | Replication/caching/hot-key detection; changing the hash algorithm alone does not solve it |

## Is the current implementation safe for now?

**Good enough for deterministic examples and small simulations. Not ready to route production traffic.** Before production, add explicit collision/tie handling, weighted nodes, bulk construction, incremental data structures if membership churn is frequent, distribution/rebalance metrics, and tests that quantify key movement when nodes join/leave. Define behavior for duplicate or non-string node identifiers.

Do not claim that one alternative is universally superior. Benchmark uniform and Zipf-like key distributions, several cluster sizes, membership churn, lookup throughput, memory, and moved-key fraction.

## Runnable example

```python
from sd_mastery.systems import ConsistentHashRing

ring = ConsistentHashRing(["cache-a", "cache-b", "cache-c"], replicas=100)
before = {key: ring.get_node(key) for key in range(1000)}
ring.add_node("cache-d")
after = {key: ring.get_node(key) for key in range(1000)}
moved = sum(before[key] != after[key] for key in before)
print(f"keys moved: {moved}/1000")
```

The exact count depends on the hash ring configuration; run the code rather than copying an expected number into a report.
