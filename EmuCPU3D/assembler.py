from opcodes import *
import struct

OPCODES = {
    "CLEAR": CLEAR,
    "COLOR": COLOR,
    "PIXEL": PIXEL,
    "LINE": LINE,
    "VERTEX": VERTEX,
    "TRI": TRI,
    "DRAW": DRAW,
    "HALT": HALT,
    "CAMERA": CAMERA,
    "ROTATEX": ROTATEX,
    "ROTATEY": ROTATEY,
    "ROTATEZ": ROTATEZ,
    "MOUSE": MOUSE,
    "TEXT": TEXT,
    "LOADMODEL": LOADMODEL,
    "LOAD": LOAD,
    "ADD": ADD,
    "SUB": SUB,
    "TEXT3D": TEXT3D,
    "ROTATETEXT": ROTATETEXT
}

# instruction format rules (MUST MATCH CPU)
FMT = {
    "CLEAR": [],
    "DRAW": [],
    "HALT": [],

    "COLOR": ["u8", "u8", "u8"],
    "PIXEL": ["u8", "u8"],
    "LINE":  ["u8", "u8", "u8", "u8"],

    "TRI": ["u8", "u8", "u8"],

    "VERTEX": ["i32", "i32", "i32"],
    "CAMERA": ["i32", "i32", "i32"],
    
    "ROTATEX": ["i32"],
    "ROTATEY": ["i32"],
    "ROTATEZ": ["i32"],
    "MOUSE": [],
    
    "TEXT": ["i32", "i32", "str"],
    "LOADMODEL": ["str"],
    "LOAD": ["u8", "i32"],
    "ADD": ["u8", "u8"],
    "SUB": ["u8", "u8"],
    "TEXT3D": ["i32", "i32", "i32", "str"],
    "ROTATETEXT": ["i32"]
}

def assemble(filename):
    program = bytearray()

    with open(filename, "r") as f:
        for line in f:
            line = line.strip()

            if not line or line.startswith("#") or line.startswith(";"):
                continue

            parts = line.split()
            opcode_name = parts[0].upper()
            args = parts[1:]

            opcode = OPCODES[opcode_name]
            program.append(opcode)

            # ----- TEXT SPECIAL CASE -----
            if opcode_name == "TEXT":
                x = int(args[0])
                y = int(args[1])

                text = " ".join(args[2:]).strip('"')

                program.extend(struct.pack("<i", x))
                program.extend(struct.pack("<i", y))

                program.append(len(text))
                program.extend(text.encode("utf-8"))

                continue
            if opcode_name == "TEXT3D":
                x = int(args[0])
                y = int(args[1])
                z = int(args[2])

                text = " ".join(args[3:]).strip('"')

                program.extend(struct.pack("<i", x))
                program.extend(struct.pack("<i", y))
                program.extend(struct.pack("<i", z))

                program.append(len(text))
                program.extend(text.encode("utf-8"))

                continue

            # ----- Normal instructions -----
            fmt = FMT[opcode_name]

            for t, arg in zip(fmt, args):
                if t == "u8":
                    program.append(int(arg) & 0xFF)

                elif t == "i32":
                    program.extend(struct.pack("<i", int(arg)))

                elif t == "str":
                    text = " ".join(args).strip('"')
                    program.append(len(text))
                    program.extend(text.encode("utf-8"))
                    break
            
        print("Program size:", len(program))
        print(list(program[:50]))
            
        return program