
class MyBinaryWords():

    def __init__(self, size):
        self._size = size

    def cardinality(self):
        return 2**(self._size)

    def __iter__(self):
        n = self._size
        if n == 0:
            yield tuple()
            return
        Bn1 = MyBinaryWords(n-1)
        for w in Bn1:
            yield w + (0,)
            yield w + (1,)

    def first(self):
        for w in self:
            return w

    def rank(self, w):
        n = self._size
        if len(w) != n:
            raise ValueError
        if n == 0:
            return 0      
        Bn1 = MyBinaryWords(n-1)
        if w[0] == 0:
            return Bn1.rank(w[1:])
        else:
            return Bn1.cardinality() + Bn1.rank(w[1:])

    def unrank(self, k):
        n = self._size
        if k >= self.cardinality():
            raise ValueError
        if n == 0:
            return tuple()
        Bn1 = MyBinaryWords(n-1)
        if k < Bn1.cardinality():
            return (0,) + Bn1.unrank(k)
        else:
            return (1,) + Bn1.unrank(k - Bn1.cardinality())

    def prev_gray(self, w, ind = 0):
        if ind >= len(w):
            return False
        if w[ind] == 1:
            if not self.next_gray(w, ind+1):
                w[ind] = 0
            return True
        else:
            return self.prev_gray(w, ind+1)
    
    def next_gray(self, w, ind = 0):
        if ind >= len(w):
            return False
        if w[ind] == 0:
            if not self.next_gray(w, ind+1):
                w[ind] = 1
            return True
        else:
            return self.prev_gray(w, ind+1)

    def iter_gray(self):
        w = [0 for i in range(self._size)]
        yield tuple(w)
        while self.next_gray(w):
            yield tuple(w)
        
        
        
    