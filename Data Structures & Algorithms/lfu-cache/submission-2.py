# alt solution using minHeap
import heapq

class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.tick = 0
        # key -> [value, freq, last_tick]
        self.key_map: dict[int, list[int]] = {}
        # min-heap of (freq, last_tick, key)
        self.heap: list[tuple[int,int,int]] = []

    def _touch(self, key: int, value: int | None = None) -> int:
        self.tick +=1
        val, freq, _ = self.key_map[key]
        if value is not None:
            val = value
        new_freq = freq + 1
        self.key_map[key] = [val, new_freq, self.tick]
        heapq.heappush(self.heap, (new_freq, self.tick, key))
        return val

    def get(self, key: int) -> int:
        if self.capacity <= 0 or key not in self.key_map:
            return -1
        return self._touch(key)

    def put(self, key: int, value: int) -> None:
        if self.capacity <= 0:
            return
        
        if key in self.key_map:
            self._touch(key, value)
            return
        
        if len(self.key_map) >= self.capacity:
            while self.heap:
                freq, ts, candidate = heapq.heappop(self.heap)
                entry = self.key_map[candidate]
                # valid only if candidate is still in cache with matching freq & tick
                if entry is not None and entry[1] == freq and entry[2] == ts:
                    del self.key_map[candidate]
                    break
        
        self.tick +=1
        self.key_map[key] = [value, 1, self.tick]
        heapq.heappush(self.heap, (1, self.tick, key))



# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)