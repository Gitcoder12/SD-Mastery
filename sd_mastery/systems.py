"""Small, deterministic systems primitives for the first practical labs."""
import hashlib


class TokenBucket:
    """Thread-unsafe token bucket. Inject a clock for deterministic tests."""
    def __init__(self, capacity, refill_rate, clock):
        if capacity <= 0 or refill_rate < 0:
            raise ValueError("capacity must be positive and refill_rate non-negative")
        self.capacity = float(capacity)
        self.refill_rate = float(refill_rate)
        self.tokens = float(capacity)
        self.clock = clock
        self.updated_at = clock()

    def allow(self, cost=1):
        if cost <= 0:
            raise ValueError("cost must be positive")
        now = self.clock()
        elapsed = max(0.0, now - self.updated_at)
        self.tokens = min(self.capacity, self.tokens + elapsed * self.refill_rate)
        self.updated_at = now
        if self.tokens < cost:
            return False
        self.tokens -= cost
        return True


class ConsistentHashRing:
    """Minimal consistent-hash ring with virtual nodes and deterministic placement."""
    def __init__(self, nodes=(), replicas=100):
        if replicas <= 0:
            raise ValueError("replicas must be positive")
        self.replicas = replicas
        self._ring = {}
        self._points = []
        for node in nodes:
            self.add_node(node)

    @staticmethod
    def _hash(value):
        return int(hashlib.sha256(str(value).encode("utf-8")).hexdigest(), 16)

    def add_node(self, node):
        if node in self._ring:
            return
        points = [self._hash(f"{node}:{i}") for i in range(self.replicas)]
        self._ring[node] = points
        self._points = sorted(self._points + [(point, node) for point in points])

    def remove_node(self, node):
        if node not in self._ring:
            return
        del self._ring[node]
        self._points = sorted((point, owner) for point, owner in self._points if owner != node)

    def get_node(self, key):
        if not self._points:
            raise LookupError("the hash ring has no nodes")
        point = self._hash(key)
        low, high = 0, len(self._points)
        while low < high:
            mid = (low + high) // 2
            if self._points[mid][0] < point:
                low = mid + 1
            else:
                high = mid
        return self._points[low % len(self._points)][1]
