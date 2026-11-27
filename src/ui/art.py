"""Cached artwork, terrain and animation for the presentation layer only."""
from pathlib import Path
import math
import pygame

ASSET_ROOT = Path(__file__).resolve().parents[2] / 'assets' / 'images'


class GameArt:
    def __init__(self, size):
        self.size = size
        self.background = pygame.transform.smoothscale(
            pygame.image.load(ASSET_ROOT / 'meadow-background.png').convert(), size)
        sheet = pygame.image.load(ASSET_ROOT / 'adventure-sprites.png').convert_alpha()
        self.hero = []
        self.enemies = []
        # Atlas: idle, run A, run B / jump, enemy A, enemy B.
        for index in range(6):
            col, row = index % 3, index // 3
            left, right = col * sheet.get_width() // 3, (col + 1) * sheet.get_width() // 3
            top, bottom = row * sheet.get_height() // 2, (row + 1) * sheet.get_height() // 2
            cell = sheet.subsurface((left, top, right-left, bottom-top))
            bounds = cell.get_bounding_rect(min_alpha=12)
            if not bounds.width or not bounds.height:
                raise ValueError(f'Empty sprite atlas cell: {index}')
            target = (40, 56) if index < 4 else (36, 32)
            sprite = pygame.transform.smoothscale(cell.subsurface(bounds), target)
            (self.hero if index < 4 else self.enemies).append(sprite)
        self.fonts = {size: pygame.font.Font(None, size) for size in (18, 21, 24, 28, 34, 52)}

    def text(self, screen, text, size, color, position, center=False):
        label = self.fonts[size].render(text, True, color)
        screen.blit(label, label.get_rect(center=position) if center else position)

    def terrain(self, screen, platforms):
        grounds = [p.bounds for p in platforms if p.label == 'Ground']
        if grounds and min(b.x for b in grounds) > 0:
            edge = round(min(b.x for b in grounds))
            top = round(min(b.y for b in grounds))
            pygame.draw.rect(screen,(25,58,69),(0,top,edge,self.size[1]-top))
            for depth in range(top+16,self.size[1],22):
                pygame.draw.line(screen,(39,82,88),(12,depth),(edge-12,depth+8),2)
        for platform in platforms:
            if 'boundary' in platform.label:
                continue
            b = platform.bounds
            rect = pygame.Rect(round(b.x), round(b.y), round(b.width), round(b.height))
            ground = platform.label == 'Ground'
            pygame.draw.rect(screen, (123, 76, 56), rect, border_radius=0 if ground else 4)
            # Brick seams and stone/soil variation are clipped to the solid body.
            old_clip = screen.get_clip()
            screen.set_clip(rect)
            for y in range(rect.y + 14, rect.bottom, 22):
                pygame.draw.line(screen, (93, 58, 48), (rect.x,y), (rect.right,y), 2)
                for x in range(rect.x - 24 + (11 if (y // 22) % 2 else 0), rect.right, 42):
                    pygame.draw.line(screen, (93,58,48), (x,y), (x,y+22), 2)
            pygame.draw.rect(screen, (58, 143, 78), (rect.x,rect.y,rect.width,8))
            pygame.draw.line(screen, (152, 218, 93), rect.topleft, rect.topright, 3)
            for x in range(rect.x + 8, rect.right - 4, 19):
                pygame.draw.polygon(screen, (58,143,78), [(x,rect.y+7),(x+4,rect.y+12),(x+8,rect.y+7)])
            screen.set_clip(old_clip)

    def player(self, screen, player, seconds):
        if not player.grounded:
            frame = 3
        elif abs(player.vx) > 0:
            frame = 1 + int(seconds * 10) % 2
        else:
            frame = 0
        sprite = self.hero[frame]
        if player.facing < 0:
            sprite = pygame.transform.flip(sprite, True, False)
        if player.immunity_remaining > 0:
            # A warm outline communicates immunity without hiding the character.
            pygame.draw.ellipse(screen, (255,225,115), (round(player.x)-3,round(player.y)-2,player.width+6,player.height+4), 2)
            if int(seconds * 12) % 2:
                sprite = sprite.copy()
                sprite.set_alpha(150)
        screen.blit(sprite, (round(player.x),round(player.y)))

    def enemy(self, screen, enemy, seconds):
        sprite = self.enemies[int(seconds * 8) % 2]
        if enemy.direction < 0:
            sprite = pygame.transform.flip(sprite, True, False)
        screen.blit(pygame.transform.smoothscale(sprite,(round(enemy.bounds.width),round(enemy.bounds.height))),
                    (round(enemy.bounds.x),round(enemy.bounds.y)))

    def coin(self, screen, coin, seconds):
        b = coin.bounds
        width = max(5, round(b.width * abs(math.cos(seconds * 4))))
        rect = pygame.Rect(0,0,width,round(b.height))
        rect.center = (round(b.x+b.width/2),round(b.y+b.height/2))
        pygame.draw.ellipse(screen, (156,99,24), rect.move(0,2))
        pygame.draw.ellipse(screen, (255,201,64), rect)
        pygame.draw.ellipse(screen, (255,242,154), rect, 2)
        if width > 10:
            pygame.draw.line(screen,(195,130,31),(rect.centerx,rect.y+6),(rect.centerx,rect.bottom-6),2)

    def goal(self, screen, goal, seconds):
        if goal is None:
            return
        b = goal.bounds
        x,y,w,h = round(b.x),round(b.y),round(b.width),round(b.height)
        pygame.draw.rect(screen,(86,62,50),(x,y,w,h),border_radius=8)
        pygame.draw.rect(screen,(46,110,88),(x+5,y+8,w-10,h-8),border_radius=5)
        pygame.draw.line(screen,(242,209,139),(x+4,y+4),(x+4,y+h-2),3)
        flutter = round(math.sin(seconds*5)*2)
        pygame.draw.polygon(screen,(104,227,151),[(x+6,y+3),(x+w-2,y+12+flutter),(x+6,y+24)])
        pygame.draw.circle(screen,(255,215,111),(x+w-10,y+h//2),3)
