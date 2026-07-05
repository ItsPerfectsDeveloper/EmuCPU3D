# CPU Instructions

NOP   = 0x00   # Unused
HALT  = 0x01

MOVI  = 0x10   # MOVI reg, immediate, unused
MOVR  = 0x11   # MOVR reg, reg, unused

ADD   = 0x20
SUB   = 0x21  # might be unuseds
MUL   = 0x22
DIV   = 0x23

JMP   = 0x30    # Unused
CMP   = 0x31    # Unused
JE    = 0x32    # Unused
JNE   = 0x33    # Unused

# GPU

CLEAR  = 0x80
VERTEX = 0x81
TRI    = 0x82
DRAW   = 0x83
COLOR  = 0x84
PIXEL  = 0x85
LINE   = 0x86
CAMERA = 0x87
ROTATEX = 136
ROTATEY = 137
ROTATEZ = 138
MOUSE = 139
TEXT = 140
LOADMODEL = 141
ADD = 142
SUB = 143
LOAD = 144
TEXT3D = 145
ROTATETEXT = 146
