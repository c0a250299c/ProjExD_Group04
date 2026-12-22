"""こうかとんクリッカー"""
from pathlib import Path

import pygame
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))


# 画面と画像の設定
WIDTH, HEIGHT = 1280, 720
BIRD_CENTER = (WIDTH // 6, HEIGHT // 2)
BIRD_SIZE = (200, 200)
FIG_DIR = Path(__file__).resolve().parent / "fig"
FONT_NAMES = "meiryo,yugothic,msgothic,hiraginosans,hiraginokakugothicpro,notosanscjkjp"
TEXT_COLOR = (40, 30, 20)

# ゲームの設定
CLICK_POINT = 1
GOAL_KP = 200

# ミニゲーム用フィールドの設定
FIELD_RECT = pygame.Rect(360, 100, 560, 520)

# 追加機能の設定
GAMES = [
    {"name": "追加機能1", "price": 10},
    {"name": "追加機能2", "price": 20},
    {"name": "追加機能3", "price": 30},
    {"name": "追加機能4", "price": 40},
]


def load_bird():
    """こうかとん画像を指定サイズに収まるように読み込む"""
    image = pygame.image.load(FIG_DIR / "3.png").convert_alpha()
    rect = image.get_rect().fit(pygame.Rect((0, 0), BIRD_SIZE))
    return pygame.transform.smoothscale(image, rect.size)

class CatchBird(pygame.sprite.Sprite):
    def __init__(self,field_size):
        super().__init__()
        img = pygame.image.load(FIG_DIR / "3.png").convert_alpha()
        self.image = pygame.transform.smoothscale(img, (60, 60))
        self.field_w, self.field_h = field_size
        self.rect = self.image.get_rect(midbottom=(self.field_w // 2, self.field_h - 10))
        self.speed = 7

    def update(self, keys):
        if keys[pygame.K_LEFT]:
            self.rect.x-=self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x+=self.speed
        self.rect.clamp_ip(pygame.Rect(0, 0, self.field_w, self.field_h))

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("こうかとんクリッカー")
    font = pygame.font.SysFont(FONT_NAMES, 20)
    clock = pygame.time.Clock()

    # こうかとんの読み込み
    bird = load_bird()
    bird_rect = bird.get_rect(center=BIRD_CENTER)

    # 背景画像の読み込み
    bg = pygame.image.load(FIG_DIR / "pg_bg.jpg").convert()
    bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))

    # ミニゲーム用フィールドの作成
    field = pygame.Surface(FIELD_RECT.size)

    # 追加機能選択ボタンの作成
    buttons = [
        pygame.Rect(960, 100 + i * 100, 290, 80)
        for i in range(len(GAMES))
    ]

    # ゲームデータの初期化
    play_kp = 0
    clear_kp = 0
    selected_game = None
    catch_bird = CatchBird(FIELD_RECT.size)
    running = True

    while running:
        # イベント処理
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

                # こうかとんのクリック判定
                if bird_rect.collidepoint(event.pos):
                    play_kp += CLICK_POINT

                # 追加機能の選択判定
                for i, button in enumerate(buttons):
                    if button.collidepoint(event.pos):
                        selected_game = i

        # 背景とこうかとんの描画
        screen.blit(bg, (0, 0))
        screen.blit(bird, bird_rect)

        # プレイ用KPの描画
        text = font.render(
            f"プレイ用KP：{play_kp:,}", True, TEXT_COLOR
        )
        screen.blit(text, text.get_rect(center=(WIDTH // 6, 100)))

        # クリア用KPの描画
        text = font.render(
            f"クリア用KP：{clear_kp:,} / {GOAL_KP}", True, TEXT_COLOR
        )
        screen.blit(text, text.get_rect(center=(WIDTH // 6, 140)))

        # ミニゲーム用フィールドの描画
        field.fill((240, 240, 240))

        # 選択中の追加機能
        if selected_game == 0:
            keys = pygame.key.get_pressed()
            catch_bird.update(keys)
            field.blit(catch_bird.image, catch_bird.rect)
        
        elif selected_game == 1:
            pass  # 追加機能2

        elif selected_game == 2:
            pass  # 追加機能3

        elif selected_game == 3:
            pass  # 追加機能4

        screen.blit(field, FIELD_RECT)

        # 追加機能選択ボタンの描画
        for i, (game, button) in enumerate(zip(GAMES, buttons)):
            if selected_game == i:
                color = (255, 220, 150)
            else:
                color = (220, 210, 190)

            pygame.draw.rect(screen, color, button)

            name = font.render(game["name"], True, TEXT_COLOR)
            price = font.render(
                f'必要KP：{game["price"]}', True, TEXT_COLOR
            )

            screen.blit(name, (button.x + 10, button.y + 10))
            screen.blit(price, (button.x + 10, button.y + 40))

        # クリア判定
        if clear_kp >= GOAL_KP:
            pass  # クリア判定・クリア画面担当

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()