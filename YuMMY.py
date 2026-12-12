# g={
#     "ol":"ynus",
#     "0":"2",
#     "0":"3"
# }
# print(len(g))
from builtins import dict
from idlelib.colorizer import matched_named_groups
from queue import PriorityQueue
from random import Random
from tabnanny import process_tokens
from turtledemo import chaos
from unittest import case

from PIL.ImageChops import hard_light
from pygments.lexers.whiley import WhileyLexer
from sympy import true
from sympy.abc import kappa

# a=dict(
#     d="jteb",sr="t5h"
# )
# r=a.get("sr")
# print(r)
# print(a)
#
# meva={
#     "nomi" :"Taruz",
#     "rangi":"Yashil",
#     "narxi": "12000"
# }
# print(meva)

# kitob={
#     "muallif":"abdulla qodiriy",
#     "nomi":"otgan kunlar",
#     "yili":"1933"
# }
# print(kitob["muallif"])

# maktab={
#     "nomi" : "777",
#     "o'quvchilar soni":"3k",
#     "shahri":"toshkent"
# }
# sa=maktab.get("shahri")
# print(sa)
#
# dokon={
#     "nomi":"orientir",
#     "manzil":"onqorgon",
#     "telefon":"505509933"
#

# }
# print(len(dokon))
# sport={
#     "turi":"futbol",
#     "jamoalr soni":"48",
#     "davlat":"ispaniya"
# }
# print(type(sport))

# unversitet = dict(
#     nomi="tatu",
#     shahar="tashkent",
#     talabalar_soni="5k"
# )
# print(unversitet)

# retsept={
# #     "nomi":"napalyon",
# #     "vaqti":"90",
# #     "murakkab":True,
# #     "ingredientlar": ["xamir" ,"sgushonka" ,"sgushonka" ,"sgushonka" ],
# # }
# # print(retsept)

# f={"1":1,"2":2,"3":3}
# print(f["4"])

# f=["ae5yh","ae5yh","aeh","ah6abh6"]
# f.append("ae5yhggggggg")
# print(f)

# a=[9,3,5,4,6,7,0,8,2,2,3,12]
# a.remove(2)
# a.sort()
# print(a)
# for i in a:
#     print(i)

# meva={
#     "aeg":"123",
#     "hs":"szbt",
#     "fESf":"aztbh",
# }
# # print(meva)
#
# for i in meva.keys():
#     print(i)
#
# for i in meva.values():
#     print(i)
#
# for i in meva.items():
#     print(i)

# talaba={
#     "ismi":"yunus",
#     "yoshi":16,
#     "ball":189
# }
# i=talaba.items()
# print("boshlanish", i)
# talaba["ball"]=99
# print("ball qayta topshirsa", i)
# talaba["ismi"]="islom"
# print("xatolik topilgandan so'ng", i)


# kun=int(input("kun raqami"))
# match kun:
#     case 1: print("dushanba")
#     case 2: print("seshanba")
#     case 3: print("payshanba")

# a=int(input("bugungi kun sonni"))
# match a:
#     case 1|2|3|4|5:
#         print("ish kuni")
#     case 6|7:
#         print("dam kun")
#     case _:
#         print("xato kun")


# import qrcode
#
#
# url=input("havola(linkni) kiriting").strip()
# file_path="C:\\Users\\joxon\\Desktop\\Новая папка\\qr.png"
#
# a=qrcode.QRCode(
#     version=1,
#     box_size=10,
#     border=5
# )
#
# a.add_data(url)
# a.make(fit=True)
#
# img = a.make_image(fill_color="black", back_color="white")
# img.save(file_path)
#
# print("QR-kod tayyor bo'ldi")

# import random
# n = int(input("urinishlarni o'ziz kiritng = "))
# for i in range (1, n+1):
#
#     # print("\u25CF \u250C \u2500 \u2510 \u2502 \u2514 \u2518")    ● ┌ ─ ┐ │ └ ┘
#
#     dice_art = {
#         1: ("┌───────────┐",
#             "│           │",
#             "│     ●     │",
#             "│           │",
#             "└───────────┘"),
#         2: ("┌───────────┐",
#             "│  ●        │",
#             "│           │",
#             "│        ●  │",
#             "└───────────┘"),
#         3: ("┌───────────┐",
#             "│  ●        │",
#             "│     ●     │",
#             "│        ●  │",
#             "└───────────┘"),
#         4: ("┌───────────┐",
#             "│  ●     ●  │",
#             "│           │",
#             "│  ●     ●  │",
#             "└───────────┘"),
#         5: ("┌───────────┐",
#             "│  ●     ●  │",
#             "│     ●     │",
#             "│  ●     ●  │",
#             "└───────────┘"),
#         6: ("┌───────────┐",
#             "│  ●     ●  │",
#             "│  ●     ●  │",
#             "│  ●     ●  │",
#             "└───────────┘"),
#     }
#
#     dice = []
#     total = 0
#     num_of_dice = int(input("How many dice?: "))
#     for die in range(num_of_dice):
#         dice.append(random.randint(1, 6))
#
#     for die in range(num_of_dice):
#         for line in dice_art.get(dice[die]):
#             print(line)
#
#     for line in range(5):
#         for die in dice:
#             print(dice_art.get(die)[line], end=" ")
#         print()
#
#     for die in dice:
#         total += die
#     print(num_of_dice*i)
#     print(f"{i} - urinish = total: {total}")

# d=int(input("day = "))
# m=int(input("month = "))
# ds=[31,28,31,30,31,30,31,31,30,31,30,31]
# if d<ds[m-1]:
#     next_d=d+1
#     next_m=m
# elif m <12:
#     next_d=1
#     next_m=m+1
# else:
#     next_m=1
#     next_d=1
# print(f"keyingi sana: {next_d}-{next_m} (kun-oy)")

# y=input("robot yo'nalishini tanlang (sh, j, g', s) : ")
# k=int(input("Buyruq kiriying(0-davomn, 1-chapga, 2-o'nga): "))
#
# chap={"sh":"g'",
#       "g'":"j",
#       "j":"s",
#       "s":"sh"}
# on={"sh":"g'",
#       "s'":"j",
#       "j":"s",
#     "g'":"sh"}
# match k:
#     case 0: print(f"robot yo'nalishi {y}")
#     case 1: print(f"robot yo'nalishi {chap[y]}")
#     case 2: print(f"robot yo'nalishi {on[y]}")
#     case _: print("xato buyruq")

# C = input("buyruqlar(s ")

#
# l=input("yo'nalish bering(shi,ja,sha,g'a): ")
# k1=int(input("jismni buring(1-chap,0-o'ng,2-180 gardusga burish): "))
# k2=int(input("jismni buring(1-chap,0-o'ng,2-180 gardusga burish): "))
#
# chap={"shi":"g'a",
#       "g'a":"ja",
#       "ja":"sha",
#       "sha":"shi" }
# ong={"shi":"g'a",
#       "g'a":"ja",
#      "ja":"sha",
#      "sha":"shi"}
# a180={"shi":"ja",
#       "ja":"shi",
#       "sha":"g'a",
#       "g'a":"sha"}
# match k1:
#     case 1: print(f"lokart yo'nalishi: {chap[l]}")
#     case 0: print(f"lokart yo'nalishi: {ong[l]}")
#     case 2: print(f"lokart yo'nalishi: {a180[l]}")
#
# match k2:
#     case 1: print(f"lokart yo'nalishi: {chap[l]}")
#     case 0: print(f"lokart yo'nalishi: {ong[l]}")
#     case 2: print(f"lokart yo'nalishi: {a180[l]}")

# import math
#
# pi=3.1415926
#
#
# element=int(input("uchburchak element raqamini kiriting [(1-radius),(2-diametr),(3-uzunlik),(4-yuzasi)]"))
#
# r=int(input("radius necha: "))
#
# d=r*2
#
# l=2*pi*r
#
# s=pi*r**2
#
# match element:
#
#     case 1:
#
#         print(f"D={d},L={l},S={s}")
#
#     case 2:
#
#         print(f"R={d/2},L={l},S={s}")
#
#     case 3:
#
#         print(f"R={d/2},D={d},S={s}")
#
#     case 4:
#
#         print(f"R={d/2},D={d},L={l}")

#
# print("       sezor shiforlash dasturi")
#
# kich=list("abcdefghijklmnopqrstuvwxyz")
# katt=list("ABCDEFGHIJKLMNOPQRSTUVWXVZ")
#
# print("\n Nima qilmoqchisiz")
# print("1-shiftlash | 2-deshifrlash")
#
#
# tanlov=input("\n tanlovingiz(1 - 2)")
# matn=input("matnni kiriting")
# kalit=int(input("kalitni kiriting"))
#
# match tanlov:
#     case "1":
#         kichich_shift={kich[i]:kich[(i+kalit)%26] for i in range(26)}
#         katt_shifr=   {katt[i]:katt[(i+kalit)%26] for i in range(26)}
#     case "2":
#         kichik_shifr= {kich[i]:kich[(i-kalit)%26] for i in range(26)}
#         katt_shifr=   {katt[i]:katt[(i-kalit)%26] for i in range(26)}
#     case _:
#         print("\n⛔ noto'g'ri talov faqat 1 yoki 2 ni tanlang")
#         kichik_shifr={}
#         katta_shifr={}
#
# natija_list=[
#     kichik_shifr[harf] if harf in kichik_shifr else
#     katta_shifr[harf] if harf in katta_shifr else
#     harf
#     for harf in matn
# ]
# natija="".join(natija_list)
#
# match tanlov:
#     case "1":
#         print("\n ✅shifrlangan matn :", natija)
#     case "2":
#         print("\n ✅deshifrlangan matn  : ", natija)
#
#
# print("      dastur yakunandi      ")
# i=1
# while i<6:
#     i+=1
# print(i)

# i=5
# while i >0:
#     print(i)
#     i=i-1
#     print("star")
#

# import pygame
# import random
#
# pygame.init()
#
# w ,h=600,500
# screen = pygame.display.set_mode((w,h))
# pygame.display.set_caption("To'pni ushla")
# clock = pygame.time.Clock()
#
# fon=(20,20,40)
# PLATF=(80,180,225)
# Top=(255,100,100)
# matn=(255,255,255)
#
# platforma=pygame.Rect(250,460, 100, 12)
# top=pygame.Rect(random.randint(20,560),0,22,22)
#
# tezlik = 4
# ball= 0
#
# font=pygame.font.SysFont("Arial",28)
#
# running = True
# while running:
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False
#
#     keys=pygame.key.get_pressed()
#     if keys[pygame.K_LEFT] and platforma.left > 0:
#         platforma.left -= 7
#
#     if keys[pygame.K_RIGHT] and platforma.right < w:
#         platforma.right += 7
#
#     top.y +=tezlik
#
#     if platforma.colliderect(top):
#         ball+=1
#         tezlik+=0.3
#         top.x=random.randint(20,560)
#         top.y=0
#
#     if top.y>h:
#         running = False
#
#     screen.fill(fon)
#     pygame.draw.rect(screen,PLATF,platforma, border_radius=6)
#     pygame.draw.ellipse(screen,Top,top)
#     screen.blit(font.render(f"Ball: {ball}" , true ,matn),(10,10))
#     pygame.display.flip()
#     clock.tick(70)
#
# screen.fill(fon)
# screen.blit(font.render(f"O'yin tugadi, Ball: {ball}" , true ,Top),(170,230))
# pygame.display.flip()
# pygame.time.wait(500)
# pygame.quit()
import pygame
import random
import os

# Pygame-ni ishga tushirish
pygame.init()

# O'yin o'lchamlari
BLOCK_SIZE = 32
GRID_WIDTH = 10
GRID_HEIGHT = 20
PLAY_WIDTH = GRID_WIDTH * BLOCK_SIZE
PLAY_HEIGHT = GRID_HEIGHT * BLOCK_SIZE

SIDEBAR_WIDTH = 220
SCREEN_WIDTH = PLAY_WIDTH + SIDEBAR_WIDTH * 2
SCREEN_HEIGHT = PLAY_HEIGHT + 60
TOP_LEFT_X = SIDEBAR_WIDTH
TOP_LEFT_Y = 30

# Zamonaviy Neon Ranglar Palitrasi
BG_COLOR = (15, 18, 28)
GRID_BG = (22, 27, 42)
GRID_LINE = (35, 42, 64)
BORDER_COLOR = (90, 110, 160)
TEXT_COLOR = (235, 240, 255)
ACCENT_COLOR = (0, 220, 255)

SHAPE_COLORS = {
    'I': (0, 240, 240),    # Cyan
    'J': (40, 100, 255),   # Blue
    'L': (255, 165, 0),    # Orange
    'O': (255, 225, 20),   # Yellow
    'S': (50, 235, 100),   # Green
    'T': (185, 55, 255),   # Purple
    'Z': (255, 55, 85)     # Red
}

# Tetromino shakllari (matritsa ko'rinishida)
SHAPES = {
    'I': [[0, 0, 0, 0],
          [1, 1, 1, 1],
          [0, 0, 0, 0],
          [0, 0, 0, 0]],
    'J': [[1, 0, 0],
          [1, 1, 1],
          [0, 0, 0]],
    'L': [[0, 0, 1],
          [1, 1, 1],
          [0, 0, 0]],
    'O': [[1, 1],
          [1, 1]],
    'S': [[0, 1, 1],
          [1, 1, 0],
          [0, 0, 0]],
    'T': [[0, 1, 0],
          [1, 1, 1],
          [0, 0, 0]],
    'Z': [[1, 1, 0],
          [0, 1, 1],
          [0, 0, 0]]
}


class Piece:
    def init(self, shape_key):
        self.shape_key = shape_key
        self.matrix = [row[:] for row in SHAPES[shape_key]]
        self.color = SHAPE_COLORS[shape_key]
        self.x = GRID_WIDTH // 2 - len(self.matrix[0]) // 2
        self.y = 0

    def rotate_cw(self):
        self.matrix = [list(row) for row in zip(*self.matrix[::-1])]

    def rotate_ccw(self):
        self.matrix = [list(row) for row in zip(*self.matrix)][::-1]


class TetrisGame:
    def init(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("TETRIS PRO — Python 3.14")
        self.clock = pygame.time.Clock()

        # Shriftlar
        self.font_title = pygame.font.SysFont("segoeui", 32, bold=True)
        self.font_header = pygame.font.SysFont("segoeui", 18, bold=True)
        self.font_value = pygame.font.SysFont("consolas", 24, bold=True)
        self.font_small = pygame.font.SysFont("segoeui", 14)

        self.high_score = self.load_high_score()
        self.reset_game()

    def load_high_score(self):
        if os.path.exists("tetris_highscore.txt"):
            try:
                with open("tetris_highscore.txt", "r") as f:
                    return int(f.read().strip())
            except ValueError:
                return 0
        return 0

    def save_high_score(self):
        with open("tetris_highscore.txt", "w") as f:
            f.write(str(self.high_score))

    def get_bag(self):
        bag = list(SHAPES.keys())
        random.shuffle(bag)
        return bag

    def reset_game(self):
        self.grid = [[None for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        self.bag = self.get_bag()
        self.current_piece = self.next_from_bag()
        self.next_piece = self.next_from_bag()
        self.hold_piece = None
        self.can_hold = True

        self.score = 0
        self.lines = 0
        self.level = 1
        self.game_over = False
        self.paused = False

        self.fall_time = 0
        self.fall_speed = 0.55

    def next_from_bag(self):
        if not self.bag:
            self.bag = self.get_bag()
        return Piece(self.bag.pop())

    def valid_position(self, piece, adj_x=0, adj_y=0):
        for r, row in enumerate(piece.matrix):
            for c, val in enumerate(row):
                if val:
                    new_x = piece.x + c + adj_x
                    new_y = piece.y + r + adj_y
                    if new_x < 0 or new_x >= GRID_WIDTH or new_y >= GRID_HEIGHT:
                        return False
                    if new_y >= 0 and self.grid[new_y][new_x] is not None:
                        return False
        return True

def rotate_piece(self):
    old_matrix = [row[:] for row in self.current_piece.matrix]
    old_x = self.current_piece.x
    self.current_piece.rotate_cw()

    # Wall-kick (devorga tegib qolganda biroz surish)
    for offset in [0, -1, 1, -2, 2]:
        if self.valid_position(self.current_piece, adj_x=offset):
            self.current_piece.x += offset
            return

    self.current_piece.matrix = old_matrix
    self.current_piece.x = old_x


def hard_drop(self):
    drop_distance = 0
    while self.valid_position(self.current_piece, adj_y=1):
        self.current_piece.y += 1
        drop_distance += 1
    self.score += drop_distance * 2
    self.lock_piece()


def hold_current_piece(self):
    if not self.can_hold:
        return
    self.can_hold = False
    if self.hold_piece is None:
        self.hold_piece = Piece(self.current_piece.shape_key)
        self.current_piece = self.next_piece
        self.next_piece = self.next_from_bag()
    else:
        temp_key = self.current_piece.shape_key
        self.current_piece = Piece(self.hold_piece.shape_key)
        self.hold_piece = Piece(temp_key)


def lock_piece(self):
    for r, row in enumerate(self.current_piece.matrix):
        for c, val in enumerate(row):
            if val:
                y_pos = self.current_piece.y + r
                x_pos = self.current_piece.x + c
                if y_pos < 0:
                    self.game_over = True
                    return
                self.grid[y_pos][x_pos] = self.current_piece.color

    self.clear_lines()
    self.current_piece = self.next_piece
    self.next_piece = self.next_from_bag()
    self.can_hold = True

    if not self.valid_position(self.current_piece):
        self.game_over = True


def clear_lines(self):
    new_grid = [row for row in self.grid if any(cell is None for cell in row)]
    cleared = GRID_HEIGHT - len(new_grid)

    if cleared > 0:
        for _ in range(cleared):
            new_grid.insert(0, [None for _ in range(GRID_WIDTH)])
        self.grid = new_grid

        # Ball hisoblash (1, 2, 3, 4 qator uchun)
        line_scores = {1: 100, 2: 300, 3: 500, 4: 800}
        self.score += line_scores.get(cleared, 800) * self.level
        self.lines += cleared
        self.level = self.lines // 10 + 1
        self.fall_speed = max(0.08, 0.55 - (self.level - 1) * 0.045)

    if self.score > self.high_score:
        self.high_score = self.score
        self.save_high_score()


def get_ghost_y(self):
    ghost_y = self.current_piece.y
    while self.valid_position(self.current_piece, adj_y=(ghost_y - self.current_piece.y + 1)):
        ghost_y += 1
    return ghost_y


def draw_block(self, x, y, color, ghost=False):
    rect = pygame.Rect(x + 1, y + 1, BLOCK_SIZE - 2, BLOCK_SIZE - 2)
    if ghost:
        pygame.draw.rect(self.screen, color, rect, width=2, border_radius=5)
        return

    # Asosiy blok
    pygame.draw.rect(self.screen, color, rect, border_radius=5)

    # 3D yorug'lik effekti (yuqori va chap qirra)
    highlight = tuple(min(255, c + 60) for c in color)
    shadow = tuple(max(0, c - 70) for c in color)
    pygame.draw.line(self.screen, highlight, (x + 3, y + 3), (x + BLOCK_SIZE - 4, y + 3), 2)
    pygame.draw.line(self.screen, highlight, (x + 3, y + 3), (x + 3, y + BLOCK_SIZE - 4), 2)
    pygame.draw.line(self.screen, shadow, (x + 3, y + BLOCK_SIZE - 3), (x + BLOCK_SIZE - 3, y + BLOCK_SIZE - 3), 2)


def draw_mini_piece(self, piece, center_x, center_y):
    if not piece:
        return
    matrix = piece.matrix
    rows = len(matrix)
    cols = len(matrix[0])
    mini_size = 24

    start_x = center_x - (cols * mini_size) // 2
    start_y = center_y - (rows * mini_size) // 2
for r, row in enumerate(matrix):
            for c, val in enumerate(row):
                if val:
                    rect = pygame.Rect(
                        start_x + c * mini_size + 1,
                        start_y + r * mini_size + 1,
                        mini_size - 2,
                        mini_size - 2
                    )
                    pygame.draw.rect(self.screen, piece.color, rect, border_radius=4)

    def draw_panel(self, x, y, w, h, title):
        panel_rect = pygame.Rect(x, y, w, h)
        pygame.draw.rect(self.screen, GRID_BG, panel_rect, border_radius=10)
        pygame.draw.rect(self.screen, BORDER_COLOR, panel_rect, width=2, border_radius=10)

        lbl = self.font_header.render(title, True, ACCENT_COLOR)
        self.screen.blit(lbl, (x + (w - lbl.get_width()) // 2, y + 10))

    def draw(self):
        self.screen.fill(BG_COLOR)

        # O'yin maydoni foni
        play_rect = pygame.Rect(TOP_LEFT_X, TOP_LEFT_Y, PLAY_WIDTH, PLAY_HEIGHT)
        pygame.draw.rect(self.screen, GRID_BG, play_rect)

        # Katak chiziqlari
        for r in range(GRID_HEIGHT):
            pygame.draw.line(
                self.screen, GRID_LINE,
                (TOP_LEFT_X, TOP_LEFT_Y + r * BLOCK_SIZE),
                (TOP_LEFT_X + PLAY_WIDTH, TOP_LEFT_Y + r * BLOCK_SIZE)
            )
        for c in range(GRID_WIDTH):
            pygame.draw.line(
                self.screen, GRID_LINE,
                (TOP_LEFT_X + c * BLOCK_SIZE, TOP_LEFT_Y),
                (TOP_LEFT_X + c * BLOCK_SIZE, TOP_LEFT_Y + PLAY_HEIGHT)
            )

        # Tushib joylashgan bloklar
        for r in range(GRID_HEIGHT):
            for c in range(GRID_WIDTH):
                if self.grid[r][c] is not None:
                    self.draw_block(
                        TOP_LEFT_X + c * BLOCK_SIZE,
                        TOP_LEFT_Y + r * BLOCK_SIZE,
                        self.grid[r][c]
                    )

        # Ghost piece (Soya)
        if not self.game_over:
            ghost_y = self.get_ghost_y()
            for r, row in enumerate(self.current_piece.matrix):
                for c, val in enumerate(row):
                    if val and ghost_y + r >= 0:
                        self.draw_block(
                            TOP_LEFT_X + (self.current_piece.x + c) * BLOCK_SIZE,
                            TOP_LEFT_Y + (ghost_y + r) * BLOCK_SIZE,
                            self.current_piece.color,
                            ghost=True
                        )

            # Hozirgi tushayotgan figura
            for r, row in enumerate(self.current_piece.matrix):
                for c, val in enumerate(row):
                    if val and self.current_piece.y + r >= 0:
                        self.draw_block(
                            TOP_LEFT_X + (self.current_piece.x + c) * BLOCK_SIZE,
                            TOP_LEFT_Y + (self.current_piece.y + r) * BLOCK_SIZE,
                            self.current_piece.color
                        )

        # Maydon chegarasi
        pygame.draw.rect(self.screen, ACCENT_COLOR, play_rect, width=2)

        # CHAP PANEL: HOLD va Boshqaruv
        left_x = 25
        panel_w = SIDEBAR_WIDTH - 50
        self.draw_panel(left_x, TOP_LEFT_Y, panel_w, 140, "ZAXIRA (C)")
        self.draw_mini_piece(self.hold_piece, left_x + panel_w // 2, TOP_LEFT_Y + 85)

        self.draw_panel(left_x, TOP_LEFT_Y + 165, panel_w, 260, "BOSHQARUV")
        controls = [
            "← → : Harakat",
            "↑ : Aylantirish",
            "↓ : Tez tushirish",
            "Space : Tashlash",
            "C : Zaxiraga olish",
            "P : Pauza",
            "R : Qayta boshlash"
        ]
        for idx, text in enumerate(controls):
            t_surf = self.font_small.render(text, True, TEXT_COLOR)
            self.screen.blit(t_surf, (left_x + 15, TOP_LEFT_Y + 210 + idx * 28))
# O'NG PANEL: NEXT, SCORE, LEVEL
        right_x = TOP_LEFT_X + PLAY_WIDTH + 25
        self.draw_panel(right_x, TOP_LEFT_Y, panel_w, 140, "KEYINGI")
        self.draw_mini_piece(self.next_piece, right_x + panel_w // 2, TOP_LEFT_Y + 85)

        stats = [
            ("OCHKO", str(self.score), TOP_LEFT_Y + 165),
            ("REKORD", str(self.high_score), TOP_LEFT_Y + 265),
            ("DARAJA", str(self.level), TOP_LEFT_Y + 365),
            ("QATORLAR", str(self.lines), TOP_LEFT_Y + 465),
        ]
        for title, val, y_pos in stats:
            self.draw_panel(right_x, y_pos, panel_w, 85, title)
            val_surf = self.font_value.render(val, True, TEXT_COLOR)
            self.screen.blit(val_surf, (right_x + (panel_w - val_surf.get_width()) // 2, y_pos + 42))

        # PAUSE yoki GAME OVER oynasi
        if self.paused or self.game_over:
            overlay = pygame.Surface((PLAY_WIDTH, PLAY_HEIGHT), pygame.SRCALPHA)
            overlay.fill((10, 12, 20, 210))
            self.screen.blit(overlay, (TOP_LEFT_X, TOP_LEFT_Y))

            msg = "PAUZA" if self.paused else "O'YIN TUGADI!"
            sub = "Davom etish: P" if self.paused else "Qayta boshlash: R"

            msg_surf = self.font_title.render(msg, True, (255, 70, 95) if self.game_over else ACCENT_COLOR)
            sub_surf = self.font_header.render(sub, True, TEXT_COLOR)

            self.screen.blit(msg_surf, (TOP_LEFT_X + (PLAY_WIDTH - msg_surf.get_width()) // 2, SCREEN_HEIGHT // 2 - 40))
            self.screen.blit(sub_surf, (TOP_LEFT_X + (PLAY_WIDTH - sub_surf.get_width()) // 2, SCREEN_HEIGHT // 2 + 15))

        pygame.display.flip()

    def run(self):
        running = True
        move_delay = 0
        keys_held = {pygame.K_LEFT: 0, pygame.K_RIGHT: 0, pygame.K_DOWN: 0}

        while running:
            dt = self.clock.tick(60) / 1000.0

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        self.reset_game()
                    elif event.key == pygame.K_p and not self.game_over:
                        self.paused = not self.paused

                    if not self.game_over and not self.paused:
                        if event.key == pygame.K_LEFT:
                            if self.valid_position(self.current_piece, adj_x=-1):
                                self.current_piece.x -= 1
                            keys_held[pygame.K_LEFT] = 0.18
                        elif event.key == pygame.K_RIGHT:
                            if self.valid_position(self.current_piece, adj_x=1):
                                self.current_piece.x += 1
                            keys_held[pygame.K_RIGHT] = 0.18
                        elif event.key == pygame.K_DOWN:
                            if self.valid_position(self.current_piece, adj_y=1):
                                self.current_piece.y += 1
                                self.score += 1
                            keys_held[pygame.K_DOWN] = 0.08
                        elif event.key == pygame.K_UP:
                            self.rotate_piece()
                        elif event.key == pygame.K_SPACE:
                            self.hard_drop()
                        elif event.key == pygame.K_c:
                            self.hold_current_piece()

            # Tugma bosib turilganda silliq harakat
            if not self.game_over and not self.paused:
                pressed







