class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.array = [None] * capacity

    def get(self, i: int) -> int:
        print(self.array[i])
        return self.array[i]

    def set(self, i: int, n: int) -> None:
        self.array[i] = n

    def pushback(self, n: int) -> None:
        print(self.array)
        if self.size == self.capacity:
            self.resize()
        for i, val in enumerate(self.array):
            if val == None:
                self.set(i, n)
                self.size += 1
                print(self.array, self.size)
                break

    def popback(self) -> int:
        if self.array[-1] != None:
            val = self.array[-1]
            self.array[-1] = None
            self.size -= 1
            return val
        for i, ele in enumerate(self.array):
            if ele == None:
                val = self.array[i - 1]
                self.array[i - 1] = None
                self.size -= 1
                return val

    def resize(self) -> None:
        self.array = self.array + ([None] * self.capacity)
        self.capacity *= 2

    def getSize(self) -> int:
        return self.size
    
    def getCapacity(self) -> int:
        return self.capacity
