class Counter:
    def __init__(self):
        self.n = 0
    def tick(self):
        self.n += 1
    def reset(self):
        self.n = 0

c = Counter()
c.tick(); c.tick(); c.tick()
d = Counter()
d.tick()
c.reset()
print(c.n, d.n)