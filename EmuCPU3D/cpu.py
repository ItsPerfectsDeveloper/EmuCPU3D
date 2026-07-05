from opcodes import *
from registers import Registers
import pygame

class CPU:
    def __init__(self, memory, gpu):
        self.memory = memory
        self.gpu = gpu
        self.r = Registers()
        self.running = True

        # Instruction format table (MUST be here)
        self.INSTR = {
            CLEAR: [],
            DRAW: [],
            HALT: [],

            COLOR: ["u8", "u8", "u8"],
            PIXEL: ["u8", "u8"],
            LINE:  ["u8", "u8", "u8", "u8"],

            VERTEX: ["i32", "i32", "i32"],
            CAMERA: ["i32", "i32", "i32"],

            TRI: ["u8", "u8", "u8"],
            
            # ROTATION (BETA)
            ROTATEX: ["i32"],
            ROTATEY: ["i32"],
            ROTATEZ: ["i32"],
            MOUSE: [],
            TEXT: ["i32", "i32", "str"],
            LOADMODEL: ["str"],
            
            LOAD: ["u8", "i32"],
            ADD: ["u8", "u8"],
            SUB: ["u8", "u8"],
            TEXT3D: ["i32", "i32", "i32", "str"],
            ROTATETEXT: ["i32"]

        }

    # ----------------- FETCHERS

    def fetch(self):
        val = self.memory.read(self.r.PC)
        self.r.PC += 1
        return val

    def fetch32(self):
        b1 = self.memory.read(self.r.PC)
        b2 = self.memory.read(self.r.PC + 1)
        b3 = self.memory.read(self.r.PC + 2)
        b4 = self.memory.read(self.r.PC + 3)

        self.r.PC += 4

        return int.from_bytes(
            bytes([b1, b2, b3, b4]),
            byteorder="little",
            signed=True
        )
    def fetch_string(self):
        length = self.fetch()

        data = bytearray()

        for _ in range(length):
            data.append(self.fetch())

        return data.decode("utf-8")
    # ----------------- EXECUTE

    def execute(self):
        if self.r.PC >= self.program_size:
            self.running = False
            return
        opcode = self.fetch()

        # HALT must be FIRST special case
        if opcode == HALT:
            self.running = False
            return

        fmt = self.INSTR.get(opcode)
        
        if opcode not in self.INSTR:
            raise Exception(f"INVALID OPCODE {opcode} at PC={self.r.PC}")
        
        # print("PC:", self.r.PC, "OP:", opcode)

        if fmt is None:
            raise Exception(f"Unknown opcode {opcode}")

        args = []

        for t in fmt:
            if t == "u8":
                args.append(self.fetch())

            elif t == "i32":
                args.append(self.fetch32())

            elif t == "str":
                args.append(self.fetch_string())

        # ----------------- DISPATCH

        if opcode == CLEAR:
            print("R0 =", self.r.reg[0], "R1 =", self.r.reg[1])
            self.gpu.clear()
            
        elif opcode == LOADMODEL:
            print("R0 =", self.r.reg[0], "R1 =", self.r.reg[1])
            filename = args[0]
            self.gpu.load_model(filename)

        elif opcode == COLOR:
            print("R0 =", self.r.reg[0], "R1 =", self.r.reg[1])
            self.gpu.set_color(*args)

        elif opcode == PIXEL:
            print("R0 =", self.r.reg[0], "R1 =", self.r.reg[1])
            self.gpu.pixel(*args)

        elif opcode == LINE:
            print("R0 =", self.r.reg[0], "R1 =", self.r.reg[1])
            self.gpu.line(*args)

        elif opcode == VERTEX:
            print("R0 =", self.r.reg[0], "R1 =", self.r.reg[1])
            self.gpu.vertex(*args)

        elif opcode == TRI:
            print("R0 =", self.r.reg[0], "R1 =", self.r.reg[1])
            self.gpu.tri(*args)

        elif opcode == DRAW:
            print("R0 =", self.r.reg[0], "R1 =", self.r.reg[1])
            pass

        elif opcode == CAMERA:
            print("R0 =", self.r.reg[0], "R1 =", self.r.reg[1])
            self.gpu.camera_x, self.gpu.camera_y, self.gpu.camera_z = args
        elif opcode == ROTATEX:
            print("R0 =", self.r.reg[0], "R1 =", self.r.reg[1])
            self.gpu.rotation_x = args[0]

        elif opcode == ROTATEY:
            print("R0 =", self.r.reg[0], "R1 =", self.r.reg[1])
            self.gpu.rotation_y = args[0]

        elif opcode == ROTATEZ:
            print("R0 =", self.r.reg[0], "R1 =", self.r.reg[1])
            self.gpu.rotation_z = args[0]
        elif opcode == MOUSE:
            print("R0 =", self.r.reg[0], "R1 =", self.r.reg[1])
            mx, my = pygame.mouse.get_pos()

            self.gpu.rotation_y = (mx - 320) * 0.5
            self.gpu.rotation_x = -(my - 240) * 0.5
        elif opcode == TEXT:
            print("R0 =", self.r.reg[0], "R1 =", self.r.reg[1])
            x, y, text = args
            print(args)
            self.gpu.text(x, y, text)
        elif opcode == LOAD:
            print("R0 =", self.r.reg[0], "R1 =", self.r.reg[1])
            reg, value = args
            self.r.reg[reg] = value
        elif opcode == ADD:
            print("R0 =", self.r.reg[0], "R1 =", self.r.reg[1])
            dst, src = args
            self.r.reg[dst] += self.r.reg[src]
        elif opcode == SUB:
            print("R0 =", self.r.reg[0], "R1 =", self.r.reg[1])
            dst, src = args
            self.r.reg[dst] -= self.r.reg[src]
        elif opcode == TEXT3D:
            x, y, z, text = args
            self.gpu.text3d(x, y, z, text)
        elif opcode == ROTATETEXT:
            self.gpu.rotate_text(args[0])
        
        else:
            raise Exception(f"Unhandled opcode {opcode}")

    # -----------------

    def run(self):
        while self.running:
            if self.r.PC >= self.program_size:
                self.running = False
            break

        self.execute()