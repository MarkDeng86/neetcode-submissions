from collections import OrderedDict

class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.min_freq = 0
        # key -> [value, freq]
        self.kf_map: dict[int, list[int]] = {}
        # freq -> OrderedDict of keys (LRU order)
        self.freq_map: dict[int, OrderedDict[int, None]] = {}
        
    def _add_to_bucket(self, freq: int, key: int) -> None:
        bucket = self.freq_map.get(freq)
        if bucket is None: 
            bucket = OrderedDict()
            self.freq_map[freq] = bucket
        bucket[key] = None    
    
    # handle update on freq
    def _promote(self, key: int, new_val: int | None = None) -> int:
        val, freq = self.kf_map[key]
        if new_val is not None:
            val = new_val
        
        bucket = self.freq_map[freq]
        del bucket[key]

        if not bucket:
            del self.freq_map[freq]
            if self.min_freq == freq:
                self.min_freq +=1
        
        self.kf_map[key] = [val, freq+1]
        self._add_to_bucket(freq+1, key)
        return val

    def get(self, key: int) -> int:
        if self.capacity <= 0 or key not in self.kf_map:
            return -1
        return self._promote(key)
            

    def put(self, key: int, value: int) -> None:
        if self.capacity <= 0:
            return 
        
        # update existing key with new value
        if key in self.kf_map:
            self._promote(key, new_val=value)
            return
        
        # count of key exceeds capacity, need eviction 
        if len(self.kf_map) >= self.capacity:
            min_bucket = self.freq_map[self.min_freq]
            evict_key, _ = min_bucket.popitem(last=False) # first item in OrderedDict for LRU
            if not min_bucket:
                del self.freq_map[self.min_freq]
            del self.kf_map[evict_key]
        
        # when adding new key
        self.kf_map[key] = [value, 1]
        self._add_to_bucket(1, key)
        self.min_freq = 1


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)