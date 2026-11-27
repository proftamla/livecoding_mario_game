"""Readable heads-up display and terminal cards, with no gameplay mutation."""
import pygame
from src.game.config import MAX_HEALTH
from src.game.state import GameState

INK = (33, 55, 65)
CREAM = (255, 248, 226)


def panel(screen, rect, color=CREAM):
    pygame.draw.rect(screen,(33,55,65),pygame.Rect(rect).move(0,3),border_radius=12)
    pygame.draw.rect(screen,color,rect,border_radius=12)


def heart(screen, x, y, full):
    color = (226,79,91) if full else (193,190,173)
    pygame.draw.circle(screen,color,(x+5,y+5),6)
    pygame.draw.circle(screen,color,(x+15,y+5),6)
    pygame.draw.polygon(screen,color,[(x-1,y+6),(x+21,y+6),(x+10,y+20)])


class HUD:
    def draw(self, screen, art, player, score, coins, state):
        panel(screen,(18,16,924,64))
        art.text(screen,'MEADOW RUN',28,INK,(36,27))
        art.text(screen,'WORLD 01  /  WOODLAND TRAIL',18,(91,114,111),(37,54))
        art.text(screen,'SCORE',18,(91,114,111),(341,26))
        art.text(screen,f'{score:04d}',28,INK,(341,43))
        art.text(screen,'COINS LEFT',18,(91,114,111),(475,26))
        art.text(screen,f'{len(coins):02d}',28,(158,107,28),(475,43))
        art.text(screen,'HEALTH',18,(91,114,111),(636,26))
        for index in range(MAX_HEALTH):
            heart(screen,638+index*28,48,index<player.health)
        art.text(screen,'GREEN FLAG = EXIT',18,(45,111,84),(759,29))
        art.text(screen,'Coins are optional',18,(91,114,111),(759,51))
        panel(screen,(18,491,924,32),(238,233,208))
        art.text(screen,'A/D or Arrows  Move    SPACE  Jump    F  Fire',21,INK,(34,500))
        art.text(screen,'R  Restart after finish    ESC  Exit',21,INK,(630,500))
        # In-world warnings remain concise and away from the jump path.
        art.text(screen,'WATCH THE GAP',18,(255,248,226),(19,454))
        if player.immunity_remaining > 0 and state is GameState.PLAYING:
            panel(screen,(371,91,218,28),(255,233,158))
            art.text(screen,f'PROTECTED  {player.immunity_remaining:.1f}s',21,INK,(480,105),True)
        if state not in (GameState.GAME_OVER,GameState.WON):
            return
        veil = pygame.Surface(screen.get_size(),pygame.SRCALPHA)
        veil.fill((15,36,45,125))
        screen.blit(veil,(0,0))
        panel(screen,(235,148,490,260))
        won = state is GameState.WON
        art.text(screen,'TRAIL COMPLETE' if won else 'TRY THE TRAIL AGAIN',21,(91,114,111),(480,183),True)
        art.text(screen,'YOU WIN!' if won else 'GAME OVER',52,(39,131,91) if won else (196,68,77),(480,230),True)
        art.text(screen,f'Final score  {score:04d}',34,INK,(480,280),True)
        art.text(screen,'Every adventure starts with another step.',21,(91,114,111),(480,316),True)
        pygame.draw.rect(screen,(42,116,89),(329,343,302,40),border_radius=9)
        art.text(screen,'PRESS R  /  PLAY AGAIN',24,CREAM,(480,364),True)
