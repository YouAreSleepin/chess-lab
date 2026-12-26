# -*- coding: utf-8 -*-
import ctypes
import random
import sys
import tkinter as tk
from tkinter import messagebox
from pathlib import Path

import chess
import chess.variant
from PIL import Image, ImageDraw, ImageFilter, ImageTk

# --- DPI awareness ---
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    try:
        ctypes.windll.user32.SetProcessDPIAware()
    except Exception:
        pass

LANCZOS = getattr(Image, "Resampling", Image).LANCZOS

THEMES = {
    "Chess.com 2010": {
        "bg": "#e9e9e6",
        "header": "#3d6b35", "header_fg": "#ffffff", "header_dim": "#cfe3c6",
        "panel": "#f7f7f5", "panel2": "#ededeb", "panel_border": "#d5d5d2",
        "fg": "#2b2b2b", "dim": "#777777",
        "accent": "#629924", "accent_hi": "#7ab530",
        "secondary_bg": "#ffffff", "secondary_bg_hover": "#e8e8e5", "secondary_fg": "#333333",
        "accent_bg": "#629924", "accent_bg_hover": "#72b12d", "accent_fg": "#ffffff",
        "hist_bg": "#ffffff", "hist_fg": "#333333", "hist_border": "#d5d5d2",
        "board_border": "#3d6b35", "board_inner_border": "#2f5429", "board_edge": "#3d6b35",
        "light": "#eeeed2", "light2": "#e2e2c2", "dark": "#769656", "dark2": "#6a8a4b",
        "coord": "#555555",
        "hl_last": (255, 255, 51, 100),
        "hl_sel": (255, 165, 0, 110),
        "hl_check": (220, 40, 40, 130),
        "dot": (20, 50, 20, 75),
        "ring": (20, 70, 20, 130),
        "piece_white_top": (255, 255, 250), "piece_white_bot": (226, 218, 200),
        "piece_white_stroke": (50, 45, 38), "piece_white_detail": (120, 100, 75),
        "piece_black_top": (70, 70, 70), "piece_black_bot": (18, 18, 18),
        "piece_black_stroke": (5, 5, 5), "piece_black_detail": (170, 170, 170),
    },
    "Classic Wood": {
        "bg": "#1b130c",
        "header": "#3a2818", "header_fg": "#f5e7d2", "header_dim": "#b8a086",
        "panel": "#251b12", "panel2": "#302319", "panel_border": "#3d2d1f",
        "fg": "#f0e4d0", "dim": "#a48f77",
        "accent": "#d9a441", "accent_hi": "#f0bd5c",
        "secondary_bg": "#32251a", "secondary_bg_hover": "#433222", "secondary_fg": "#f0e4d0",
        "accent_bg": "#a86f2a", "accent_bg_hover": "#c78635", "accent_fg": "#fff6e8",
        "hist_bg": "#1a120b", "hist_fg": "#e8d9c2", "hist_border": "#3d2d1f",
        "board_border": "#0d0805", "board_inner_border": "#5c3f22", "board_edge": "#3b2814",
        "light": "#f0d9b5", "light2": "#e6cba2", "dark": "#b58863", "dark2": "#a87953",
        "coord": "#b8a086",
        "hl_last": (255, 220, 80, 90),
        "hl_sel": (255, 160, 40, 100),
        "hl_check": (230, 60, 50, 120),
        "dot": (60, 35, 15, 85),
        "ring": (90, 55, 25, 150),
        "piece_white_top": (255, 248, 232), "piece_white_bot": (226, 199, 158),
        "piece_white_stroke": (60, 38, 18), "piece_white_detail": (150, 110, 65),
        "piece_black_top": (75, 54, 36), "piece_black_bot": (22, 13, 7),
        "piece_black_stroke": (5, 2, 0), "piece_black_detail": (160, 120, 75),
    },
    "Dark": {
        "bg": "#0b0d0f",
        "header": "#12171b", "header_fg": "#e6e0d4", "header_dim": "#8a948f",
        "panel": "#12161a", "panel2": "#181e24", "panel_border": "#222b32",
        "fg": "#e2dcd0", "dim": "#7c8582",
        "accent": "#8fae9a", "accent_hi": "#b4d6c1",
        "secondary_bg": "#1a2128", "secondary_bg_hover": "#232c35", "secondary_fg": "#e2dcd0",
        "accent_bg": "#284234", "accent_bg_hover": "#335443", "accent_fg": "#d9f2e3",
        "hist_bg": "#0d1114", "hist_fg": "#cfc9bd", "hist_border": "#222b32",
        "board_border": "#050708", "board_inner_border": "#2e3d35", "board_edge": "#1b2420",
        "light": "#5e7668", "light2": "#556b5e", "dark": "#2e4036", "dark2": "#28382f",
        "coord": "#7c8582",
        "hl_last": (214, 200, 110, 80),
        "hl_sel": (180, 220, 190, 95),
        "hl_check": (200, 80, 80, 125),
        "dot": (215, 235, 220, 65),
        "ring": (215, 235, 220, 130),
        "piece_white_top": (248, 246, 238), "piece_white_bot": (210, 205, 190),
        "piece_white_stroke": (20, 24, 26), "piece_white_detail": (120, 120, 110),
        "piece_black_top": (60, 68, 70), "piece_black_bot": (12, 15, 17),
        "piece_black_stroke": (0, 0, 0), "piece_black_detail": (150, 170, 160),
    },
    "Terminal": {
        "bg": "#000000",
        "header": "#000000", "header_fg": "#ffffff", "header_dim": "#777777",
        "panel": "#080808", "panel2": "#111111", "panel_border": "#222222",
        "fg": "#e6e6e6", "dim": "#666666",
        "accent": "#ffffff", "accent_hi": "#ffffff",
        "secondary_bg": "#101010", "secondary_bg_hover": "#1a1a1a", "secondary_fg": "#e6e6e6",
        "accent_bg": "#ffffff", "accent_bg_hover": "#d0d0d0", "accent_fg": "#000000",
        "hist_bg": "#030303", "hist_fg": "#d0d0d0", "hist_border": "#222222",
        "board_border": "#333333", "board_inner_border": "#111111", "board_edge": "#444444",
        "light": "#1c1c1c", "light2": "#181818", "dark": "#060606", "dark2": "#020202",
        "coord": "#666666",
        "hl_last": (255, 255, 255, 55),
        "hl_sel": (255, 255, 255, 90),
        "hl_check": (255, 70, 70, 150),
        "dot": (255, 255, 255, 70),
        "ring": (255, 255, 255, 150),
        "piece_white_top": (255, 255, 255), "piece_white_bot": (230, 230, 230),
        "piece_white_stroke": (0, 0, 0), "piece_white_detail": (80, 80, 80),
        "piece_black_top": (20, 20, 20), "piece_black_bot": (0, 0, 0),
        "piece_black_stroke": (210, 210, 210), "piece_black_detail": (190, 190, 190),
    },
}

VARIANTS = {
    "Standard": chess.Board,
    "Chess 960": chess.Board,
    "Three-check": chess.variant.ThreeCheckBoard,
    "King of the Hill": chess.variant.KingOfTheHillBoard,
}

VALUES = {
    chess.PAWN: 1, chess.KNIGHT: 3, chess.BISHOP: 3,
    chess.ROOK: 5, chess.QUEEN: 9, chess.KING: 0
}


def rrect(draw, box, radius, fill=None, outline=None, width=1):
    try:
        draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)
    except Exception:
        draw.rectangle(box, fill=fill, outline=outline, width=width)


def make_piece_sprite(ptype: str, is_white: bool, theme: dict, target_px: int):
    S = 240
    mask = Image.new("L", (S, S), 0)
    d = ImageDraw.Draw(mask)

    OX, OY, U = 8.0, 6.0, 2.2

    def X(x):
        return OX + x * U

    def Y(y):
        return OY + y * U

    def ell(x, y, rx, ry):
        d.ellipse([X(x - rx), Y(y - ry), X(x + rx), Y(y + ry)], fill=255)

    def rr(x1, y1, x2, y2, r):
        rrect(d, [X(x1), Y(y1), X(x2), Y(y2)], int(r * U), fill=255)

    def poly(pts):
        d.polygon([(X(x), Y(y)) for x, y in pts], fill=255)

    def cut_rect(x1, y1, x2, y2):
        d.rectangle([X(x1), Y(y1), X(x2), Y(y2)], fill=0)

    # общая подставка
    ell(50, 94, 26, 5)
    rr(24, 84, 76, 93, 4)

    if ptype == "P":
        poly([(36, 84), (41, 60), (59, 60), (64, 84)])
        ell(50, 59, 19, 5)
        ell(50, 40, 15, 16)
    elif ptype == "R":
        poly([(31, 84), (34, 48), (66, 48), (69, 84)])
        rr(27, 43, 73, 52, 3)
        rr(24, 22, 76, 44, 3)
        cut_rect(36, 18, 43, 32)
        cut_rect(57, 18, 64, 32)
    elif ptype == "N":
        poly([
            (24, 84), (30, 70), (34, 58), (38, 46), (42, 32),
            (44, 20), (48, 12), (55, 9), (62, 11), (69, 18),
            (75, 30), (78, 40), (74, 44), (66, 44), (63, 50),
            (67, 58), (72, 68), (68, 80), (58, 84)
        ])
        poly([(42, 20), (46, 6), (52, 16)])
    elif ptype == "B":
        poly([(36, 84), (36, 68), (42, 56), (50, 46), (58, 56), (64, 68), (64, 84)])
        ell(50, 58, 20, 5)
        ell(50, 36, 14, 18)
        ell(50, 15, 5, 6)
        ell(50, 9, 3, 3)
    elif ptype == "Q":
        poly([(34, 84), (36, 64), (42, 52), (58, 52), (64, 64), (66, 84)])
        ell(50, 54, 21, 4)
        rr(30, 40, 70, 50, 2)
        poly([
            (28, 42), (24, 24), (35, 36), (37, 14), (46, 34),
            (50, 18), (54, 34), (63, 14), (65, 36), (76, 24), (72, 42)
        ])
        ell(24, 22, 4, 4)
        ell(37, 12, 4, 4)
        ell(50, 16, 4, 4)
        ell(63, 12, 4, 4)
        ell(76, 22, 4, 4)
    elif ptype == "K":
        poly([(34, 84), (36, 64), (42, 52), (58, 52), (64, 64), (66, 84)])
        ell(50, 54, 21, 4)
        rr(30, 40, 70, 50, 2)
        poly([
            (28, 42), (26, 28), (37, 36), (42, 22),
            (50, 34), (58, 22), (63, 36), (74, 28), (72, 42)
        ])
        rr(46.5, 8, 53.5, 34, 1)
        rr(40, 16, 60, 22, 1)
        ell(26, 26, 4, 4)
        ell(74, 26, 4, 4)

    # детали
    det = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    dd = ImageDraw.Draw(det)

    if is_white:
        detail_rgb = theme["piece_white_detail"]
        stroke_rgb = theme["piece_white_stroke"]
    else:
        detail_rgb = theme["piece_black_detail"]
        stroke_rgb = theme["piece_black_stroke"]

    def dline(points, width=3):
        dd.line([(X(x), Y(y)) for x, y in points], fill=detail_rgb + (255,), width=width)

    def dell(x, y, rx, ry, fill=None):
        dd.ellipse(
            [X(x - rx), Y(y - ry), X(x + rx), Y(y + ry)],
            fill=(fill if fill else detail_rgb) + (255,)
        )

    if ptype == "N":
        dell(61, 28, 3.0, 2.2, fill=(20, 20, 20) if is_white else (235, 235, 235))
        dline([(68, 36), (73, 40)], 2)
        dline([(40, 34), (47, 30), (41, 44)], 2)
    elif ptype == "B":
        dline([(43, 34), (57, 22)], 3)
        dline([(50, 44), (50, 52)], 2)
    elif ptype == "R":
        dline([(42, 52), (42, 80)], 2)
        dline([(50, 52), (50, 80)], 2)
        dline([(58, 52), (58, 80)], 2)
    elif ptype == "Q":
        dline([(38, 46), (36, 62)], 2)
        dline([(50, 46), (50, 62)], 2)
        dline([(62, 46), (64, 62)], 2)
    elif ptype == "K":
        dline([(40, 46), (38, 62)], 2)
        dline([(60, 46), (62, 62)], 2)

    det.putalpha(
        Image.composite(
            det.getchannel("A"),
            Image.new("L", (S, S), 0),
            mask
        )
    )

    # градиент заливки
    top = theme["piece_white_top"] if is_white else theme["piece_black_top"]
    bot = theme["piece_white_bot"] if is_white else theme["piece_black_bot"]
    grad = Image.new("RGB", (1, S))
    for yy in range(S):
        t = yy / (S - 1)
        col = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
        grad.putpixel((0, yy), col)
    grad = grad.resize((S, S))

    # контур
    stroke_px = 5
    outline_mask = mask.filter(ImageFilter.MaxFilter(stroke_px * 2 + 1))
    outline = Image.new("RGBA", (S, S), stroke_rgb + (255,))
    outline.putalpha(outline_mask)

    fill = grad.convert("RGBA")
    fill.putalpha(mask)

    sprite = Image.alpha_composite(outline, fill)
    sprite = Image.alpha_composite(sprite, det)

    # мягкая тень
    shadow_mask = mask.filter(ImageFilter.GaussianBlur(3)).point(lambda p: int(p * 0.36))
    shadow_layer = Image.new("RGBA", (S, S), (0, 0, 0, 255))
    shadow_layer.putalpha(shadow_mask)
    shadow_canvas = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    shadow_canvas.paste(shadow_layer, (6, 7))

    final = Image.alpha_composite(shadow_canvas, sprite)
    final = final.resize((target_px, target_px), LANCZOS)
    return final


class ChessLab:
    def __init__(self, root):
        self.root = root
        self.root.title("Chess Lab")

        try:
            dpi = ctypes.windll.user32.GetDpiForSystem()
        except Exception:
            dpi = 96
        self.scale = max(1.0, min(2.0, dpi / 96.0))

        self.SQ = int(72 * self.scale)
        self.MARGIN = int(34 * self.scale)
        self.BOARD_PX = self.MARGIN * 2 + self.SQ * 8
        self.PANEL_W = int(336 * self.scale)
        self.HEADER_H = int(54 * self.scale)
        self.SPRITE_PX = int(self.SQ * 1.18)

        self.root.geometry(
            f"{self.BOARD_PX + self.PANEL_W}x{self.HEADER_H + self.BOARD_PX}"
        )
        self.root.minsize(
            self.BOARD_PX + int(280 * self.scale),
            self.HEADER_H + self.BOARD_PX
        )

        self.theme_name = tk.StringVar(value="Chess.com 2010")
        self.variant_name = tk.StringVar(value="Standard")
        self.bot_name = tk.StringVar(value="Greedy")
        self.side_name = tk.StringVar(value="White")

        self.board = chess.Board()
        self.flipped = False
        self.selected = None
        self.last_move = None
        self.human_color = chess.WHITE
        self.game_over = False
        self.blind = False
        self.promo_sq = None
        self.promo_from = None
        self.san_moves = []

        self._base_cache = {}
        self._sprite_cache = {}
        self._photo = None
        self._buttons = []
        self._promo_buttons = []

        self._build_ui()
        self._apply_theme()
        self._new_game()

    # ------------------------------------------------------------------
    def font(self, size, weight="normal", family="Segoe UI"):
        return (family, -int(size * self.scale), weight)

    def _build_ui(self):
        self.header = tk.Frame(self.root, height=self.HEADER_H)
        self.header.pack(side=tk.TOP, fill=tk.X)
        self.header.pack_propagate(False)

        self.lbl_title = tk.Label(self.header, text="CHESS LAB",
                                  font=self.font(17, "bold"))
        self.lbl_title.pack(side=tk.LEFT, padx=int(18 * self.scale))

        tk.Frame(self.header, width=1).pack(side=tk.LEFT, fill=tk.Y,
                                            pady=int(12 * self.scale))

        self.lbl_sub = tk.Label(self.header, text="",
                                font=self.font(11))
        self.lbl_sub.pack(side=tk.LEFT, padx=int(14 * self.scale))

        self.lbl_header_status = tk.Label(self.header, text="",
                                          font=self.font(13, "bold"))
        self.lbl_header_status.pack(side=tk.RIGHT,
                                    padx=int(18 * self.scale))

        self.body = tk.Frame(self.root)
        self.body.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        self.canvas = tk.Canvas(
            self.body,
            width=self.BOARD_PX,
            height=self.BOARD_PX,
            highlightthickness=0,
            bd=0,
        )
        self.canvas.pack(side=tk.LEFT)
        self.canvas.bind("<Button-1>", self._on_click)
        self._img_item = self.canvas.create_image(0, 0, anchor="nw")

        self.panel = tk.Frame(self.body, width=self.PANEL_W)
        self.panel.pack(side=tk.RIGHT, fill=tk.Y)
        self.panel.pack_propagate(False)

        self._build_panel()

    def _build_panel(self):
        padx = int(16 * self.scale)

        def section(text):
            lbl = tk.Label(self.panel, text=text, anchor="w",
                           font=self.font(10, "bold", "Consolas"))
            lbl.pack(fill=tk.X, padx=padx, pady=(int(14 * self.scale), int(6 * self.scale)))
            return lbl

        def add_btn(text, cmd, role="secondary", parent=None, height=None):
            parent = parent or self.panel
            b = tk.Button(
                parent, text=text, command=cmd,
                relief="flat", bd=0, highlightthickness=1,
                cursor="hand2", anchor="w",
                font=self.font(11, "bold" if role == "accent" else "normal"),
                padx=int(12 * self.scale),
                pady=int(7 * self.scale),
            )
            b._role = role
            b.bind("<Enter>", lambda e, x=b: self._btn_hover(x, True))
            b.bind("<Leave>", lambda e, x=b: self._btn_hover(x, False))
            self._buttons.append(b)
            return b

        self.sec_setup = section("GAME SETUP")

        self.btn_theme = add_btn("", self._cycle_theme, role="selector")
        self.btn_theme.pack(fill=tk.X, padx=padx, pady=int(3 * self.scale))

        self.btn_variant = add_btn("", self._cycle_variant, role="selector")
        self.btn_variant.pack(fill=tk.X, padx=padx, pady=int(3 * self.scale))

        self.btn_bot = add_btn("", self._cycle_bot, role="selector")
        self.btn_bot.pack(fill=tk.X, padx=padx, pady=int(3 * self.scale))

        self.btn_side = add_btn("", self._cycle_side, role="selector")
        self.btn_side.pack(fill=tk.X, padx=padx, pady=int(3 * self.scale))

        self.btn_new = add_btn("NEW GAME", self._new_game, role="accent")
        self.btn_new.pack(fill=tk.X, padx=padx,
                          pady=(int(14 * self.scale), int(6 * self.scale)))

        row1 = tk.Frame(self.panel)
        row1.pack(fill=tk.X, padx=padx, pady=int(3 * self.scale))
        self.btn_undo = add_btn("UNDO", self._undo, role="secondary", parent=row1)
        self.btn_undo.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, int(3 * self.scale)))
        self.btn_flip = add_btn("FLIP", self._flip, role="secondary", parent=row1)
        self.btn_flip.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=int(3 * self.scale))
        self.btn_blind = add_btn("BLIND", self._toggle_blind, role="secondary", parent=row1)
        self.btn_blind.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(int(3 * self.scale), 0))

        self.btn_fen = add_btn("COPY FEN", self._copy_fen, role="secondary")
        self.btn_fen.pack(fill=tk.X, padx=padx, pady=int(3 * self.scale))

        self.promo_frame = tk.Frame(self.panel)
        self.lbl_promo = tk.Label(self.promo_frame, text="PROMOTION",
                                  font=self.font(10, "bold", "Consolas"))
        self.lbl_promo.pack(side=tk.LEFT, padx=(int(10 * self.scale), int(6 * self.scale)))

        self.sec_status = section("STATUS")
        self.lbl_status_main = tk.Label(self.panel, text="", anchor="w",
                                        font=self.font(16, "bold"))
        self.lbl_status_main.pack(fill=tk.X, padx=padx, pady=(0, int(2 * self.scale)))

        self.lbl_status_sub = tk.Label(self.panel, text="", anchor="w",
                                       font=self.font(10, "normal", "Consolas"))
        self.lbl_status_sub.pack(fill=tk.X, padx=padx, pady=(0, int(8 * self.scale)))

        self.sec_moves = section("MOVES")

        self.hist_wrap = tk.Frame(self.panel)
        self.hist_wrap.pack(fill=tk.BOTH, expand=True,
                            padx=padx, pady=(0, int(14 * self.scale)))

        self.hist_text = tk.Text(
            self.hist_wrap,
            state=tk.DISABLED,
            wrap="word",
            font=self.font(11, "normal", "Consolas"),
            bd=0,
            highlightthickness=1,
            padx=int(6 * self.scale),
            pady=int(6 * self.scale),
        )
        self.hist_scroll = tk.Scrollbar(self.hist_wrap, command=self.hist_text.yview,
                                        bd=0, highlightthickness=0)
        self.hist_text.configure(yscrollcommand=self.hist_scroll.set)
        self.hist_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.hist_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    # ------------------------------------------------------------------
    def _btn_hover(self, btn, enter):
        t = THEMES[self.theme_name.get()]
        role = btn._role
        if role == "accent":
            btn.configure(bg=t["accent_bg_hover"] if enter else t["accent_bg"])
        elif role == "selector":
            btn.configure(bg=t["panel2"] if enter else t["panel"])
        else:
            btn.configure(bg=t["secondary_bg_hover"] if enter else t["secondary_bg"])

    def _style_btn(self, btn, theme):
        role = btn._role
        if role == "accent":
            btn.configure(
                bg=theme["accent_bg"], fg=theme["accent_fg"],
                activebackground=theme["accent_bg_hover"], activeforeground=theme["accent_fg"],
                highlightbackground=theme["accent_bg"],
            )
        elif role == "selector":
            btn.configure(
                bg=theme["panel"], fg=theme["fg"],
                activebackground=theme["panel2"], activeforeground=theme["fg"],
                highlightbackground=theme["panel_border"],
            )
        else:
            btn.configure(
                bg=theme["secondary_bg"], fg=theme["secondary_fg"],
                activebackground=theme["secondary_bg_hover"], activeforeground=theme["secondary_fg"],
                highlightbackground=theme["panel_border"],
            )

    def _apply_theme(self):
        t = THEMES[self.theme_name.get()]

        self.root.configure(bg=t["bg"])
        self.header.configure(bg=t["header"])
        self.lbl_title.configure(bg=t["header"], fg=t["header_fg"])
        self.lbl_sub.configure(bg=t["header"], fg=t["header_dim"])
        self.lbl_header_status.configure(bg=t["header"], fg=t["header_fg"])

        self.body.configure(bg=t["bg"])
        self.canvas.configure(bg=t["bg"])
        self.panel.configure(bg=t["panel"])

        for w in (self.sec_setup, self.sec_status, self.sec_moves):
            w.configure(bg=t["panel"], fg=t["dim"])

        self.lbl_status_main.configure(bg=t["panel"], fg=t["fg"])
        self.lbl_status_sub.configure(bg=t["panel"], fg=t["dim"])

        self.hist_wrap.configure(bg=t["panel"])
        self.hist_text.configure(
            bg=t["hist_bg"], fg=t["hist_fg"],
            insertbackground=t["hist_fg"],
            highlightbackground=t["hist_border"],
            selectbackground=t["accent_bg"], selectforeground=t["accent_fg"],
        )
        self.hist_scroll.configure(
            bg=t["panel2"], troughcolor=t["hist_bg"],
            activebackground=t["secondary_bg_hover"], bd=0, highlightthickness=0
        )

        self.promo_frame.configure(bg=t["panel"])
        self.lbl_promo.configure(bg=t["panel"], fg=t["dim"])

        for b in self._buttons:
            self._style_btn(b, t)

        self.btn_blind.configure(
            fg=t["accent_hi"] if self.blind else t["secondary_fg"],
            text="BLIND ✓" if self.blind else "BLIND",
        )

        self._update_selector_texts()
        self._update_header()

    def _update_selector_texts(self):
        self.btn_theme.configure(text=f"THEME   ·  {self.theme_name.get()}")
        self.btn_variant.configure(text=f"VARIANT ·  {self.variant_name.get()}")
        self.btn_bot.configure(text=f"BOT     ·  {self.bot_name.get()}")
        self.btn_side.configure(text=f"SIDE    ·  {self.side_name.get()}")

    def _update_header(self):
        self.lbl_sub.configure(
            text=f"{self.theme_name.get()}  ·  {self.variant_name.get()}  ·  "
                 f"vs {self.bot_name.get()}  ·  {self.side_name.get()}"
        )
        title, sub = self._status_pair()
        txt = title if not sub else f"{title} · {sub}"
        self.lbl_header_status.configure(text=txt)

    # ------------------------------------------------------------------
    def _cycle_theme(self):
        keys = list(THEMES.keys())
        idx = (keys.index(self.theme_name.get()) + 1) % len(keys)
        self.theme_name.set(keys[idx])
        self._apply_theme()
        self._draw()

    def _cycle_variant(self):
        keys = list(VARIANTS.keys())
        idx = (keys.index(self.variant_name.get()) + 1) % len(keys)
        self.variant_name.set(keys[idx])
        self._new_game()

    def _cycle_bot(self):
        vals = ["Greedy", "Random"]
        idx = (vals.index(self.bot_name.get()) + 1) % len(vals)
        self.bot_name.set(vals[idx])
        self._update_selector_texts()
        self._update_header()

    def _cycle_side(self):
        vals = ["White", "Black"]
        idx = (vals.index(self.side_name.get()) + 1) % len(vals)
        self.side_name.set(vals[idx])
        self._new_game()

    # ------------------------------------------------------------------
    def _new_game(self):
        vname = self.variant_name.get()
        if vname == "Chess 960":
            self.board = chess.Board.from_chess960_pos(random.randrange(960))
        else:
            self.board = VARIANTS[vname]()

        self.san_moves = []
        self.selected = None
        self.last_move = None
        self.game_over = False
        self.blind = False
        self.promo_sq = None
        self.promo_from = None
        self._clear_promo()

        self.human_color = chess.WHITE if self.side_name.get() == "White" else chess.BLACK
        self.flipped = (self.human_color == chess.BLACK)

        self._apply_theme()
        self._update_status()
        self._update_history()
        self._draw()

        if self.board.turn != self.human_color:
            self.root.after(320, self._bot_move)

    def _flip(self):
        self.flipped = not self.flipped
        self._draw()
        self._draw_coords()

    def _toggle_blind(self):
        self.blind = not self.blind
        self._apply_theme()
        self._draw()

    def _copy_fen(self):
        try:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.board.fen())
            self._set_status_extra("FEN copied")
        except Exception:
            pass

    def _undo(self):
        if self.promo_sq is not None:
            self._clear_promo()
            self.selected = None
            self._draw()
            return

        if not self.board.move_stack:
            return

        self.board.pop()
        if self.san_moves:
            self.san_moves.pop()

        if self.board.move_stack and self.board.turn != self.human_color:
            self.board.pop()
            if self.san_moves:
                self.san_moves.pop()

        self.selected = None
        self.last_move = self.board.peek() if self.board.move_stack else None
        self.game_over = self._is_over()
        self._clear_promo()
        self._update_status()
        self._update_history()
        self._draw()

        if self.board.turn != self.human_color and not self.game_over:
            self.root.after(280, self._bot_move)

    def _set_status_extra(self, extra):
        title, sub = self._status_pair()
        if extra:
            sub = f"{sub} · {extra}" if sub else extra
        self.lbl_status_main.configure(text=title)
        self.lbl_status_sub.configure(text=sub)

    # ------------------------------------------------------------------
    def _cell_xy(self, sq):
        f = chess.square_file(sq)
        r = chess.square_rank(sq)
        if self.flipped:
            col = 7 - f
            row = r
        else:
            col = f
            row = 7 - r
        return self.MARGIN + col * self.SQ, self.MARGIN + row * self.SQ

    def _xy_cell(self, x, y):
        col = (x - self.MARGIN) // self.SQ
        row = (y - self.MARGIN) // self.SQ
        if not (0 <= col < 8 and 0 <= row < 8):
            return None
        if self.flipped:
            f, r = 7 - col, row
        else:
            f, r = col, 7 - row
        return chess.square(f, r)

    def _on_click(self, e):
        if self.promo_sq is not None:
            return
        if self.game_over or self._is_over() or self.board.turn != self.human_color:
            return

        sq = self._xy_cell(e.x, e.y)
        if sq is None:
            self.selected = None
            self._draw()
            return

        if self.selected is not None:
            piece = self.board.piece_at(self.selected)
            promo_rank = 7 if self.human_color == chess.WHITE else 0
            if piece and piece.piece_type == chess.PAWN and chess.square_rank(sq) == promo_rank:
                for p in (chess.QUEEN, chess.ROOK, chess.BISHOP, chess.KNIGHT):
                    if chess.Move(self.selected, sq, promotion=p) in self.board.legal_moves:
                        self._show_promo(self.selected, sq)
                        return

            mv = chess.Move(self.selected, sq)
            if mv in self.board.legal_moves:
                self._make_move(mv)
                return

        piece = self.board.piece_at(sq)
        if piece and piece.color == self.human_color:
            self.selected = sq
        else:
            self.selected = None
        self._draw()

    def _show_promo(self, from_sq, to_sq):
        self.promo_from = from_sq
        self.promo_sq = to_sq
        for w in self.promo_frame.winfo_children():
            if w is not self.lbl_promo:
                w.destroy()
        self._promo_buttons = []

        t = THEMES[self.theme_name.get()]
        self.lbl_promo.configure(bg=t["panel"], fg=t["dim"])
        for ptype, char in ((chess.QUEEN, "Q"), (chess.ROOK, "R"),
                            (chess.BISHOP, "B"), (chess.KNIGHT, "N")):
            is_white = self.human_color == chess.WHITE
            _, photo = self._get_sprite(char, is_white)
            b = tk.Button(
                self.promo_frame, image=photo, bd=0, relief="flat",
                bg=t["panel"], activebackground=t["panel2"],
                highlightthickness=0, cursor="hand2",
                command=lambda pt=ptype: self._choose_promo(pt),
            )
            b._photo = photo
            b.pack(side=tk.LEFT, padx=int(2 * self.scale))
            self._promo_buttons.append(b)

        self.promo_frame.pack(fill=tk.X, padx=int(12 * self.scale),
                              pady=(int(6 * self.scale), int(2 * self.scale)),
                              before=self.sec_status)
        self._draw()

    def _choose_promo(self, piece_type):
        if self.promo_from is None or self.promo_sq is None:
            return
        mv = chess.Move(self.promo_from, self.promo_sq, promotion=piece_type)
        self._clear_promo()
        if mv in self.board.legal_moves:
            self._make_move(mv)

    def _clear_promo(self):
        self.promo_from = None
        self.promo_sq = None
        if hasattr(self, "promo_frame"):
            for w in self.promo_frame.winfo_children():
                if w is not self.lbl_promo:
                    w.destroy()
            self.promo_frame.pack_forget()

    # ------------------------------------------------------------------
    def _is_over(self):
        b = self.board
        if b.is_game_over():
            return True
        try:
            if b.is_variant_end():
                return True
        except Exception:
            pass
        return False

    def _make_move(self, move):
        try:
            san = self.board.san(move)
        except Exception:
            san = self.board.uci(move)
        self.board.push(move)
        self.san_moves.append(san)
        self.last_move = move
        self.selected = None
        self.game_over = self._is_over()

        self._update_status()
        self._update_history()
        self._draw()

        if self.game_over:
            return
        if self.board.turn != self.human_color:
            self.root.after(220, self._bot_move)

    def _bot_move(self):
        if self.game_over or self.promo_sq is not None or self._is_over():
            self.game_over = True
            self._update_status()
            self._draw()
            return

        legal = list(self.board.legal_moves)
        if not legal:
            self.game_over = True
            self._update_status()
            self._draw()
            return

        if self.bot_name.get() == "Random":
            move = random.choice(legal)
        else:
            move = self._greedy_move(legal)
        self._make_move(move)

    def _greedy_move(self, legal):
        scored = []
        for mv in legal:
            score = 0.0
            if self.board.is_capture(mv):
                victim = self.board.piece_at(mv.to_square)
                if victim:
                    score += VALUES.get(victim.piece_type, 0) * 10
            self.board.push(mv)
            try:
                if self.board.is_checkmate():
                    score += 10000
                elif self.board.is_check():
                    score += 5
            except Exception:
                pass
            self.board.pop()
            score += random.random() * 0.4
            scored.append((score, mv))

        scored.sort(key=lambda x: x[0], reverse=True)
        top = scored[0][0]
        best = [mv for s, mv in scored if top - s < 0.25]
        return random.choice(best)

    # ------------------------------------------------------------------
    def _status_pair(self):
        b = self.board
        if self._is_over() or self.game_over:
            if b.is_checkmate():
                winner = "Black" if b.turn == chess.WHITE else "White"
                return "CHECKMATE", f"{winner} wins"

            try:
                outcome = b.outcome(claim_draw=False)
            except Exception:
                outcome = None

            if outcome is not None and outcome.winner is not None:
                winner = "White" if outcome.winner == chess.WHITE else "Black"
                return f"{self.variant_name.get().upper()} OVER", f"{winner} wins"

            if b.is_stalemate():
                return "DRAW", "stalemate"
            if b.is_insufficient_material():
                return "DRAW", "insufficient material"
            if b.is_seventyfive_moves():
                return "DRAW", "75-move rule"
            if b.is_fivefold_repetition():
                return "DRAW", "fivefold repetition"
            if b.can_claim_threefold_repetition():
                return "DRAW", "threefold repetition"

            try:
                if b.is_variant_end():
                    res = b.result(claim_draw=False)
                    if res == "1/2-1/2":
                        return "DRAW", self.variant_name.get()
                    if res == "1-0":
                        return "WHITE WINS", self.variant_name.get()
                    if res == "0-1":
                        return "BLACK WINS", self.variant_name.get()
            except Exception:
                pass

            return "GAME OVER", ""

        turn = "White" if b.turn == chess.WHITE else "Black"
        title = f"{turn} to move"
        subs = []
        if b.is_check():
            subs.append("CHECK")
        if self.variant_name.get() == "Three-check":
            rc = getattr(b, "remaining_checks", None)
            if rc is not None:
                subs.append(f"checks: W {rc[chess.WHITE]} / B {rc[chess.BLACK]}")
        if self.blind:
            subs.append("BLINDFOLD")
        return title, " · ".join(subs)

    def _update_status(self):
        title, sub = self._status_pair()
        self.lbl_status_main.configure(text=title)
        self.lbl_status_sub.configure(text=sub)
        self.lbl_header_status.configure(text=title if not sub else f"{title} · {sub}")

    def _update_history(self):
        self.hist_text.configure(state=tk.NORMAL)
        self.hist_text.delete("1.0", tk.END)

        lines = []
        move_no = 1
        i = 0
        while i < len(self.san_moves):
            if i + 1 < len(self.san_moves):
                lines.append(f"{move_no}. {self.san_moves[i]}  {self.san_moves[i+1]}")
                i += 2
            else:
                lines.append(f"{move_no}. {self.san_moves[i]}")
                i += 1
            move_no += 1

        self.hist_text.insert("1.0", "\n".join(lines))
        self.hist_text.configure(state=tk.DISABLED)
        self.hist_text.see(tk.END)

    # ------------------------------------------------------------------
    def _build_base_board(self):
        tname = self.theme_name.get()
        if tname in self._base_cache:
            return self._base_cache[tname]

        t = THEMES[tname]
        W = self.BOARD_PX
        H = self.BOARD_PX
        SS = 2
        big = Image.new("RGB", (W * SS, H * SS), t["bg"])
        bd = ImageDraw.Draw(big)

        m = self.MARGIN * SS
        sq = self.SQ * SS
        size = sq * 8

        rrect(bd, [m - int(9 * SS), m - int(9 * SS),
                   m + size + int(9 * SS), m + size + int(9 * SS)],
              int(10 * SS), fill=t["board_border"])
        rrect(bd, [m - int(4 * SS), m - int(4 * SS),
                   m + size + int(4 * SS), m + size + int(4 * SS)],
              int(6 * SS), fill=t["board_inner_border"])

        def tile(c1, c2):
            g = Image.new("RGB", (1, sq))
            p1 = tuple(int(c1[i:i+2], 16) for i in (1, 3, 5))
            p2 = tuple(int(c2[i:i+2], 16) for i in (1, 3, 5))
            for yy in range(sq):
                k = yy / max(1, sq - 1)
                col = tuple(int(p1[j] + (p2[j] - p1[j]) * k) for j in range(3))
                g.putpixel((0, yy), col)
            return g.resize((sq, sq))

        light_tile = tile(t["light"], t["light2"])
        dark_tile = tile(t["dark"], t["dark2"])

        for r in range(8):
            for c in range(8):
                x = m + c * sq
                y = m + r * sq
                tile_img = light_tile if (r + c) % 2 == 0 else dark_tile
                big.paste(tile_img, (x, y))

        bd.rectangle([m, m, m + size, m + size], outline=t["board_edge"], width=2 * SS)

        base = big.resize((W, H), LANCZOS)
        self._base_cache[tname] = base
        return base

    def _get_sprite(self, ptype, is_white):
        key = (self.theme_name.get(), ptype, is_white)
        if key in self._sprite_cache:
            return self._sprite_cache[key]
        t = THEMES[self.theme_name.get()]
        sprite = make_piece_sprite(ptype, is_white, t, self.SPRITE_PX)
        photo = ImageTk.PhotoImage(sprite)
        self._sprite_cache[key] = (sprite, photo)
        return sprite, photo

    def _draw(self):
        t = THEMES[self.theme_name.get()]
        base = self._build_base_board()
        img = base.copy().convert("RGBA")
        overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
        od = ImageDraw.Draw(overlay)
        M = self.MARGIN
        S = self.SQ

        def sq_rect(sq, color):
            x, y = self._cell_xy(sq)
            od.rectangle([x, y, x + S, y + S], fill=color)

        if self.last_move is not None:
            sq_rect(self.last_move.from_square, t["hl_last"])
            sq_rect(self.last_move.to_square, t["hl_last"])

        if self.selected is not None:
            sq_rect(self.selected, t["hl_sel"])

        if not self.game_over and self.board.is_check():
            ksq = self.board.king(self.board.turn)
            if ksq is not None:
                sq_rect(ksq, t["hl_check"])

        if self.selected is not None and not self.game_over:
            targets = set()
            for mv in self.board.legal_moves:
                if mv.from_square == self.selected:
                    targets.add(mv.to_square)
            for sq in targets:
                x, y = self._cell_xy(sq)
                cx = x + S / 2
                cy = y + S / 2
                if self.board.piece_at(sq):
                    r = S * 0.43
                    od.ellipse([cx - r, cy - r, cx + r, cy + r],
                               outline=t["ring"], width=max(3, int(4 * self.scale)))
                else:
                    r = S * 0.15
                    od.ellipse([cx - r, cy - r, cx + r, cy + r], fill=t["dot"])

        if self.promo_sq is not None:
            x, y = self._cell_xy(self.promo_sq)
            od.rectangle([x + 2, y + 2, x + S - 2, y + S - 2],
                         outline=t["ring"], width=max(3, int(4 * self.scale)))

        img = Image.alpha_composite(img, overlay)

        if not self.blind:
            offset_x = -(self.SPRITE_PX - S) // 2
            offset_y = -int(self.SPRITE_PX * 0.085)
            for sq in chess.SQUARES:
                piece = self.board.piece_at(sq)
                if not piece:
                    continue
                x, y = self._cell_xy(sq)
                is_white = piece.color == chess.WHITE
                sprite, _ = self._get_sprite(piece.symbol().upper(), is_white)
                img.paste(sprite, (x + offset_x, y + offset_y), sprite)

        self._photo = ImageTk.PhotoImage(img.convert("RGB"))
        self.canvas.itemconfig(self._img_item, image=self._photo)
        self._draw_coords()

    def _draw_coords(self):
        t = THEMES[self.theme_name.get()]
        self.canvas.delete("coord")
        fsize = max(8, int(9 * self.scale))
        font = ("Consolas", -fsize, "bold")

        for i in range(8):
            col_letter = chr(ord("a") + (7 - i if self.flipped else i))
            x = self.MARGIN + i * self.SQ + self.SQ / 2
            y = self.MARGIN + self.SQ * 8 + int(16 * self.scale)
            self.canvas.create_text(x, y, text=col_letter, fill=t["coord"],
                                    font=font, tags="coord")

            rank = str(8 - i if not self.flipped else i + 1)
            xr = self.MARGIN - int(18 * self.scale)
            yr = self.MARGIN + i * self.SQ + self.SQ / 2
            self.canvas.create_text(xr, yr, text=rank, fill=t["coord"],
                                    font=font, tags="coord")

        if self.blind:
            cx = self.MARGIN + self.SQ * 4
            cy = self.MARGIN + self.SQ * 4
            self.canvas.create_text(
                cx, cy, text="BLINDFOLD",
                fill=t["dim"], font=self.font(22, "bold", "Consolas"),
                tags="coord"
            )


def main():
    root = tk.Tk()
    ChessLab(root)
    root.mainloop()


if __name__ == "__main__":
    main()