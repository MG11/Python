class RandomizedSet:

    def __init__(self):
        self.arr = []
        self.d = {}
        
    def insert(self, val: int) -> bool:
        if val in self.d:
            return False
        self.d[val] = len(self.arr)
        self.arr.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self.d:
            return False
        idx = self.d[val]
        self.arr[idx] = self.arr[-1]
        self.d[self.arr[-1]] = idx
        del self.d[val]
        del self.arr[-1]
        return True

    def getRandom(self) -> int:
        return random.choice(self.arr)
        


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()
