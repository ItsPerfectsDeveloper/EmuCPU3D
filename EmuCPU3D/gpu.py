import pygame
import math

class GPU:
    def __init__(self):
        self.pixels = []
        self.lines = []
        self.vertices = []
        self.triangles = []
        self.texts = []
        self.texts3d = []
        self.text_rotation = 0

        self.current_color = (255, 255, 255)

        self.camera_x = 0
        self.camera_y = 0
        self.camera_z = -200
        
        self.rotation_x = 0
        self.rotation_y = 0
        self.rotation_z = 0

    def clear(self):
        self.pixels.clear()
        self.lines.clear()
        self.vertices.clear()
        self.triangles.clear()
        self.texts.clear()

    def set_color(self, r, g, b):
        self.current_color = (r, g, b)

    def pixel(self, x, y):
        self.pixels.append((x, y, self.current_color))

    def line(self, x1, y1, x2, y2):
        self.lines.append((x1, y1, x2, y2, self.current_color))

    def vertex(self, x, y, z):
        self.vertices.append((x, y, z))

    def tri(self, a, b, c):
        self.triangles.append((a, b, c))

    def draw(self):
        # CPU calls this.
        # Rendering happens later in render().
        pass
    def rotate_x(self, x, y, z):
        angle = math.radians(self.rotation_x)

        ny = y * math.cos(angle) - z * math.sin(angle)
        nz = y * math.sin(angle) + z * math.cos(angle)

        return x, ny, nz
    def rotate_y(self, x, y, z):
        angle = math.radians(self.rotation_y)

        nx = x * math.cos(angle) - z * math.sin(angle)
        nz = x * math.sin(angle) + z * math.cos(angle)

        return nx, y, nz
    def rotate_z(self, x, y, z):
        angle = math.radians(self.rotation_z)

        nx = x * math.cos(angle) - y * math.sin(angle)
        ny = x * math.sin(angle) + y * math.cos(angle)

        return nx, ny, z
    def text(self, x, y, string):
        self.texts.append((x, y, string, self.current_color))
    def load_model(self, filename):
        self.vertices.clear()
        self.triangles.clear()
    def rotate_text(self, angle):
        self.text_rotation = angle

        with open(filename, "r") as f:
            for line in f:
                line = line.strip()

                if not line or line.startswith("#"):
                    continue

                parts = line.split()

                if parts[0] == "VERTEX":
                    x = int(parts[1])
                    y = int(parts[2])
                    z = int(parts[3])
                    self.vertex(x, y, z)

                elif parts[0] == "TRI":
                    a = int(parts[1])
                    b = int(parts[2])
                    c = int(parts[3])
                    self.tri(a, b, c)
    def text3d(self, x, y, z, string):
        self.texts3d.append((x, y, z, string, self.current_color))
    def rotate_text(self, angle):
        self.text_rotation = angle

    def project(self, x, y, z):
        x -= self.camera_x
        y -= self.camera_y
        z -= self.camera_z

        if z <= 0:
            return None

        f = 200 / z

        sx = int(x * f + 320)
        sy = int(y * f + 240)

        return sx, sy

    def render(self, screen):
    # Draw pixels
        for x, y, color in self.pixels:
            screen.set_at((x, y), color)

    # Draw 2D lines
        for x1, y1, x2, y2, color in self.lines:
            pygame.draw.line(screen, color, (x1, y1), (x2, y2), 1)

    # Draw 3D triangles
        for a, b, c in self.triangles:

        # Vertex A
            x1, y1, z1 = self.vertices[a]
            x1, y1, z1 = self.rotate_y(x1, y1, z1)
            v1 = self.project(x1, y1, z1)

        # Vertex B
            x2, y2, z2 = self.vertices[b]
            x2, y2, z2 = self.rotate_y(x2, y2, z2)
            v2 = self.project(x2, y2, z2)

        # Vertex C
            x3, y3, z3 = self.vertices[c]
            x3, y3, z3 = self.rotate_y(x3, y3, z3)
            v3 = self.project(x3, y3, z3)

            if None in (v1, v2, v3):
                continue

            pygame.draw.line(screen, self.current_color, v1, v2)
            pygame.draw.line(screen, self.current_color, v2, v3)
            pygame.draw.line(screen, self.current_color, v3, v1)

    # Draw text
        font = pygame.font.SysFont(None, 24)

        for x, y, string, color in self.texts:
            image = font.render(string, True, color)
            screen.blit(image, (x, y))
            
            font = pygame.font.SysFont(None, 24)

            img = font.render(string, True, color)

            rotated = pygame.transform.rotate(img, self.text_rotation)

            rect = rotated.get_rect(center=(x, y))

            screen.blit(rotated, rect)