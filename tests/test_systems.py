import unittest
from sd_mastery.systems import TokenBucket, ConsistentHashRing


class FakeClock:
    def __init__(self):
        self.now = 0.0
    def __call__(self):
        return self.now
    def advance(self, seconds):
        self.now += seconds


class SystemsTests(unittest.TestCase):
    def test_token_bucket_capacity_and_refill(self):
        clock = FakeClock()
        bucket = TokenBucket(capacity=2, refill_rate=1, clock=clock)
        self.assertTrue(bucket.allow())
        self.assertTrue(bucket.allow())
        self.assertFalse(bucket.allow())
        clock.advance(1)
        self.assertTrue(bucket.allow())

    def test_token_bucket_validation(self):
        with self.assertRaises(ValueError):
            TokenBucket(0, 1, lambda: 0)

    def test_consistent_hash_ring(self):
        ring = ConsistentHashRing(["node-a", "node-b"], replicas=30)
        first = ring.get_node("customer-42")
        self.assertIn(first, {"node-a", "node-b"})
        ring.add_node("node-c")
        self.assertIn(ring.get_node("customer-42"), {"node-a", "node-b", "node-c"})
        ring.remove_node("node-c")
        self.assertIn(ring.get_node("customer-42"), {"node-a", "node-b"})

    def test_empty_ring(self):
        with self.assertRaises(LookupError):
            ConsistentHashRing().get_node("key")


if __name__ == "__main__":
    unittest.main()
