class Registers:
    def __init__(self):
        # 16 general-purpose 32-bit registers
        self.reg = [0] * 16

        # Program Counter
        self.PC = 0

        # Stack Pointer
        self.SP = 0xE0000

        # Flags
        self.flags = {
            "Z": False,
            "N": False,
            "C": False,
            "O": False,
        }

    def read(self, reg):
        return self.reg[reg]

    def write(self, reg, value):
        self.reg[reg] = value & 0xFFFFFFFF