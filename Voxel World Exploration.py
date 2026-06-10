import sys
import math
import random
import time
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *

# ─────────────────────────── TRANSLATIONS ───────────────────────────
TR = {
    "en": {
        "title": "Voxel World Exploration",
        "play": "Play", "settings": "Settings", "exit": "Exit",
        "resume": "Resume", "main_menu": "Main Menu",
        "theme": "Theme", "language": "Language",
        "dark": "Dark", "light": "Light", "back": "Back",
        "paused": "PAUSED", "health": "HP", "energy": "Energy",
        "score": "Score", "depth": "Depth", "biome": "Biome",
        "fps": "FPS", "pos": "Pos", "selected": "Block",
        "controls": "Controls", "move": "WASD – Move",
        "look": "Mouse – Look", "jump": "Space – Jump",
        "break_b": "LMB – Break", "place_b": "RMB – Place",
        "scroll_b": "Scroll – Select", "esc_b": "ESC – Pause",
        "fly": "F – Fly Toggle", "sprint": "Shift – Sprint",
        "world_gen": "Generate World", "seed": "Seed",
        "size": "Size", "small": "Small", "medium": "Medium",
        "large": "Large", "generate": "Generate",
        "cancel": "Cancel", "welcome": "Welcome, Explorer!",
        "subtitle": "Discover infinite voxel worlds",
        "day": "Day", "night": "Night", "cave": "Cave",
        "forest": "Forest", "desert": "Desert", "snow": "Snow",
        "ocean": "Ocean", "mountain": "Mountain",
        "inventory": "Inventory", "inv_hint": "E – Inventory",
        "blocks": "Blocks", "torch": "Torch", "glass": "Glass",
        "iron": "Iron", "gold": "Gold", "diamond": "Diamond",
        "grass": "Grass", "dirt": "Dirt", "stone": "Stone",
        "wood": "Wood", "sand": "Sand", "water": "Water",
        "leaves": "Leaves", "snow_b": "Snow",
    },
    "zh": {
        "title": "体素世界探索",
        "play": "开始游戏", "settings": "设置", "exit": "退出",
        "resume": "继续", "main_menu": "主菜单",
        "theme": "主题", "language": "语言",
        "dark": "深色", "light": "浅色", "back": "返回",
        "paused": "已暂停", "health": "生命", "energy": "能量",
        "score": "分数", "depth": "深度", "biome": "生物群落",
        "fps": "帧率", "pos": "位置", "selected": "方块",
        "controls": "控制说明", "move": "WASD – 移动",
        "look": "鼠标 – 视角", "jump": "空格 – 跳跃",
        "break_b": "左键 – 破坏", "place_b": "右键 – 放置",
        "scroll_b": "滚轮 – 选择", "esc_b": "ESC – 暂停",
        "fly": "F – 飞行切换", "sprint": "Shift – 冲刺",
        "world_gen": "生成世界", "seed": "种子",
        "size": "大小", "small": "小", "medium": "中",
        "large": "大", "generate": "生成",
        "cancel": "取消", "welcome": "欢迎，探险者！",
        "subtitle": "探索无限体素世界",
        "day": "白天", "night": "夜晚", "cave": "洞穴",
        "forest": "森林", "desert": "沙漠", "snow": "雪地",
        "ocean": "海洋", "mountain": "山脉",
        "inventory": "背包", "inv_hint": "E – 背包",
        "blocks": "方块", "torch": "火把", "glass": "玻璃",
        "iron": "铁矿", "gold": "金矿", "diamond": "钻石",
        "grass": "草地", "dirt": "泥土", "stone": "石头",
        "wood": "木头", "sand": "沙子", "water": "水",
        "leaves": "树叶", "snow_b": "雪",
    },
    "fa": {
        "title": "کاوش دنیای وکسل",
        "play": "بازی", "settings": "تنظیمات", "exit": "خروج",
        "resume": "ادامه", "main_menu": "منو اصلی",
        "theme": "تم", "language": "زبان",
        "dark": "تاریک", "light": "روشن", "back": "برگشت",
        "paused": "توقف", "health": "سلامت", "energy": "انرژی",
        "score": "امتیاز", "depth": "عمق", "biome": "بیوم",
        "fps": "فریم", "pos": "موقعیت", "selected": "بلوک",
        "controls": "کنترل‌ها", "move": "WASD – حرکت",
        "look": "ماوس – نگاه", "jump": "فاصله – پرش",
        "break_b": "کلیک چپ – شکستن", "place_b": "کلیک راست – گذاشتن",
        "scroll_b": "اسکرول – انتخاب", "esc_b": "ESC – توقف",
        "fly": "F – پرواز", "sprint": "Shift – دویدن",
        "world_gen": "ساخت دنیا", "seed": "بذر",
        "size": "اندازه", "small": "کوچک", "medium": "متوسط",
        "large": "بزرگ", "generate": "ساختن",
        "cancel": "لغو", "welcome": "خوش آمدی، کاوشگر!",
        "subtitle": "دنیاهای وکسل بی‌نهایت را کشف کن",
        "day": "روز", "night": "شب", "cave": "غار",
        "forest": "جنگل", "desert": "بیابان", "snow": "برفی",
        "ocean": "اقیانوس", "mountain": "کوهستان",
        "inventory": "کوله‌پشتی", "inv_hint": "E – کوله‌پشتی",
        "blocks": "بلوک‌ها", "torch": "مشعل", "glass": "شیشه",
        "iron": "آهن", "gold": "طلا", "diamond": "الماس",
        "grass": "چمن", "dirt": "خاک", "stone": "سنگ",
        "wood": "چوب", "sand": "شن", "water": "آب",
        "leaves": "برگ", "snow_b": "برف",
    }
}

# ─────────────────────────── THEMES ───────────────────────────
TH = {
    "dark": {
        "bg": "#0d1117", "bg2": "#161b22", "bg3": "#21262d",
        "accent": "#58a6ff", "accent2": "#3fb950", "accent3": "#f78166",
        "text": "#e6edf3", "text2": "#8b949e", "text3": "#484f58",
        "border": "#30363d", "card": "#161b22", "card2": "#21262d",
        "btn": "#21262d", "btn_hover": "#58a6ff", "btn_text": "#e6edf3",
        "progress_bg": "#21262d", "progress_hp": "#3fb950",
        "progress_en": "#58a6ff", "hotbar": "#0d111788",
        "selected_slot": "#58a6ff", "overlay": "#0d111799",
        "sky1": "#0a0e1a", "sky2": "#1a2a4a",
        "ground1": "#1a3a0a", "ground2": "#0a1a05",
        "panel": "#161b22dd", "glow": "#58a6ff44",
    },
    "light": {
        "bg": "#f0f6fc", "bg2": "#dce8f5", "bg3": "#c8daea",
        "accent": "#0969da", "accent2": "#1a7f37", "accent3": "#cf222e",
        "text": "#1f2328", "text2": "#57606a", "text3": "#8c959f",
        "border": "#d0d7de", "card": "#ffffff", "card2": "#f6f8fa",
        "btn": "#f6f8fa", "btn_hover": "#0969da", "btn_text": "#1f2328",
        "progress_bg": "#dce8f5", "progress_hp": "#1a7f37",
        "progress_en": "#0969da", "hotbar": "#ffffffcc",
        "selected_slot": "#0969da", "overlay": "#f0f6fcbb",
        "sky1": "#7ec8e3", "sky2": "#b8e4f5",
        "ground1": "#4a9c2a", "ground2": "#2a6a10",
        "panel": "#ffffffdd", "glow": "#0969da33",
    }
}

# ─────────────────────────── BLOCK DATA ───────────────────────────
BLOCKS = {
    "grass":   {"top": "#56a832", "side": "#7a5c2a", "bot": "#7a5c2a", "emit": 0},
    "dirt":    {"top": "#7a5c2a", "side": "#7a5c2a", "bot": "#7a5c2a", "emit": 0},
    "stone":   {"top": "#8a8a8a", "side": "#787878", "bot": "#787878", "emit": 0},
    "wood":    {"top": "#5c4020", "side": "#8a6030", "bot": "#5c4020", "emit": 0},
    "sand":    {"top": "#d4b84a", "side": "#c4a83a", "bot": "#c4a83a", "emit": 0},
    "water":   {"top": "#1a6ab0", "side": "#155a9a", "bot": "#155a9a", "emit": 0},
    "leaves":  {"top": "#2e7d1a", "side": "#3a8a22", "bot": "#2e7d1a", "emit": 0},
    "snow":    {"top": "#e8f0f8", "side": "#d8e4f0", "bot": "#d8e4f0", "emit": 0},
    "coal":    {"top": "#2a2a2a", "side": "#222222", "bot": "#222222", "emit": 0},
    "iron":    {"top": "#c0a080", "side": "#b09070", "bot": "#b09070", "emit": 0},
    "gold":    {"top": "#d4a800", "side": "#c49800", "bot": "#c49800", "emit": 0},
    "diamond": {"top": "#00d4d4", "side": "#00b8b8", "bot": "#00b8b8", "emit": 0},
    "torch":   {"top": "#ff8c00", "side": "#8a6030", "bot": "#8a6030", "emit": 1},
    "glass":   {"top": "#88ccff88", "side": "#88ccff66", "bot": "#88ccff88", "emit": 0},
    "lava":    {"top": "#ff4400", "side": "#dd3300", "bot": "#dd3300", "emit": 1},
}

HOTBAR_BLOCKS = ["grass", "dirt", "stone", "wood", "sand", "leaves", "torch", "glass", "iron"]


# ─────────────────────────── WORLD ───────────────────────────
class VoxelWorld:
    def __init__(self, seed=42, size=18):
        self.seed = seed
        self.size = size
        self.blocks: dict[tuple, str] = {}
        self._generate()

    def _noise(self, x, z, freq=0.15, amp=6):
        random.seed(int(x * 73856093 ^ int(z) * 19349663 ^ self.seed))
        return random.uniform(-amp, amp)

    def _height(self, x, z):
        h = 5
        h += 4 * math.sin(x * 0.18 + self.seed * 0.07) * math.cos(z * 0.15 + self.seed * 0.05)
        h += 2 * math.sin(x * 0.35 + z * 0.28 + self.seed)
        h += self._noise(x, z, 0.1, 2.5)
        return max(1, int(h))

    def _generate(self):
        random.seed(self.seed)
        s = self.size
        for x in range(-s, s + 1):
            for z in range(-s, s + 1):
                h = self._height(x, z)
                for y in range(0, h):
                    if y == h - 1:
                        bt = "grass"
                    elif y > h - 4:
                        bt = "dirt"
                    elif y < 3 and random.random() < 0.3:
                        bt = random.choice(["coal", "iron", "diamond"])
                    else:
                        bt = "stone"
                    self.blocks[(x, y, z)] = bt
                # sand patches
                if abs(x) + abs(z) < s // 2 and random.random() < 0.15:
                    for y in range(h - 1, h + 1):
                        self.blocks[(x, y, z)] = "sand"
                # trees
                if h > 3 and random.random() < 0.04:
                    th = random.randint(3, 5)
                    for ty in range(h, h + th):
                        self.blocks[(x, ty, z)] = "wood"
                    for lx in range(x - 2, x + 3):
                        for lz in range(z - 2, z + 3):
                            for ly in range(h + th - 2, h + th + 2):
                                if (lx, ly, lz) not in self.blocks:
                                    self.blocks[(lx, ly, lz)] = "leaves"
                # snow peaks
                if h >= 9:
                    self.blocks[(x, h - 1, z)] = "snow"
                    if h >= 10:
                        self.blocks[(x, h, z)] = "snow"

    def get(self, x, y, z):
        return self.blocks.get((x, y, z))

    def add(self, x, y, z, bt):
        self.blocks[(x, y, z)] = bt

    def remove(self, x, y, z):
        self.blocks.pop((x, y, z), None)


# ─────────────────────────── CAMERA ───────────────────────────
class Camera:
    def __init__(self):
        self.x = self.z = 0.0
        self.y = 10.0
        self.yaw = 0.0
        self.pitch = 0.0
        self.vy = 0.0
        self.on_ground = False
        self.flying = False
        self.speed = 0.14
        self.sprint_mult = 1.8

    def direction(self):
        yr, pr = math.radians(self.yaw), math.radians(self.pitch)
        return (math.cos(pr) * math.sin(yr),
                math.sin(pr),
                math.cos(pr) * math.cos(yr))

    def right(self):
        yr = math.radians(self.yaw)
        return math.cos(yr), 0.0, -math.sin(yr)


# ─────────────────────────── RENDERER ───────────────────────────
class VoxelRenderer(QWidget):
    def __init__(self):
        super().__init__()
        self.world: VoxelWorld | None = None
        self.cam = Camera()
        self.theme = "dark"
        self.lang = "en"
        self.keys: set = set()
        self.captured = False
        self.hotbar = HOTBAR_BLOCKS[:]
        self.slot = 0
        self.health = 100
        self.energy = 100
        self.score = 0
        self.day_t = 0.3
        self.paused = False
        self.inv_open = False
        self.highlighted: tuple | None = None
        self.fps = 60
        self._fc = 0
        self._ft = QElapsedTimer()
        self._ft.start()
        self.render_dist = 9
        self._loop = QTimer(self)
        self._loop.timeout.connect(self._tick)
        self._loop.start(16)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setMouseTracking(True)
        self.setMinimumSize(320, 240)
        self._particles: list = []
        self._anim = 0.0

    def t(self, k):
        return TR[self.lang].get(k, k)

    def tc(self):
        return TH[self.theme]

    # ── tick ──
    def _tick(self):
        self._anim += 0.04
        if not self.paused and self.world:
            self._move()
            self._gravity()
            self._update_particles()
            self.day_t = (self.day_t + 0.0008) % 1.0
        self._fc += 1
        if self._ft.elapsed() >= 1000:
            self.fps = self._fc
            self._fc = 0
            self._ft.restart()
        self.update()

    def _move(self):
        sprint = Qt.Key.Key_Shift in self.keys
        spd = self.cam.speed * (self.cam.sprint_mult if sprint else 1.0)
        dx, _, dz = self.cam.direction()
        rx, _, rz = self.cam.right()
        mx = mz = 0.0
        if Qt.Key.Key_W in self.keys:
            mx += dx * spd; mz += dz * spd
        if Qt.Key.Key_S in self.keys:
            mx -= dx * spd; mz -= dz * spd
        if Qt.Key.Key_A in self.keys:
            mx -= rx * spd; mz -= rz * spd
        if Qt.Key.Key_D in self.keys:
            mx += rx * spd; mz += rz * spd
        if self.cam.flying:
            if Qt.Key.Key_Space in self.keys:
                self.cam.y += spd
            if Qt.Key.Key_Shift in self.keys:
                self.cam.y -= spd
        elif Qt.Key.Key_Space in self.keys and self.cam.on_ground:
            self.cam.vy = 0.28
            self.cam.on_ground = False
        self.cam.x += mx
        self.cam.z += mz

    def _gravity(self):
        if self.cam.flying:
            return
        self.cam.vy -= 0.018
        self.cam.y += self.cam.vy
        gx, gz = int(round(self.cam.x)), int(round(self.cam.z))
        ground_y = 0
        for ty in range(14, -1, -1):
            if self.world.get(gx, ty, gz):
                ground_y = ty + 1
                break
        floor = ground_y + 1.75
        if self.cam.y <= floor:
            self.cam.y = floor
            self.cam.vy = 0
            self.cam.on_ground = True
        else:
            self.cam.on_ground = False

    # ── particles ──
    def _add_particles(self, x, y, z, color):
        for _ in range(8):
            self._particles.append({
                "x": x + random.uniform(-0.3, 0.3),
                "y": y + random.uniform(-0.3, 0.3),
                "z": z + random.uniform(-0.3, 0.3),
                "vx": random.uniform(-0.08, 0.08),
                "vy": random.uniform(0.05, 0.15),
                "vz": random.uniform(-0.08, 0.08),
                "life": 1.0, "color": color
            })

    def _update_particles(self):
        alive = []
        for p in self._particles:
            p["x"] += p["vx"]; p["y"] += p["vy"]; p["z"] += p["vz"]
            p["vy"] -= 0.01; p["life"] -= 0.05
            if p["life"] > 0:
                alive.append(p)
        self._particles = alive

    # ── projection ──
    def _proj(self, x, y, z, W, H):
        cx, cy, cz = self.cam.x, self.cam.y, self.cam.z
        rx, ry, rz = x - cx, y - cy, z - cz
        yr = math.radians(self.cam.yaw)
        pr = math.radians(self.cam.pitch)
        cy2, sy2 = math.cos(-yr), math.sin(-yr)
        tx = rx * cy2 - rz * sy2
        tz = rx * sy2 + rz * cy2
        cp, sp = math.cos(-pr), math.sin(-pr)
        ty2 = ry * cp - tz * sp
        tz2 = ry * sp + tz * cp
        if tz2 < 0.25:
            return None
        fov = 1.15
        sx = int(W / 2 + (tx / tz2) * fov * W / 2)
        sy = int(H / 2 - (ty2 / tz2) * fov * H / 2)
        return sx, sy, tz2

    # ── ray cast ──
    def _raycast(self):
        if not self.world:
            return None
        dx, dy, dz = self.cam.direction()
        for i in range(1, 24):
            t = i * 0.22
            bx = int(round(self.cam.x + dx * t))
            by = int(round(self.cam.y + dy * t))
            bz = int(round(self.cam.z + dz * t))
            if self.world.get(bx, by, bz):
                return (bx, by, bz)
        return None

    # ── sky ──
    def _sky_color(self):
        sun = math.sin(math.pi * self.day_t * 2)
        day = max(0.0, sun)
        tc = self.tc()
        if self.theme == "dark":
            r = int(10 + 30 * day); g = int(14 + 40 * day); b = int(26 + 80 * day)
        else:
            r = int(80 + 127 * day); g = int(160 + 66 * day); b = int(180 + 75 * day)
        return QColor(r, g, b), day

    # ── draw block ──
    def _draw_block(self, painter, bx, by, bz, btype, W, H, highlight=False):
        data = BLOCKS.get(btype, BLOCKS["stone"])
        corners = []
        for dx2 in (-0.5, 0.5):
            for dy2 in (-0.5, 0.5):
                for dz2 in (-0.5, 0.5):
                    p = self._proj(bx + dx2, by + dy2, bz + dz2, W, H)
                    corners.append(p)
        if any(c is None for c in corners):
            return

        FACE_IDX = [
            ([0, 2, 3, 1], "side", 0.65, (0, 0, -1)),
            ([4, 6, 7, 5], "side", 0.75, (0, 0, 1)),
            ([0, 4, 5, 1], "side", 0.55, (-1, 0, 0)),
            ([2, 6, 7, 3], "side", 0.85, (1, 0, 0)),
            ([1, 3, 7, 5], "top",  1.00, (0, 1, 0)),
            ([0, 2, 6, 4], "bot",  0.45, (0, -1, 0)),
        ]

        day_bright = max(0.35, math.sin(math.pi * self.day_t * 2) * 0.5 + 0.65)
        cx, cy2, cz = self.cam.x, self.cam.y, self.cam.z

        for idxs, face_key, bright, normal in FACE_IDX:
            dot = (cx - bx) * normal[0] + (cy2 - by) * normal[1] + (cz - bz) * normal[2]
            if dot <= 0:
                continue
            pts = [corners[i] for i in idxs]
            poly = QPolygon([QPoint(p[0], p[1]) for p in pts])
            base = QColor(data[face_key] if face_key in data else data["side"])
            dist = math.sqrt((bx - cx) ** 2 + (by - cy2) ** 2 + (bz - cz) ** 2)
            fog = max(0.1, 1.0 - dist / (self.render_dist * 1.2))
            final_bright = bright * day_bright * fog
            if data.get("emit"):
                final_bright = min(1.0, final_bright + 0.4)
            r = max(0, min(255, int(base.red() * final_bright)))
            g = max(0, min(255, int(base.green() * final_bright)))
            b = max(0, min(255, int(base.blue() * final_bright)))
            if highlight:
                r = min(255, r + 55); g = min(255, g + 55); b = min(255, b + 55)
            col = QColor(r, g, b)
            painter.setBrush(QBrush(col))
            edge = QColor(max(0, r - 25), max(0, g - 25), max(0, b - 25))
            if highlight:
                painter.setPen(QPen(QColor(255, 220, 0), 2))
            else:
                painter.setPen(QPen(edge, 1))
            painter.drawPolygon(poly)

    # ── visible blocks ──
    def _visible(self, W, H):
        if not self.world:
            return []
        cx, cy, cz = self.cam.x, self.cam.y, self.cam.z
        dx, _, dz = self.cam.direction()
        rd = self.render_dist
        result = []
        for (bx, by, bz), bt in self.world.blocks.items():
            dist = math.sqrt((bx - cx) ** 2 + (by - cy) ** 2 + (bz - cz) ** 2)
            if dist > rd:
                continue
            if dist > 1.5:
                fdot = (bx - cx) * dx + (bz - cz) * dz
                if fdot < -1.5:
                    continue
            result.append((dist, bx, by, bz, bt))
        result.sort(key=lambda v: v[0], reverse=True)
        return result

    # ── paintEvent ──
    def paintEvent(self, event):
        W, H = self.width(), self.height()
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        sky_col, day = self._sky_color()
        tc = self.tc()

        # Sky gradient
        grad = QLinearGradient(0, 0, 0, H)
        grad.setColorAt(0, sky_col.darker(140))
        grad.setColorAt(1, sky_col)
        painter.fillRect(0, 0, W, H, QBrush(grad))

        # Sun / Moon
        sun_angle = math.pi * self.day_t * 2 - math.pi / 2
        sx = int(W * 0.5 + math.cos(sun_angle) * W * 0.35)
        sy = int(H * 0.35 - math.sin(sun_angle) * H * 0.28)
        if day > 0.1:
            painter.setBrush(QBrush(QColor(255, 230, 100, int(200 * day))))
            painter.setPen(Qt.PenStyle.NoPen)
            r_sun = max(12, W // 40)
            painter.drawEllipse(QPoint(sx, sy), r_sun, r_sun)
        else:
            painter.setBrush(QBrush(QColor(230, 230, 240, 180)))
            painter.setPen(Qt.PenStyle.NoPen)
            painter.drawEllipse(QPoint(sx, sy), max(10, W // 50), max(10, W // 50))

        # Clouds
        for i in range(5):
            cx_ = int((W * i * 0.22 + self._anim * 15 * (0.5 + i * 0.1)) % W)
            cy_ = int(H * 0.12 + i * 18)
            cw_ = max(60, W // 7)
            ch_ = max(20, H // 22)
            painter.setBrush(QBrush(QColor(255, 255, 255, int(80 * day + 20))))
            painter.setPen(Qt.PenStyle.NoPen)
            painter.drawEllipse(cx_, cy_, cw_, ch_)

        # Ground plane
        ground_grad = QLinearGradient(0, H // 2, 0, H)
        ground_grad.setColorAt(0, QColor(tc["ground1"]))
        ground_grad.setColorAt(1, QColor(tc["ground2"]))
        painter.fillRect(0, H // 2, W, H // 2, QBrush(ground_grad))

        # Voxels
        self.highlighted = self._raycast()
        for dist, bx, by, bz, bt in self._visible(W, H):
            hl = (self.highlighted == (bx, by, bz))
            self._draw_block(painter, bx, by, bz, bt, W, H, hl)

        # Particles
        for p in self._particles:
            proj = self._proj(p["x"], p["y"], p["z"], W, H)
            if proj:
                px_, py_, pz_ = proj
                col = QColor(p["color"])
                col.setAlpha(int(255 * p["life"]))
                painter.setBrush(QBrush(col))
                painter.setPen(Qt.PenStyle.NoPen)
                r_ = max(2, int(6 * p["life"]))
                painter.drawEllipse(QPoint(px_, py_), r_, r_)

        # HUD
        self._draw_hud(painter, W, H)

        if self.paused:
            self._draw_pause(painter, W, H)
        if self.inv_open:
            self._draw_inventory(painter, W, H)

        painter.end()

    # ── HUD ──
    def _draw_hud(self, painter, W, H):
        tc = self.tc()
        fs = max(9, W // 95)

        # Crosshair
        cx_, cy_ = W // 2, H // 2
        cs = max(10, W // 55)
        painter.setPen(QPen(QColor(255, 255, 255, 200), 2))
        painter.drawLine(cx_ - cs, cy_, cx_ + cs, cy_)
        painter.drawLine(cx_, cy_ - cs, cx_, cy_ + cs)
        painter.setBrush(QBrush(QColor(255, 255, 255, 80)))
        painter.drawEllipse(QPoint(cx_, cy_), 3, 3)

        # Info panel top-left
        ip_w = max(160, W // 5)
        ip_h = max(110, H // 6)
        painter.setBrush(QBrush(QColor(tc["panel"])))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawRoundedRect(8, 8, ip_w, ip_h, 8, 8)

        painter.setFont(QFont("Consolas", fs, QFont.Weight.Bold))
        painter.setPen(QPen(QColor(tc["accent"])))
        painter.drawText(16, 26, f"{self.t('fps')}: {self.fps}")
        painter.setFont(QFont("Consolas", fs - 1))
        painter.setPen(QPen(QColor(tc["text"])))
        c = self.cam
        painter.drawText(16, 44, f"{self.t('pos')}: ({c.x:.1f},{c.y:.1f},{c.z:.1f})")
        painter.drawText(16, 60, f"{self.t('selected')}: {self.hotbar[self.slot]}")
        painter.drawText(16, 76, f"{self.t('score')}: {self.score}")
        fly_txt = "✈ FLY" if self.cam.flying else ""
        if fly_txt:
            painter.setPen(QPen(QColor(tc["accent2"])))
            painter.drawText(16, 92, fly_txt)

        # HP & Energy bars
        bar_y_base = H - max(80, H // 8)
        bar_w = max(120, W // 6)
        bh = max(10, H // 45)
        bx_ = 10

        # panel behind bars
        painter.setBrush(QBrush(QColor(tc["panel"])))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawRoundedRect(bx_, bar_y_base - 4, bar_w + 20, bh * 2 + 30, 6, 6)

        painter.setFont(QFont("Arial", max(8, fs - 1)))
        painter.setPen(QPen(QColor(tc["text"])))
        painter.drawText(bx_ + 8, bar_y_base + bh - 2, f"♥ {self.t('health')}: {self.health}%")
        painter.setBrush(QBrush(QColor(tc["progress_bg"])))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawRoundedRect(bx_ + 8, bar_y_base + bh + 2, bar_w, bh, 3, 3)
        painter.setBrush(QBrush(QColor(tc["progress_hp"])))
        painter.drawRoundedRect(bx_ + 8, bar_y_base + bh + 2, int(bar_w * self.health / 100), bh, 3, 3)

        painter.setPen(QPen(QColor(tc["text"])))
        painter.drawText(bx_ + 8, bar_y_base + bh * 2 + 16, f"⚡ {self.t('energy')}: {self.energy}%")
        painter.setBrush(QBrush(QColor(tc["progress_bg"])))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawRoundedRect(bx_ + 8, bar_y_base + bh * 2 + 20, bar_w, bh, 3, 3)
        painter.setBrush(QBrush(QColor(tc["progress_en"])))
        painter.drawRoundedRect(bx_ + 8, bar_y_base + bh * 2 + 20, int(bar_w * self.energy / 100), bh, 3, 3)

        # Hotbar
        n = len(self.hotbar)
        slot_sz = max(44, min(62, W // 13))
        gap = 4
        bar_total = n * (slot_sz + gap) + gap
        bar_x = (W - bar_total) // 2
        bar_y = H - slot_sz - 12

        painter.setBrush(QBrush(QColor(tc["hotbar"])))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawRoundedRect(bar_x - 4, bar_y - 4, bar_total + 8, slot_sz + 16, 10, 10)

        for i, bt in enumerate(self.hotbar):
            sx_ = bar_x + i * (slot_sz + gap)
            sy_ = bar_y
            if i == self.slot:
                painter.setBrush(QBrush(QColor(tc["selected_slot"])))
                painter.setPen(QPen(QColor(255, 255, 255), 2))
            else:
                painter.setBrush(QBrush(QColor(0, 0, 0, 80)))
                painter.setPen(QPen(QColor(tc["border"]), 1))
            painter.drawRoundedRect(sx_, sy_, slot_sz, slot_sz, 5, 5)

            bd = BLOCKS.get(bt, BLOCKS["stone"])
            inner = slot_sz - 14
            painter.setBrush(QBrush(QColor(bd["top"])))
            painter.setPen(Qt.PenStyle.NoPen)
            painter.drawRect(sx_ + 7, sy_ + 7, inner, inner)
            # 3-D mini block
            off = max(4, slot_sz // 10)
            side_c = QColor(bd["side"])
            right_pts = QPolygon([QPoint(sx_ + 7 + inner, sy_ + 7),
                                   QPoint(sx_ + 7 + inner + off, sy_ + 7 - off),
                                   QPoint(sx_ + 7 + inner + off, sy_ + 7 + inner - off),
                                   QPoint(sx_ + 7 + inner, sy_ + 7 + inner)])
            painter.setBrush(QBrush(side_c))
            painter.drawPolygon(right_pts)
            top_c = QColor(bd["top"]).lighter(130)
            top_pts = QPolygon([QPoint(sx_ + 7, sy_ + 7),
                                 QPoint(sx_ + 7 + off, sy_ + 7 - off),
                                 QPoint(sx_ + 7 + inner + off, sy_ + 7 - off),
                                 QPoint(sx_ + 7 + inner, sy_ + 7)])
            painter.setBrush(QBrush(top_c))
            painter.drawPolygon(top_pts)

            # number
            painter.setFont(QFont("Arial", max(7, fs - 2), QFont.Weight.Bold))
            painter.setPen(QPen(QColor(220, 220, 220)))
            painter.drawText(sx_ + 3, sy_ + slot_sz - 3, str(i + 1))

        # Controls hint (top right)
        hints = [self.t("move"), self.t("jump"), self.t("fly"),
                 self.t("break_b"), self.t("place_b"), self.t("inv_hint")]
        hfont = QFont("Arial", max(8, W // 110))
        painter.setFont(hfont)
        fm = QFontMetrics(hfont)
        hw = max(130, max(fm.horizontalAdvance(h_) for h_ in hints) + 20)
        hh = len(hints) * 16 + 12
        hx = W - hw - 8
        hy = 8
        painter.setBrush(QBrush(QColor(tc["panel"])))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawRoundedRect(hx, hy, hw, hh, 6, 6)
        for i, h_ in enumerate(hints):
            painter.setPen(QPen(QColor(tc["text2"])))
            painter.drawText(hx + 10, hy + 18 + i * 16, h_)

    def _draw_pause(self, painter, W, H):
        tc = self.tc()
        painter.setBrush(QBrush(QColor(0, 0, 0, 160)))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawRect(0, 0, W, H)
        f = QFont("Arial", max(20, W // 28), QFont.Weight.Bold)
        painter.setFont(f)
        painter.setPen(QPen(QColor(tc["accent"])))
        txt = self.t("paused")
        fm = QFontMetrics(f)
        tw = fm.horizontalAdvance(txt)
        painter.drawText((W - tw) // 2, H // 2, txt)

    def _draw_inventory(self, painter, W, H):
        tc = self.tc()
        iw, ih = min(480, W - 30), min(340, H - 30)
        ix, iy = (W - iw) // 2, (H - ih) // 2
        painter.setBrush(QBrush(QColor(tc["card"])))
        painter.setPen(QPen(QColor(tc["border"]), 2))
        painter.drawRoundedRect(ix, iy, iw, ih, 14, 14)

        painter.setFont(QFont("Arial", max(12, W // 65), QFont.Weight.Bold))
        painter.setPen(QPen(QColor(tc["accent"])))
        painter.drawText(ix + 18, iy + 32, self.t("inventory"))

        all_blocks = list(BLOCKS.keys())
        slot_sz = min(52, (iw - 40) // 10)
        for i, bt in enumerate(all_blocks):
            col_ = i % 9
            row_ = i // 9
            sx_ = ix + 20 + col_ * (slot_sz + 4)
            sy_ = iy + 50 + row_ * (slot_sz + 4)
            if sx_ + slot_sz > ix + iw - 10:
                continue
            if bt == self.hotbar[self.slot]:
                painter.setBrush(QBrush(QColor(tc["selected_slot"])))
            else:
                painter.setBrush(QBrush(QColor(tc["card2"])))
            painter.setPen(QPen(QColor(tc["border"]), 1))
            painter.drawRoundedRect(sx_, sy_, slot_sz, slot_sz, 4, 4)
            bd = BLOCKS[bt]
            inner = slot_sz - 10
            painter.setBrush(QBrush(QColor(bd["top"])))
            painter.setPen(Qt.PenStyle.NoPen)
            painter.drawRect(sx_ + 5, sy_ + 5, inner, inner)

    # ── input ──
    def keyPressEvent(self, event):
        k = event.key()
        self.keys.add(k)
        if k == Qt.Key.Key_Escape:
            self.paused = not self.paused
            if self.paused:
                self.captured = False
                self.setCursor(Qt.CursorShape.ArrowCursor)
        if k == Qt.Key.Key_E:
            self.inv_open = not self.inv_open
        if k == Qt.Key.Key_F:
            self.cam.flying = not self.cam.flying
        for i, num_k in enumerate([Qt.Key.Key_1, Qt.Key.Key_2, Qt.Key.Key_3,
                                     Qt.Key.Key_4, Qt.Key.Key_5, Qt.Key.Key_6,
                                     Qt.Key.Key_7, Qt.Key.Key_8, Qt.Key.Key_9]):
            if k == num_k and i < len(self.hotbar):
                self.slot = i

    def keyReleaseEvent(self, event):
        self.keys.discard(event.key())

    def mousePressEvent(self, event):
        if self.paused or self.inv_open:
            return
        if not self.captured:
            self.captured = True
            self.setCursor(Qt.CursorShape.BlankCursor)
            QCursor.setPos(self.mapToGlobal(QPoint(self.width() // 2, self.height() // 2)))
            return
        if not self.world:
            return
        if event.button() == Qt.MouseButton.LeftButton:
            h_ = self._raycast()
            if h_:
                bt = self.world.get(*h_)
                bd = BLOCKS.get(bt, BLOCKS["stone"])
                self._add_particles(h_[0], h_[1], h_[2], bd["top"])
                self.world.remove(*h_)
                self.score += 10
        elif event.button() == Qt.MouseButton.RightButton:
            h_ = self._raycast()
            if h_:
                dx, dy, dz = self.cam.direction()
                nx = h_[0] - int(round(dx))
                ny = h_[1] - int(round(dy))
                nz = h_[2] - int(round(dz))
                if not self.world.get(nx, ny, nz):
                    self.world.add(nx, ny, nz, self.hotbar[self.slot])
                    self.score += 5

    def mouseMoveEvent(self, event):
        if not self.captured or self.paused:
            return
        center = self.mapToGlobal(QPoint(self.width() // 2, self.height() // 2))
        gp = self.mapToGlobal(event.pos())
        dx = gp.x() - center.x()
        dy = gp.y() - center.y()
        self.cam.yaw += dx * self.cam.sensitivity if hasattr(self.cam, "sensitivity") else dx * 0.28
        self.cam.pitch -= dy * 0.28
        self.cam.pitch = max(-88, min(88, self.cam.pitch))
        QCursor.setPos(center)

    def wheelEvent(self, event):
        d = event.angleDelta().y()
        n = len(self.hotbar)
        self.slot = (self.slot + (-1 if d > 0 else 1)) % n


Camera.sensitivity = 0.28


# ─────────────────────────── MAIN MENU ───────────────────────────
class MainMenu(QWidget):
    def __init__(self):
        super().__init__()
        self.theme = "dark"
        self.lang = "en"
        self._anim = 0.0
        self._at = QTimer(self)
        self._at.timeout.connect(self._tick)
        self._at.start(30)
        self.on_play = None
        self.on_settings = None
        self.on_exit = None
        self._layout = QVBoxLayout(self)
        self._layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._layout.setContentsMargins(0, 0, 0, 0)
        self._layout.setSpacing(0)
        self._btns: list[QPushButton] = []
        self._title_lbl: QLabel | None = None
        self._sub_lbl: QLabel | None = None
        self._build()

    def _tick(self):
        self._anim += 0.025
        self.update()

    def t(self, k):
        return TR[self.lang].get(k, k)

    def tc(self):
        return TH[self.theme]

    def _build(self):
        self._clear()
        tc = self.tc()
        self.setStyleSheet("background: transparent;")

        self._layout.addStretch(3)

        self._title_lbl = QLabel(self.t("title"))
        self._title_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._title_lbl.setStyleSheet(f"""
            color: {tc['accent']};
            font-size: clamp(18px,3.5vw,38px);
            font-weight: 900;
            background: transparent;
            letter-spacing: 2px;
        """)
        self._title_lbl.setFont(QFont("Arial", 30, QFont.Weight.Bold))
        self._layout.addWidget(self._title_lbl)

        self._sub_lbl = QLabel(self.t("subtitle"))
        self._sub_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._sub_lbl.setStyleSheet(f"color:{tc['text2']};font-size:13px;background:transparent;")
        self._layout.addWidget(self._sub_lbl)
        self._layout.addSpacing(30)

        for key, cb_attr in [("play", "on_play"), ("settings", "on_settings"), ("exit", "on_exit")]:
            btn = self._make_btn(self.t(key))
            cb = getattr(self, cb_attr, None)
            if cb:
                btn.clicked.connect(cb)
            row = QHBoxLayout()
            row.addStretch()
            row.addWidget(btn)
            row.addStretch()
            self._layout.addLayout(row)
            self._layout.addSpacing(10)
            self._btns.append(btn)

        self._layout.addStretch(3)

    def _clear(self):
        while self._layout.count():
            item = self._layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

    def _make_btn(self, text):
        tc = self.tc()
        btn = QPushButton(text)
        btn.setMinimumSize(220, 52)
        btn.setMaximumWidth(360)
        btn.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        btn.setFont(QFont("Arial", 15, QFont.Weight.Bold))
        btn.setStyleSheet(f"""
            QPushButton {{
                background: qlineargradient(x1:0,y1:0,x2:0,y2:1,
                    stop:0 {tc['btn']}, stop:1 {tc['bg2']});
                color: {tc['btn_text']};
                border: 2px solid {tc['accent']};
                border-radius: 12px;
                padding: 10px 24px;
                font-size: 15px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background: {tc['btn_hover']};
                color: #ffffff;
                border: 2px solid {tc['accent2']};
            }}
            QPushButton:pressed {{
                background: {tc['accent2']};
            }}
        """)
        return btn

    def refresh(self):
        self._build()

    def paintEvent(self, event):
        W, H = self.width(), self.height()
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        tc = self.tc()

        grad = QLinearGradient(0, 0, W, H)
        grad.setColorAt(0, QColor(tc["bg"]))
        grad.setColorAt(0.5, QColor(tc["bg2"]))
        grad.setColorAt(1, QColor(tc["bg3"]))
        painter.fillRect(0, 0, W, H, QBrush(grad))

        # Animated voxel grid
        for i in range(30):
            bx_ = int((i * 77 + self._anim * 22) % W)
            by_ = int(H * 0.55 + 28 * math.sin(i * 0.6 + self._anim))
            bs = int(22 + 12 * math.sin(i * 0.4 + self._anim * 0.6))
            alpha = int(50 + 40 * math.sin(i * 0.5 + self._anim))
            btypes = list(BLOCKS.keys())
            bd = BLOCKS[btypes[i % len(btypes)]]
            c = QColor(bd["top"])
            c.setAlpha(alpha)
            painter.setBrush(QBrush(c))
            painter.setPen(Qt.PenStyle.NoPen)
            painter.drawRect(bx_, by_, bs, bs)
            # mini 3-D
            off_ = max(3, bs // 5)
            sc = QColor(bd["side"]); sc.setAlpha(alpha)
            painter.setBrush(QBrush(sc))
            p2 = QPolygon([QPoint(bx_ + bs, by_), QPoint(bx_ + bs + off_, by_ - off_),
                           QPoint(bx_ + bs + off_, by_ + bs - off_), QPoint(bx_ + bs, by_ + bs)])
            painter.drawPolygon(p2)

        # Glow behind title
        glow_grad = QRadialGradient(W / 2, H * 0.3, W * 0.4)
        glow_grad.setColorAt(0, QColor(tc["glow"]))
        glow_grad.setColorAt(1, QColor(0, 0, 0, 0))
        painter.fillRect(0, 0, W, int(H * 0.6), QBrush(glow_grad))

        painter.end()


# ─────────────────────────── SETTINGS ───────────────────────────
class SettingsPage(QWidget):
    def __init__(self):
        super().__init__()
        self.theme = "dark"
        self.lang = "en"
        self.on_back = None
        self.on_theme = None
        self.on_lang = None
        self._outer = QVBoxLayout(self)
        self._outer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._outer.setContentsMargins(20, 20, 20, 20)
        self._build()

    def t(self, k):
        return TR[self.lang].get(k, k)

    def tc(self):
        return TH[self.theme]

    def _build(self):
        while self._outer.count():
            item = self._outer.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        tc = self.tc()
        self.setStyleSheet(f"background: transparent;")

        card = QFrame()
        card.setMaximumWidth(520)
        card.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        card.setStyleSheet(f"""
            QFrame {{
                background-color: {tc['card']};
                border: 1.5px solid {tc['border']};
                border-radius: 16px;
            }}
            QLabel {{ color: {tc['text']}; background: transparent; border: none; }}
            QComboBox {{
                background: {tc['btn']};
                color: {tc['text']};
                border: 1.5px solid {tc['accent']};
                border-radius: 7px;
                padding: 6px 12px;
                min-width: 120px;
                font-size: 13px;
            }}
            QComboBox QAbstractItemView {{
                background: {tc['card2']};
                color: {tc['text']};
                border: 1px solid {tc['border']};
                selection-background-color: {tc['accent']};
            }}
        """)
        vb = QVBoxLayout(card)
        vb.setSpacing(18)
        vb.setContentsMargins(28, 28, 28, 28)

        title = QLabel(self.t("settings"))
        title.setFont(QFont("Arial", 20, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet(f"color:{tc['accent']};background:transparent;border:none;")
        vb.addWidget(title)

        sep = QFrame()
        sep.setFrameShape(QFrame.Shape.HLine)
        sep.setStyleSheet(f"color:{tc['border']};background:{tc['border']};border:none;max-height:1px;")
        vb.addWidget(sep)

        def row(lbl_key, widget):
            h = QHBoxLayout()
            lbl = QLabel(self.t(lbl_key))
            lbl.setFont(QFont("Arial", 13))
            h.addWidget(lbl)
            h.addStretch()
            h.addWidget(widget)
            vb.addLayout(h)

        self._theme_cb = QComboBox()
        self._theme_cb.addItem(self.t("dark"), "dark")
        self._theme_cb.addItem(self.t("light"), "light")
        self._theme_cb.setCurrentIndex(0 if self.theme == "dark" else 1)
        self._theme_cb.currentIndexChanged.connect(
            lambda i: self.on_theme(self._theme_cb.itemData(i)) if self.on_theme else None)
        row("theme", self._theme_cb)

        self._lang_cb = QComboBox()
        self._lang_cb.addItem("English", "en")
        self._lang_cb.addItem("中文", "zh")
        self._lang_cb.addItem("فارسی", "fa")
        li = ["en", "zh", "fa"]
        self._lang_cb.setCurrentIndex(li.index(self.lang) if self.lang in li else 0)
        self._lang_cb.currentIndexChanged.connect(
            lambda i: self.on_lang(self._lang_cb.itemData(i)) if self.on_lang else None)
        row("language", self._lang_cb)

        # Controls reference
        ctrl_card = QFrame()
        ctrl_card.setStyleSheet(f"""
            QFrame {{
                background:{tc['card2']};
                border:1px solid {tc['border']};
                border-radius:10px;
            }}
            QLabel {{color:{tc['text2']};background:transparent;border:none;}}
        """)
        cv = QVBoxLayout(ctrl_card)
        cv.setSpacing(4)
        cv.setContentsMargins(14, 12, 14, 12)
        ctrl_title = QLabel(self.t("controls"))
        ctrl_title.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        ctrl_title.setStyleSheet(f"color:{tc['accent2']};background:transparent;border:none;")
        cv.addWidget(ctrl_title)
        for ck in ["move", "jump", "fly", "sprint", "look",
                   "break_b", "place_b", "scroll_b", "esc_b", "inv_hint"]:
            lbl = QLabel(f"  {self.t(ck)}")
            lbl.setFont(QFont("Arial", 11))
            cv.addWidget(lbl)
        vb.addWidget(ctrl_card)

        btn_style = f"""
            QPushButton {{
                background:{tc['btn']};
                color:{tc['btn_text']};
                border:2px solid {tc['accent']};
                border-radius:10px;
                font-size:14px;
                font-weight:bold;
                padding:9px 22px;
            }}
            QPushButton:hover {{background:{tc['btn_hover']};color:#fff;}}
        """
        back_btn = QPushButton(self.t("back"))
        back_btn.setFont(QFont("Arial", 13, QFont.Weight.Bold))
        back_btn.setMinimumHeight(44)
        back_btn.setStyleSheet(btn_style)
        back_btn.clicked.connect(lambda: self.on_back() if self.on_back else None)
        vb.addWidget(back_btn)

        self._outer.addStretch(1)
        row_h = QHBoxLayout()
        row_h.addStretch()
        row_h.addWidget(card)
        row_h.addStretch()
        self._outer.addLayout(row_h)
        self._outer.addStretch(1)

    def refresh(self):
        self._build()

    def paintEvent(self, event):
        W, H = self.width(), self.height()
        painter = QPainter(self)
        tc = self.tc()
        grad = QLinearGradient(0, 0, W, H)
        grad.setColorAt(0, QColor(tc["bg"]))
        grad.setColorAt(1, QColor(tc["bg2"]))
        painter.fillRect(0, 0, W, H, QBrush(grad))
        painter.end()


# ─────────────────────────── WORLD GEN DIALOG ───────────────────────────
class WorldGenDialog(QDialog):
    def __init__(self, parent=None, theme="dark", lang="en"):
        super().__init__(parent)
        self.theme = theme
        self.lang = lang
        self.chosen_seed = 42
        self.chosen_size = 18
        self.setModal(True)
        self.setMinimumWidth(340)
        self.setWindowTitle(TR[lang].get("world_gen", "Generate World"))
        self._build()

    def t(self, k):
        return TR[self.lang].get(k, k)

    def tc(self):
        return TH[self.theme]

    def _build(self):
        tc = self.tc()
        self.setStyleSheet(f"""
            QDialog {{
                background:{tc['card']};
                border-radius:14px;
            }}
            QLabel {{
                color:{tc['text']};
                background:transparent;
            }}
            QLineEdit, QComboBox {{
                background:{tc['btn']};
                color:{tc['text']};
                border:1.5px solid {tc['accent']};
                border-radius:7px;
                padding:6px 10px;
                font-size:13px;
            }}
            QComboBox QAbstractItemView {{
                background:{tc['card2']};
                color:{tc['text']};
                border:1px solid {tc['border']};
                selection-background-color:{tc['accent']};
            }}
        """)
        layout = QVBoxLayout(self)
        layout.setSpacing(16)
        layout.setContentsMargins(28, 28, 28, 28)

        title = QLabel(self.t("world_gen"))
        title.setFont(QFont("Arial", 17, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet(f"color:{tc['accent']};")
        layout.addWidget(title)

        sep = QFrame()
        sep.setFrameShape(QFrame.Shape.HLine)
        sep.setStyleSheet(f"background:{tc['border']};max-height:1px;border:none;")
        layout.addWidget(sep)

        # Seed row
        seed_row = QHBoxLayout()
        seed_lbl = QLabel(self.t("seed"))
        seed_lbl.setFont(QFont("Arial", 13))
        self._seed_edit = QLineEdit(str(random.randint(1000, 99999)))
        self._seed_edit.setFont(QFont("Arial", 13))
        seed_row.addWidget(seed_lbl)
        seed_row.addStretch()
        seed_row.addWidget(self._seed_edit)
        layout.addLayout(seed_row)

        # Size row
        size_row = QHBoxLayout()
        size_lbl = QLabel(self.t("size"))
        size_lbl.setFont(QFont("Arial", 13))
        self._size_cb = QComboBox()
        self._size_cb.addItem(self.t("small"), 12)
        self._size_cb.addItem(self.t("medium"), 18)
        self._size_cb.addItem(self.t("large"), 26)
        self._size_cb.setCurrentIndex(1)
        self._size_cb.setFont(QFont("Arial", 13))
        size_row.addWidget(size_lbl)
        size_row.addStretch()
        size_row.addWidget(self._size_cb)
        layout.addLayout(size_row)

        layout.addSpacing(8)

        btn_row = QHBoxLayout()
        btn_style = f"""
            QPushButton {{
                background:{tc['btn']};
                color:{tc['btn_text']};
                border:2px solid {tc['accent']};
                border-radius:9px;
                font-size:13px;
                font-weight:bold;
                padding:8px 20px;
            }}
            QPushButton:hover {{background:{tc['btn_hover']};color:#fff;}}
        """
        gen_btn = QPushButton(self.t("generate"))
        gen_btn.setFont(QFont("Arial", 13, QFont.Weight.Bold))
        gen_btn.setMinimumHeight(40)
        gen_btn.setStyleSheet(btn_style)
        gen_btn.clicked.connect(self._accept)

        cancel_btn = QPushButton(self.t("cancel"))
        cancel_btn.setFont(QFont("Arial", 13))
        cancel_btn.setMinimumHeight(40)
        cancel_btn.setStyleSheet(btn_style)
        cancel_btn.clicked.connect(self.reject)

        btn_row.addWidget(cancel_btn)
        btn_row.addStretch()
        btn_row.addWidget(gen_btn)
        layout.addLayout(btn_row)

    def _accept(self):
        try:
            self.chosen_seed = int(self._seed_edit.text())
        except ValueError:
            self.chosen_seed = hash(self._seed_edit.text()) % 99999
        self.chosen_size = self._size_cb.currentData()
        self.accept()


# ─────────────────────────── MAIN APP ───────────────────────────
class VoxelApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.theme = "dark"
        self.lang = "en"
        self.setWindowTitle(TR[self.lang]["title"])
        self.setMinimumSize(640, 420)
        self.resize(1100, 720)
        self._stack = QStackedWidget()
        self.setCentralWidget(self._stack)

        # Pages
        self._menu = MainMenu()
        self._settings_pg = SettingsPage()
        self._renderer = VoxelRenderer()

        self._stack.addWidget(self._menu)        # index 0
        self._stack.addWidget(self._settings_pg) # index 1
        self._stack.addWidget(self._renderer)    # index 2

        # Wire menu callbacks
        self._menu.on_play = self._show_world_gen
        self._menu.on_settings = self._show_settings
        self._menu.on_exit = self._confirm_exit

        # Wire settings callbacks
        self._settings_pg.on_back = self._show_menu
        self._settings_pg.on_theme = self._change_theme
        self._settings_pg.on_lang = self._change_lang

        self._apply_theme()
        self._stack.setCurrentIndex(0)

    # ── navigation ──
    def _show_menu(self):
        if self._renderer.world is not None:
            self._renderer.paused = True
            self._renderer.captured = False
            self._renderer.setCursor(Qt.CursorShape.ArrowCursor)
        self._stack.setCurrentIndex(0)

    def _show_settings(self):
        self._settings_pg.theme = self.theme
        self._settings_pg.lang = self.lang
        self._settings_pg.refresh()
        self._stack.setCurrentIndex(1)

    def _show_game(self):
        self._stack.setCurrentIndex(2)
        self._renderer.paused = False
        self._renderer.setFocus()
        QTimer.singleShot(120, lambda: (
            self._renderer.setCursor(Qt.CursorShape.BlankCursor),
            self._renderer.__setattr__("captured", True),
            QCursor.setPos(self._renderer.mapToGlobal(
                QPoint(self._renderer.width() // 2, self._renderer.height() // 2)
            ))
        ))

    # ── world gen ──
    def _show_world_gen(self):
        dlg = WorldGenDialog(self, theme=self.theme, lang=self.lang)
        if dlg.exec() == QDialog.DialogCode.Accepted:
            seed = dlg.chosen_seed
            size = dlg.chosen_size
            self._generate_world(seed, size)

    def _generate_world(self, seed, size):
        # Progress dialog
        prog = QProgressDialog(
            TR[self.lang].get("world_gen", "Generating…"),
            None, 0, 0, self
        )
        prog.setWindowModality(Qt.WindowModality.WindowModal)
        prog.setWindowTitle(TR[self.lang].get("world_gen", "Generate World"))
        prog.setMinimumDuration(0)
        prog.setValue(0)
        prog.setStyleSheet(f"""
            QProgressDialog {{
                background:{TH[self.theme]['card']};
                color:{TH[self.theme]['text']};
                border-radius:10px;
            }}
            QLabel {{color:{TH[self.theme]['text']};}}
            QProgressBar {{
                background:{TH[self.theme]['progress_bg']};
                border:1px solid {TH[self.theme]['border']};
                border-radius:5px;
                height:14px;
            }}
            QProgressBar::chunk {{
                background:{TH[self.theme]['progress_en']};
                border-radius:5px;
            }}
        """)
        prog.show()
        QApplication.processEvents()

        world = VoxelWorld(seed=seed, size=size)

        prog.close()

        self._renderer.world = world
        self._renderer.cam = Camera()
        # place camera above ground
        cx0, cz0 = 0, 0
        for ty in range(14, -1, -1):
            if world.get(cx0, ty, cz0):
                self._renderer.cam.y = ty + 2.0
                break
        self._renderer.cam.x = 0.0
        self._renderer.cam.z = 0.0
        self._renderer.health = 100
        self._renderer.energy = 100
        self._renderer.score = 0
        self._renderer.day_t = 0.3
        self._renderer.paused = False
        self._renderer.inv_open = False
        self._renderer.theme = self.theme
        self._renderer.lang = self.lang
        self._renderer._particles.clear()

        self._show_game()

    # ── theme / lang ──
    def _change_theme(self, t):
        self.theme = t
        self._apply_theme()
        self._menu.theme = t
        self._menu.refresh()
        self._settings_pg.theme = t
        self._settings_pg.refresh()
        self._renderer.theme = t

    def _change_lang(self, l):
        self.lang = l
        self.setWindowTitle(TR[l]["title"])
        self._menu.lang = l
        self._menu.refresh()
        self._settings_pg.lang = l
        self._settings_pg.refresh()
        self._renderer.lang = l

    def _apply_theme(self):
        tc = TH[self.theme]
        self.setStyleSheet(f"""
            QMainWindow {{
                background:{tc['bg']};
            }}
            QStackedWidget {{
                background:{tc['bg']};
            }}
        """)

    # ── resize ──
    def resizeEvent(self, event):
        super().resizeEvent(event)

    # ── close ──
    def closeEvent(self, event):
        tc = TH[self.theme]
        msg = QMessageBox(self)
        msg.setWindowTitle(TR[self.lang].get("exit", "Exit"))
        msg.setText(TR[self.lang].get("exit", "Exit") + "?")
        msg.setStandardButtons(
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        msg.setDefaultButton(QMessageBox.StandardButton.No)
        msg.setStyleSheet(f"""
            QMessageBox {{
                background:{tc['card']};
                color:{tc['text']};
            }}
            QLabel {{color:{tc['text']};}}
            QPushButton {{
                background:{tc['btn']};
                color:{tc['btn_text']};
                border:1.5px solid {tc['accent']};
                border-radius:7px;
                padding:6px 18px;
                font-size:13px;
                font-weight:bold;
                min-width:70px;
            }}
            QPushButton:hover {{background:{tc['btn_hover']};color:#fff;}}
        """)
        if msg.exec() == QMessageBox.StandardButton.Yes:
            event.accept()
        else:
            event.ignore()

    def _confirm_exit(self):
        self.close()


# ─────────────────────────── ENTRY POINT ───────────────────────────
def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Voxel World Exploration")
    app.setStyle("Fusion")

    # High-DPI
    try:
        app.setAttribute(Qt.ApplicationAttribute.AA_UseHighDpiPixmaps)
    except AttributeError:
        pass

    window = VoxelApp()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
