class LRUCache:

    def __init__(self, capacity: int):
        self.cache={}
        

    def get(self, key: int) -> int:
        if key in self.cache: return cache[key]
        return -1
        

    def put(self, key: int, value: int) -> None:
        if len(cache) < capacity and key in self.cache:
            cache[key] = value
        elif len(cache) > capacity:
            cache.pop(key)
        else: cache[key]=value

        
