![Project Logo](https://github.com/user-attachments/assets/3c4ab10f-0865-408f-b0df-4a7134f4b107)

# EmuCPU3D

A custom CPU-powered 3D engine and virtual machine built in Python.

EmuCPU3D executes its own bytecode, assembles programs written in **BTL (BitOS Language)**, and renders 2D and 3D graphics using a simple software pipeline.

---

## Features

*  Custom CPU emulator
*  Virtual registers and memory
*  Bytecode assembler
*  3D wireframe renderer
*  Vertices and triangles
*  3D camera
*  Mouse input
*  RGB drawing colors
*  2D text rendering
*  Model rotation (X, Y, Z)
*  External `.cdm` model loading
*  Simple instruction set

---
## BitOS Language (BTL)

Example program:

```btl
CLEAR

COLOR 255 255 255

LOADMODEL "models/cube.cdm"

CAMERA 0 0 -300

DRAW
```

---

## Supported Instructions

### Graphics

| Instruction        | Description            |
| ------------------ | ---------------------- |
| `CLEAR`            | Clears the frame       |
| `DRAW`             | Renders the scene      |
| `COLOR r g b`      | Sets the drawing color |
| `PIXEL x y`        | Draws a pixel          |
| `LINE x1 y1 x2 y2` | Draws a line           |
| `TEXT x y "text"`  | Draws text             |

### 3D

| Instruction            | Description               |
| ---------------------- | ------------------------- |
| `VERTEX x y z`         | Adds a vertex             |
| `TRI a b c`            | Creates a triangle        |
| `CAMERA x y z`         | Sets the camera position  |
| `ROTATEX angle`        | Rotate around X           |
| `ROTATEY angle`        | Rotate around Y           |
| `ROTATEZ angle`        | Rotate around Z           |
| `LOADMODEL "file.cdm"` | Loads a CPU Drawing Model |

### Input

| Instruction | Description              |
| ----------- | ------------------------ |
| `MOUSE`     | Reads the mouse position |

### Registers / Math

| Instruction      | Description                             |
| ---------------- | --------------------------------------- |
| `LOAD reg value` | Load an immediate value into a register |
| `ADD regA regB`  | Add register B to register A            |
| `SUB regA regB`  | Subtract register B from register A     |

## Requirements

* Python 3.9+
* Pygame

Install dependencies:

```bash
pip3 install pygame
```
Clone this repository using the Code button,

cd to the location:
```bash
cd path/to/EmuCPU3D
```

You would probably want to make a Virtual environment if your Python is above 3.9.
```bash
python3 -m .venv path/to/.venv
```

(Windows):
```
python -m .venv path/to/.venv
```
Run main.py:

```bash
python main.py
```

Or (on Mac/Linux):

```bash
python3 main.py
```

# Troubleshoot

If the test.btl file isnt working, add the cube.cdm's code and paste it onto test.btl.
then add at the last line:

```bash
DRAW
```
# Bonus
you can add:
```bash
MOUSE
```
to make the cube follow the mouse.
---

## License

This project is open source. Feel free to learn from it, experiment with it, and add features.

## Credits

ItsPerfectsDeveloper - Owner
