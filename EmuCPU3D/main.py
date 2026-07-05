from memory import Memory
from gpu import GPU
from cpu import CPU
from assembler import assemble
import pygame

pygame.init()
screen = pygame.display.set_mode((640, 480))
clock = pygame.time.Clock()

# 1. Build program
program = assemble("programs/test.btl")

# 2. Memory
memory = Memory()
memory.load(program)

# 3. GPU
gpu = GPU()

# 4. CPU
cpu = CPU(memory, gpu)
cpu.program_size = len(program)
cpu.r.PC = 0

running = True

while running:
    # handle window events (THIS IS REQUIRED)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    # run CPU slowly (NOT infinite blocking loop)
    for _ in range(20):
        if cpu.running:
            cpu.execute()
        else:
            cpu.r.PC = 0
            cpu.running = True

    # render
    screen.fill((0, 0, 0))
    gpu.render(screen)
    pygame.display.flip()

    # if you have gpu drawing logic:
    if hasattr(gpu, "render"):
        gpu.render(screen)

    pygame.display.flip()
    clock.tick(60)