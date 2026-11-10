"""Design-as-code — LRU Cache (LeetCode 146)

Design a cache with a fixed capacity that evicts the Least Recently Used key.

    cache = LRUCache(capacity)
    cache.get(key)        -> value, or -1 if the key is missing
    cache.put(key, value) -> insert or update; evict the LRU key if over capacity

3 versions to solve:
  V1. dict + list                 get O(n), put O(n)   (the "it works" version)
  V2. OrderedDict                 get O(1), put O(1)   (the Python answer)
  V3. dict + doubly linked list   get O(1), put O(1)   (the "no library" answer)

RULE: before writing any code, fill in the REQUIREMENTS block below.
Every line there becomes a line of code. Then say the target complexity out loud.

Run:  python practice/design/lru_cache.py
"""

from collections import OrderedDict


# ─────────────────────────────────────────────────────────────
# REQUIREMENTS — write these yourself first (aim for 6+ lines)
#
#   1. Cache has a limited size
#   2. When value updated it becomes most recent
#   3. When cache is full. it will delete the least used item
#   4. get(key) returns a value if key exist
#   5. get(key) returns -1 when key does not exist
#   6. put(key, value) inserts a new pair in the cache

# Questions to ask the interviewer:
#   - Should key aand value be integer?
#   - Should updating an existing key count as recent use?
#   ───────────────────────────────────────────────────────────


# ─────────────────────────────────────────────────────────────
# V1 — dict + list.  Target: get O(n), put O(n)
# ─────────────────────────────────────────────────────────────

class LRUCacheList:
    def __init__(self, capacity:int):
        self.capacity = capacity
        self.cache = {}
        self.mostrecent = []

    def get(self,key:int) -> int:
         if key not in self.cache:
             return -1
         self.mostrecent.remove(key)
         self.mostrecent.append(key)
         return self.cache[key]

    def put(self, key:int, value: int) -> None:
        if self.capacity == 0:
            return

        if key in self.cache:
            self.mostrecent.remove(key)
        elif len(self.cache) == self.capacity:
            least_key = self.mostrecent.pop(0)
            del self.cache[least_key]
    
        self.cache[key] =  value
        self.mostrecent.append(key)



# ─────────────────────────────────────────────────────────────
# V2 — OrderedDict.  Target: get O(1), put O(1)
# Hint: two methods do all the work. Name them before you code.
# ─────────────────────────────────────────────────────────────
class LRUCacheOrdered:
    def __init__(self, capacity: int):
        pass

    def get(self, key: int) -> int:
        pass

    def put(self, key: int, value: int) -> None:
        pass


# ─────────────────────────────────────────────────────────────
# V3 — dict + doubly linked list.  Target: get O(1), put O(1)
# Hint: dummy head + dummy tail, and two helpers: _remove(node), _add_to_end(node)
# ─────────────────────────────────────────────────────────────
class Node:
    def __init__(self, key: int = 0, value: int = 0):
        pass


class LRUCacheLinked:
    def __init__(self, capacity: int):
        pass

    def get(self, key: int) -> int:
        pass

    def put(self, key: int, value: int) -> None:
        pass


# ─────────────────────────────────────────────────────────────
# Tests — do not edit
# ─────────────────────────────────────────────────────────────
def check(cls) -> None:
    # basic get / put / eviction
    c = cls(2)
    c.put(1, 1)
    c.put(2, 2)
    assert c.get(1) == 1, "get existing key"
    c.put(3, 3)                      # evicts 2 (1 was just used)
    assert c.get(2) == -1, "LRU key must be evicted"
    c.put(4, 4)                      # evicts 1
    assert c.get(1) == -1, "get must refresh recency"
    assert c.get(3) == 3
    assert c.get(4) == 4

    # missing key
    c = cls(1)
    assert c.get(99) == -1, "missing key returns -1"

    # update existing key: new value, no eviction, counts as a use
    c = cls(2)
    c.put(1, 1)
    c.put(2, 2)
    c.put(1, 10)                     # update, 1 is now most recent
    assert c.get(1) == 10, "put on existing key must update the value"
    c.put(3, 3)                      # evicts 2, not 1
    assert c.get(2) == -1, "put on existing key must refresh recency"
    assert c.get(1) == 10, "update must not evict"

    # capacity 1
    c = cls(1)
    c.put(1, 1)
    c.put(2, 2)
    assert c.get(1) == -1
    assert c.get(2) == 2


if __name__ == "__main__":
    for cls in (LRUCacheList, LRUCacheOrdered, LRUCacheLinked):
        try:
            check(cls)
            print(f"PASS  {cls.__name__}")
        except AssertionError as e:
            print(f"FAIL  {cls.__name__}: {e}")
