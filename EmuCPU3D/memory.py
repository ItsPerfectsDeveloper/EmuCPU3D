class Memory:
    def __init__(self, size=1024 * 1024):
        self.data = bytearray(size)

    def load(self, program):
        for i, b in enumerate(program):
            self.data[i] = b

    def read(self, addr):
        return self.data[addr]

    def write(self, addr, value):
        self.data[addr] = value