class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}

    def get(self, key: int) -> int:
        if key in self.cache:
            value = self.cache.pop(key) # take it out
            self.cache[key] = value # put it back in 
            return value
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            # update the value of the key
            # we need to remove the old copy first
            self.cache.pop(key)
            # add it back in to update
            self.cache[key] = value
            # check capacity
        elif len(self.cache) == self.capacity:
            oldest = next(iter(self.cache))
            del(self.cache[oldest]) # remove it and add the next one since we have space now
            self.cache[key] = value
        else:
            self.cache[key] = value

