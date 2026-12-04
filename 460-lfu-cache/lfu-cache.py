class LFUCache:

    def __init__(self, capacity: int):
        from collections import defaultdict, OrderedDict

        self.capacity = capacity
        self.min_freq = 0
        self.cache = {}
        self.freq = defaultdict(OrderedDict)

    def update(self, key):
        value, count = self.cache[key]

        del self.freq[count][key]

        if not self.freq[count]:
            del self.freq[count]
            if self.min_freq == count:
                self.min_freq += 1

        self.cache[key] = (value, count + 1)
        self.freq[count + 1][key] = None

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        value, count = self.cache[key]
        self.update(key)

        return value

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return

        if key in self.cache:
            self.cache[key] = (value, self.cache[key][1])
            self.update(key)
            return

        if len(self.cache) >= self.capacity:
            lfu_key, _ = self.freq[self.min_freq].popitem(last=False)
            del self.cache[lfu_key]

        self.cache[key] = (value, 1)
        self.freq[1][key] = None
        self.min_freq = 1