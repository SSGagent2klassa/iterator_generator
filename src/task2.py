class CyclicIterator:
    def __init__(self, iterable):
        self._iterable = iterable
        self._index = -1

    def __iter__(self):
        return self
    
    def __next__(self):
        self._index += 1
        self._index = self._index % len(self._iterable)
        return self._iterable[self._index]
    
iterator = CyclicIterator('abc')

for i, value in enumerate(iterator):
    if i > 10:
        break
    print(value)