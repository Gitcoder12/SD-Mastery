# Token Bucket Rate Limiter

**Status:** Established production technique  
**Current verdict:** Keep as a simple deterministic reference model. Do not deploy this exact class as a concurrent or distributed limiter.

## What problem does it solve?

A token bucket controls the average rate while allowing a bounded burst. Tokens refill over time up to a capacity. A request is accepted only when enough tokens exist.

Parameters:
- capacity: maximum burst size;
- refill rate: tokens added per second;
- cost: tokens consumed by one request;
- clock: injected time source.

## Example 1 — API quota

Capacity = 10 tokens; refill = 2 tokens/second. Ten one-token requests can pass immediately. An eleventh request is rejected. After 0.5 seconds, one token is available again.

## Example 2 — expensive endpoints

A normal request costs 1 token; a report-generation request costs 5. With capacity 10, the system can admit two expensive reports at once from a full bucket, or a mixture of cheap and expensive calls. Weighted cost is more expressive than a simple request counter.

## Example 3 — burst after idle time

Capacity = 5; refill = 1 token/second. After 20 idle seconds the bucket still contains at most 5 tokens, not 20. The capacity clamps accumulated tokens, preventing an unlimited burst.

## Example 4 — clock moves backwards

The implementation clamps negative elapsed time to zero, so a backward clock adjustment does not create negative refill. For production, use a monotonic clock rather than wall-clock time.

## Example 5 — multiple application workers

Two workers each keep their own local bucket with capacity 10. Together they may admit up to 20 burst tokens. A local in-memory limiter does not enforce one global quota across replicas.

## Complexity and limits

- Time: O(1) per `allow` call.
- Space: O(1) per bucket.
- Current implementation is explicitly thread-unsafe.
- Floating-point refill can introduce tiny precision effects; define rounding policy if exact accounting is required.

## Alternatives: can we do better?

| Requirement | Better fit |
|---|---|
| Smooth average rate, bounded burst | Token bucket |
| Strictly smooth output pacing | Leaky bucket / queue-based shaper |
| Fixed calendar windows | Fixed-window counter (simple, but boundary bursts) |
| Lower boundary burst error | Sliding-window log or approximate sliding-window counter |
| One quota across many replicas | Atomic shared store/script or dedicated rate-limit service |
| Very high throughput per process | Carefully synchronized local limiter, sharded counters, or approximate admission policy with explicit error bounds |

## Is the current implementation safe for now?

**Safe as a deterministic teaching simulator under single-threaded use. Not safe as a shared production limiter.** Before deployment, add concurrency control or atomic state transitions, monotonic-clock default, validation that cost does not exceed capacity (or document permanent rejection), metrics for allowed/rejected/refilled requests, and distributed consistency/partition behavior.

Tests should cover full bucket, empty bucket, exact refill boundary, fractional refill, cost greater than capacity, backward clock, long idle periods, and concurrent calls.

## Runnable example

```python
from sd_mastery.systems import TokenBucket

now = [0.0]
bucket = TokenBucket(capacity=2, refill_rate=1, clock=lambda: now[0])
print(bucket.allow())  # True
print(bucket.allow())  # True
print(bucket.allow())  # False
now[0] += 1
print(bucket.allow())  # True
```
