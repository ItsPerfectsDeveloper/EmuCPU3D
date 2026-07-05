import pygame


class Display:
    WIDTH = 640
    HEIGHT = 480

    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption("EmuCPU3D")

        self.running = True

    def update(self, gpu):
        # Handle window events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

        # Execute GPU commands
        if gpu.clear_requested:
            self.screen.fill((0, 0, 0))   # Bright red
            gpu.clear_requested = False
            for v1, v2, color in gpu.lines:
                x1, y1 = v1
                x2, y2 = v2

                pygame.draw.line(
                    self.screen,
                    color,
                    (x1, y1),
                    (x2, y2),
                    1
                )
        pygame.display.flip()