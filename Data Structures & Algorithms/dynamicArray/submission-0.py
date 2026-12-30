class DynamicArray:
    
    def __init__(self, cap: int):
        self.cap = cap
        self.lent = 0
        self.arr = [0] * self.cap

    
    def get(self, i: int) -> int:
        return self.arr[i]

    
    def set(self, i: int, n: int) -> None:
        self.arr[i] = n

    
    def pushback(self, n: int) -> None:
        if self.lent == self.cap:
            self.resize()
            
       
        self.arr[self.lent] = n
        self.lent += 1

    
    def popback(self) -> int:
        if self.lent > 0:
            
            self.lent -= 1
        
        return self.arr[self.lent]

    def resize(self) -> None:
       
        self.cap = 2 * self.cap
        new_arr = [0] * self.cap 
        
        
        for i in range(self.lent):
            new_arr[i] = self.arr[i]
        self.arr = new_arr

    def getSize(self) -> int:
        return self.lent
    
    def getCapacity(self) -> int:
        return self.cap