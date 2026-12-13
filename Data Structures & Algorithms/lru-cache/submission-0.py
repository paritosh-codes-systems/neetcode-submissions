class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cached = {}

    def get(self, key: int) -> int:
        if key in self.cached:
            value = self.cached[key]
            del self.cached[key]
            self.cached[key] = value
            return value

        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cached:
            del self.cached[key]
        elif len(self.cached) == self.capacity:
            first_key = next(iter(self.cached))
            del self.cached[first_key]

        self.cached[key] = value

