import json
import os
import random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.popup import Popup
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle, Ellipse, RoundedRectangle
from kivy.clock import Clock
from kivy.core.window import Window

Window.clearcolor = (0.125, 0.788, 0.592, 1)

SAVE_FILE = "turtle_race_save.json"

ADMOB_APP_ID = "ca-app-pub-3940256099942544~3347511713"
ADMOB_REWARDED_ID = "ca-app-pub-3940256099942544/5224354917"

TURTLE_NAMES = [
    "Starter Red", "Forest Gold", "Ocean Cyan", "Sun Fire", "Berry Pink",
    "Mint Frost", "Coral Neon", "Sky Cobalt", "Amber Blaze", "Royal Plum",
    "Jade Dragon", "Electric Blue", "Blood Ruby", "Golden Leaf", "Shadow Neon",
    "Emerald Star", "Sapphire Ice", "Crimson King", "Topaz Sun", "Amethyst Gem",
    "Bronze Armor", "Silver Knight", "Platinum", "Titanium", "Diamond Core",
    "Toxic Viper", "Sky Falcon", "Solar Cheetah", "Deep Shark", "Lava Dragon",
    "Inferno", "Glacier", "Thunder Bolt", "Night Ninja", "Supernova",
    "Cosmic Rose", "Nebula", "Galaxy Swirl", "Star Comet", "Dark Eclipse",
    "Omega Titan", "Fire Phoenix", "Sea Kraken", "Gold Griffin", "Cyber Hydra",
    "Star Emperor", "Supreme Lord", "Mythic Beast", "Golden Inferno", "Cyber Robot"
]

TURTLE_COLORS = [
    (0.9, 0.1, 0.1, 1), (0.17, 0.54, 0.24, 1), (0.1, 0.44, 0.76, 1), (0.99, 0.77, 0.1, 1), (0.9, 0.29, 0.5, 1),
    (0.13, 0.79, 0.59, 1), (1.0, 0.42, 0.42, 1), (0.2, 0.6, 0.94, 1), (0.96, 0.62, 0.0, 1), (0.61, 0.21, 0.71, 1),
    (0.05, 0.65, 0.47, 1), (0.09, 0.39, 0.67, 1), (0.79, 0.16, 0.16, 1), (0.9, 0.47, 0.0, 1), (0.13, 0.15, 0.16, 1),
    (0.18, 0.62, 0.27, 1), (0.11, 0.49, 0.84, 1), (0.88, 0.19, 0.19, 1), (0.94, 0.55, 0.0, 1), (0.47, 0.31, 0.95, 1),
    (0.65, 0.39, 0.13, 1), (0.68, 0.71, 0.74, 1), (0.87, 0.89, 0.9, 1), (0.29, 0.31, 0.34, 1), (0.45, 0.75, 0.99, 1),
    (0.22, 0.7, 0.3, 1), (0.36, 0.49, 0.98, 1), (0.99, 0.49, 0.08, 1), (0.06, 0.6, 0.68, 1), (0.85, 0.28, 0.06, 1),
    (1.0, 0.57, 0.17, 1), (0.4, 0.85, 0.91, 1), (1.0, 0.88, 0.4, 1), (0.2, 0.23, 0.25, 1), (1.0, 0.83, 0.23, 1),
    (0.97, 0.51, 0.67, 1), (0.69, 0.59, 0.99, 1), (0.23, 0.36, 0.86, 1), (0.13, 0.72, 0.81, 1), (0.53, 0.18, 0.61, 1),
    (0.37, 0.24, 0.77, 1), (0.94, 0.24, 0.24, 1), (0.04, 0.45, 0.52, 1), (0.84, 0.2, 0.42, 1), (0.17, 0.54, 0.24, 1),
    (0.9, 0.47, 0.0, 1), (0.53, 0.18, 0.61, 1), (0.79, 0.16, 0.16, 1), (1.0, 0.84, 0.0, 1), (0.0, 0.96, 0.83, 1)
]

SHOP_ITEMS = []
for idx in range(50):
    if idx == 0:
        price = 0
        bonus = 0.0
    elif idx == 48:
        price = 800000
        bonus = 18.0
    elif idx == 49:
        price = 1000000
        bonus = 24.0
    else:
        tier = idx // 5
        step = idx % 5
        price = int((tier + 1) * 2500 * (1 + tier * 0.45) + (step * 600 * (tier + 1)))
        price = round(price, -2)
        bonus = round(0.4 + (idx * 0.35), 1)
    SHOP_ITEMS.append({
        "id": idx,
        "name": TURTLE_NAMES[idx],
        "price": price,
        "color": TURTLE_COLORS[idx],
        "bonus": bonus
    })


class RoundButton(Button):
    def __init__(self, bg_color=(0.2, 0.6, 0.94, 1), is_circle=False, **kwargs):
        super().__init__(**kwargs)
        self.background_normal = ""
        self.background_down = ""
        self.background_color = (0, 0, 0, 0)
        self.bg_color = bg_color
        self.is_circle = is_circle
        self.halign = "center"
        self.valign = "middle"
        self.bind(pos=self.update_shape, size=self.update_shape, state=self.update_shape)

    def set_bg_color(self, new_color):
        self.bg_color = new_color
        self.update_shape()

    def update_shape(self, *args):
        self.canvas.before.clear()
        r, g, b, a = self.bg_color
        if self.state == "down":
            r = max(0, r - 0.15)
            g = max(0, g - 0.15)
            b = max(0, b - 0.15)
        with self.canvas.before:
            Color(r, g, b, a)
            if self.is_circle:
                d = min(self.width, self.height)
                cx = self.x + (self.width - d) / 2.0
                cy = self.y + (self.height - d) / 2.0
                Ellipse(pos=(cx, cy), size=(d, d))
            else:
                rad = min(self.height * 0.45, 28)
                RoundedRectangle(pos=self.pos, size=self.size, radius=[rad])


class RaceTrack(Widget):
    def __init__(self, app_ref, **kwargs):
        super().__init__(**kwargs)
        self.app_ref = app_ref
        self.p1_x = 0.05
        self.p2_x = 0.05
        self.p3_x = 0.05
        self.mode = "cpu"
        self.particles = []
        self.tick = 0
        self.bind(pos=self.redraw, size=self.redraw)

    def reset_positions(self, mode):
        self.mode = mode
        self.p1_x = 0.05
        self.p2_x = 0.05
        self.p3_x = 0.05
        self.particles = []
        self.redraw()

    def redraw(self, *args):
        self.canvas.clear()
        with self.canvas:
            Color(1.0, 0.99, 0.85, 1)
            RoundedRectangle(pos=self.pos, size=self.size, radius=[20])

            finish_x = self.x + self.width * 0.88
            Color(0.1, 0.1, 0.1, 1)
            Rectangle(pos=(finish_x, self.y + self.height * 0.15), size=(6, self.height * 0.7))

            eq_id = self.app_ref.equipped_id
            if eq_id in [48, 49]:
                self.tick += 1
                for px, py, col, sz in self.particles:
                    Color(*col)
                    Ellipse(pos=(self.x + self.width * px, self.y + self.height * py), size=(sz, sz))

            eq_color = SHOP_ITEMS[eq_id]["color"]
            if eq_id == 49:
                cyber_cols = [(0, 0.96, 0.83, 1), (0, 0.73, 0.98, 1), (0.95, 0.36, 0.71, 1)]
                eq_color = cyber_cols[self.tick % 3]

            self.draw_turtle(self.p1_x, 0.68, eq_color)
            self.draw_turtle(self.p2_x, 0.45, (0.1, 0.35, 0.9, 1))
            if self.mode == "3p":
                self.draw_turtle(self.p3_x, 0.22, (0.15, 0.65, 0.25, 1))

    def draw_turtle(self, rel_x, rel_y, color):
        cx = self.x + self.width * rel_x
        cy = self.y + self.height * rel_y
        Color(*color)
        Ellipse(pos=(cx, cy), size=(42, 30))
        Ellipse(pos=(cx + 36, cy + 8), size=(16, 14))
        Ellipse(pos=(cx + 6, cy - 6), size=(10, 10))
        Ellipse(pos=(cx + 26, cy - 6), size=(10, 10))
        Ellipse(pos=(cx + 6, cy + 26), size=(10, 10))
        Ellipse(pos=(cx + 26, cy + 26), size=(10, 10))


class TurtleRaceApp(App):
    def build(self):
        self.unlocked_level = 1
        self.current_level = 1
        self.gems = 0
        self.owned_turtles = [0]
        self.equipped_id = 0
        self.beat_level_1000 = False
        self.claimed_milestones = []
        self.game_active = False
        self.game_mode = "cpu"
        self.player_speed = 0.03
        self.cpu_speed = 0.01
        self.last_reward = 0
        self.doubled_reward = False
        self.ad_timer_event = None
        self.ad_seconds_left = 0

        self.load_progress()
        self.root_layout = BoxLayout(orientation="vertical", padding=12, spacing=10)
        self.show_main_menu()
        Clock.schedule_interval(self.game_loop, 0.08)
        return self.root_layout

    def save_progress(self):
        data = {
            "unlocked_level": self.unlocked_level,
            "gems": self.gems,
            "owned_turtles": self.owned_turtles,
            "equipped_id": self.equipped_id,
            "beat_level_1000": self.beat_level_1000,
            "claimed_milestones": self.claimed_milestones
        }
        try:
            with open(SAVE_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f)
        except Exception:
            pass

    def load_progress(self):
        if os.path.exists(SAVE_FILE):
            try:
                with open(SAVE_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.unlocked_level = data.get("unlocked_level", 1)
                    self.gems = data.get("gems", 0)
                    self.owned_turtles = data.get("owned_turtles", [0])
                    self.equipped_id = data.get("equipped_id", 0)
                    self.beat_level_1000 = data.get("beat_level_1000", False)
                    self.claimed_milestones = data.get("claimed_milestones", [])
            except Exception:
                pass

    def play_rewarded_ad(self, on_reward_callback):
        was_active = self.game_active
        self.game_active = False
        self.ad_seconds_left = 5

        box = BoxLayout(orientation="vertical", padding=12, spacing=10)
        info_lbl = Label(
            text=f"Watching Rewarded Ad...\nPlease wait {self.ad_seconds_left}s to claim reward!",
            halign="center",
            bold=True,
            font_size="16sp"
        )
        close_btn = RoundButton(
            text="Please wait...",
            bg_color=(0.5, 0.5, 0.5, 1),
            size_hint_y=0.4,
            disabled=True
        )
        box.add_widget(info_lbl)
        box.add_widget(close_btn)

        popup = Popup(
            title="Sponsor Ad (AdMob)",
            content=box,
            size_hint=(0.85, 0.45),
            auto_dismiss=False
        )

        def finish_ad(instance):
            popup.dismiss()
            if was_active:
                self.game_active = True
            on_reward_callback()

        close_btn.bind(on_release=finish_ad)

        def tick_ad(dt):
            self.ad_seconds_left -= 1
            if self.ad_seconds_left > 0:
                info_lbl.text = f"Watching Rewarded Ad...\nPlease wait {self.ad_seconds_left}s to claim reward!"
            else:
                info_lbl.text = "Ad Completed!\nTap below to claim your reward."
                close_btn.text = "Claim Reward!"
                close_btn.set_bg_color((0.17, 0.54, 0.24, 1))
                close_btn.disabled = False
                return False

        popup.open()
        Clock.schedule_interval(tick_ad, 1.0)

    def watch_free_gems_ad(self, shop_page=None):
        def give_gems():
            self.gems += 200
            self.save_progress()
            if shop_page is not None:
                self.show_shop(shop_page)
            else:
                self.show_main_menu()

        self.play_rewarded_ad(give_gems)

    def get_next_milestone_text(self):
        if self.unlocked_level <= 10 and 10 not in self.claimed_milestones:
            return "Goal: Reach Level 10 = +3,000 Gems!"
        elif self.unlocked_level <= 20 and 20 not in self.claimed_milestones:
            return "Goal: Reach Level 20 = +10,000 Gems!"
        else:
            next_m = ((self.unlocked_level - 1) // 10 + 1) * 10
            if next_m <= 1000:
                bonus = 10000 + ((next_m - 20) * 200)
                return f"Goal: Reach Level {next_m} = +{bonus:,} Gems!"
            return "All Milestones Unlocked!"

    def show_main_menu(self):
        self.game_active = False
        Window.clearcolor = (0.125, 0.788, 0.592, 1)
        self.root_layout.clear_widgets()

        top_bar = BoxLayout(size_hint_y=0.10, spacing=8)
        gem_lbl = Label(text=f"Gems: {self.gems:,}", color=(0.25, 0.15, 0.65, 1), bold=True, font_size="18sp")
        ad_btn = RoundButton(text="+200 Ad", bg_color=(0.61, 0.21, 0.71, 1), bold=True)
        ad_btn.bind(on_release=lambda x: self.watch_free_gems_ad(None))
        shop_btn = RoundButton(text="Shop (50)", bg_color=(0.96, 0.62, 0.0, 1), color=(0, 0, 0, 1), bold=True)
        shop_btn.bind(on_release=lambda x: self.show_shop(0))
        top_bar.add_widget(gem_lbl)
        top_bar.add_widget(ad_btn)
        top_bar.add_widget(shop_btn)
        self.root_layout.add_widget(top_bar)

        self.root_layout.add_widget(Label(text="Select Game Mode", color=(0, 0, 0, 1), bold=True, font_size="22sp", size_hint_y=0.07))

        goal_lbl = Label(
            text=self.get_next_milestone_text(),
            color=(0.25, 0.15, 0.65, 1),
            bold=True,
            font_size="15sp",
            size_hint_y=0.05
        )
        self.root_layout.add_widget(goal_lbl)

        self.root_layout.add_widget(Label(text="Vs Friend:", color=(0, 0, 0, 1), bold=True, font_size="16sp", size_hint_y=0.04))
        friend_box = BoxLayout(size_hint_y=0.17, spacing=12)
        b2p = RoundButton(text="2\nPlayers", bg_color=(1.0, 0.42, 0.42, 1), is_circle=True, bold=True, font_size="16sp")
        b2p.bind(on_release=lambda x: self.start_race("2p"))
        b3p = RoundButton(text="3\nPlayers", bg_color=(1.0, 0.53, 0.53, 1), is_circle=True, bold=True, font_size="16sp")
        b3p.bind(on_release=lambda x: self.start_race("3p"))
        friend_box.add_widget(b2p)
        friend_box.add_widget(b3p)
        self.root_layout.add_widget(friend_box)

        self.root_layout.add_widget(Label(text="Vs CPU:", color=(0, 0, 0, 1), bold=True, font_size="16sp", size_hint_y=0.04))
        cpu_grid = GridLayout(cols=2, size_hint_y=0.33, spacing=10)
        diffs = [
            ("Easy", 0.009, (0.32, 0.81, 0.4, 1)),
            ("Medium", 0.015, (0.99, 0.77, 0.1, 1)),
            ("Hard", 0.023, (1.0, 0.57, 0.17, 1)),
            ("Extreme", 0.032, (0.98, 0.32, 0.32, 1))
        ]
        for name, spd, col in diffs:
            btn = RoundButton(text=name, bg_color=col, is_circle=True, bold=True, font_size="16sp")
            btn.bind(on_release=lambda x, s=spd: self.start_cpu_race(s))
            cpu_grid.add_widget(btn)
        self.root_layout.add_widget(cpu_grid)

        lvl_btn = RoundButton(
            text=f"Levels Mode ({self.unlocked_level}/1000)",
            bg_color=(0.2, 0.6, 0.94, 1),
            is_circle=False,
            bold=True,
            font_size="19sp",
            size_hint_y=0.14
        )
        start_page = ((self.unlocked_level - 1) // 20) * 20 + 1
        lvl_btn.bind(on_release=lambda x: self.show_levels_map(start_page))
        self.root_layout.add_widget(lvl_btn)

    def show_shop(self, page=0):
        self.game_active = False
        Window.clearcolor = (0.91, 0.93, 0.94, 1)
        self.root_layout.clear_widgets()

        top = BoxLayout(size_hint_y=0.11, spacing=6)
        back = RoundButton(text="Back", bg_color=(0.53, 0.56, 0.59, 1), size_hint_x=0.25, bold=True)
        back.bind(on_release=lambda x: self.show_main_menu())
        title = Label(text=f"Shop {page+1}/10 | Gems: {self.gems:,}", color=(0.44, 0.28, 0.91, 1), bold=True)
        ad_b = RoundButton(text="+200 Ad", bg_color=(0.61, 0.21, 0.71, 1), size_hint_x=0.3, bold=True)
        ad_b.bind(on_release=lambda x: self.watch_free_gems_ad(page))
        top.add_widget(back)
        top.add_widget(title)
        top.add_widget(ad_b)
        self.root_layout.add_widget(top)

        items_box = BoxLayout(orientation="vertical", size_hint_y=0.77, spacing=8)
        start_idx = page * 5
        for i in range(5):
            item = SHOP_ITEMS[start_idx + i]
            tid = item["id"]
            row = BoxLayout(spacing=8)

            tag = "[FIRE] " if tid == 48 else ("[ROBOT] " if tid == 49 else f"#{tid+1} ")
            lbl = Label(text=f"{tag}{item['name']} (+{item['bonus']})", color=(0, 0, 0, 1), bold=True)
            row.add_widget(lbl)

            if self.equipped_id == tid:
                b = RoundButton(text="Equipped", bg_color=(0.17, 0.54, 0.24, 1), size_hint_x=0.45, bold=True)
            elif tid in self.owned_turtles:
                b = RoundButton(text="Equip", bg_color=(0.2, 0.6, 0.94, 1), size_hint_x=0.45, bold=True)
                b.bind(on_release=lambda x, idx=tid, p=page: self.equip_turtle(idx, p))
            elif tid == 49 and not self.beat_level_1000:
                b = RoundButton(text="Beat Lvl 1000", bg_color=(0.29, 0.31, 0.34, 1), size_hint_x=0.45, bold=True)
            else:
                can_buy = self.gems >= item["price"]
                col = (0.61, 0.21, 0.71, 1) if can_buy else (0.68, 0.71, 0.74, 1)
                b = RoundButton(text=f"{item['price']:,}", bg_color=col, size_hint_x=0.45, bold=True)
                b.bind(on_release=lambda x, it=item, p=page: self.buy_turtle(it, p))
            row.add_widget(b)
            items_box.add_widget(row)
        self.root_layout.add_widget(items_box)

        nav = BoxLayout(size_hint_y=0.12, spacing=10)
        if page > 0:
            prev_b = RoundButton(text="<< Prev", bg_color=(0.11, 0.49, 0.84, 1), bold=True)
            prev_b.bind(on_release=lambda x: self.show_shop(page - 1))
            nav.add_widget(prev_b)
        if page < 9:
            next_b = RoundButton(text="Next >>", bg_color=(0.11, 0.49, 0.84, 1), bold=True)
            next_b.bind(on_release=lambda x: self.show_shop(page + 1))
            nav.add_widget(next_b)
        self.root_layout.add_widget(nav)

    def buy_turtle(self, item, page):
        if item["id"] == 49 and not self.beat_level_1000:
            return
        if self.gems >= item["price"]:
            self.gems -= item["price"]
            self.owned_turtles.append(item["id"])
            self.equipped_id = item["id"]
            self.save_progress()
            self.show_shop(page)

    def equip_turtle(self, tid, page):
        self.equipped_id = tid
        self.save_progress()
        self.show_shop(page)

    def show_levels_map(self, page_start=1):
        self.game_active = False
        Window.clearcolor = (0.91, 0.93, 0.94, 1)
        self.root_layout.clear_widgets()

        top = BoxLayout(size_hint_y=0.10, spacing=8)
        back = RoundButton(text="Back", bg_color=(0.53, 0.56, 0.59, 1), size_hint_x=0.3, bold=True)
        back.bind(on_release=lambda x: self.show_main_menu())
        title = Label(text=f"Levels {page_start} - {min(1000, page_start + 19)}", color=(0, 0, 0, 1), bold=True)
        top.add_widget(back)
        top.add_widget(title)
        self.root_layout.add_widget(top)

        hint_bar = Label(
            text="Lvl 10 = 3,000 Gems | Lvl 20 = 10,000 Gems",
            color=(0.44, 0.28, 0.91, 1),
            bold=True,
            font_size="14sp",
            size_hint_y=0.06
        )
        self.root_layout.add_widget(hint_bar)

        grid = GridLayout(cols=4, size_hint_y=0.72, spacing=8)
        for i in range(20):
            lvl = page_start + i
            if lvl > 1000:
                break
            if lvl == 1000:
                txt = "1000\nBOSS" if lvl <= self.unlocked_level else "LOCK\n1000"
                b = RoundButton(text=txt, bg_color=(1.0, 0.84, 0.0, 1), is_circle=True, color=(0, 0, 0, 1), bold=True)
                if lvl <= self.unlocked_level:
                    b.bind(on_release=lambda x, l=lvl: self.start_campaign_level(l))
            elif lvl < self.unlocked_level:
                b = RoundButton(text=f"{lvl}\nOK", bg_color=(0.25, 0.75, 0.34, 1), is_circle=True, bold=True)
                b.bind(on_release=lambda x, l=lvl: self.start_campaign_level(l))
            elif lvl == self.unlocked_level:
                if lvl == 10:
                    lbl_t = "10\n+3,000"
                    col = (0.61, 0.21, 0.71, 1)
                elif lvl == 20:
                    lbl_t = "20\n+10,000"
                    col = (0.61, 0.21, 0.71, 1)
                elif lvl % 100 == 0:
                    lbl_t = f"BOSS\n{lvl}"
                    col = (0.99, 0.49, 0.08, 1)
                else:
                    lbl_t = f"{lvl}"
                    col = (0.17, 0.54, 0.24, 1)
                b = RoundButton(text=lbl_t, bg_color=col, is_circle=True, bold=True)
                b.bind(on_release=lambda x, l=lvl: self.start_campaign_level(l))
            else:
                if lvl == 10:
                    lock_t = "10\n(3,000)"
                elif lvl == 20:
                    lock_t = "20\n(10,000)"
                else:
                    lock_t = f"L-{lvl}"
                b = RoundButton(text=lock_t, bg_color=(0.68, 0.71, 0.74, 1), is_circle=True, font_size="13sp")
            grid.add_widget(b)
        self.root_layout.add_widget(grid)

        nav = BoxLayout(size_hint_y=0.12, spacing=6)
        if page_start > 100:
            b100m = RoundButton(text="-100", bg_color=(0.11, 0.49, 0.84, 1), bold=True)
            b100m.bind(on_release=lambda x: self.show_levels_map(max(1, page_start - 100)))
            nav.add_widget(b100m)
        if page_start > 1:
            b20m = RoundButton(text="-20", bg_color=(0.2, 0.6, 0.94, 1), bold=True)
            b20m.bind(on_release=lambda x: self.show_levels_map(max(1, page_start - 20)))
            nav.add_widget(b20m)
        if page_start + 20 <= 1000:
            b20p = RoundButton(text="+20", bg_color=(0.2, 0.6, 0.94, 1), bold=True)
            b20p.bind(on_release=lambda x: self.show_levels_map(page_start + 20))
            nav.add_widget(b20p)
        if page_start + 100 <= 1000:
            b100p = RoundButton(text="+100", bg_color=(0.11, 0.49, 0.84, 1), bold=True)
            b100p.bind(on_release=lambda x: self.show_levels_map(page_start + 100))
            nav.add_widget(b100p)
        self.root_layout.add_widget(nav)

    def start_cpu_race(self, speed):
        self.cpu_speed = speed
        self.start_race("cpu")

    def start_campaign_level(self, lvl):
        self.current_level = lvl
        if lvl % 100 == 0:
            self.cpu_speed = 0.036 + (lvl * 0.00002)
        elif lvl <= 10:
            self.cpu_speed = 0.012 + (lvl * 0.001)
        elif lvl <= 100:
            self.cpu_speed = 0.019 + ((lvl - 10) * 0.00015)
        else:
            self.cpu_speed = 0.018 + (lvl % 100) * 0.00018
        self.start_race("campaign")

    def start_race(self, mode):
        self.game_mode = mode
        self.game_active = True
        self.doubled_reward = False
        bonus = SHOP_ITEMS[self.equipped_id]["bonus"]
        self.player_speed = 0.032 + (bonus * 0.0018)

        self.root_layout.clear_widgets()
        top = BoxLayout(size_hint_y=0.11, spacing=8)
        menu_b = RoundButton(text="Menu", bg_color=(0.53, 0.56, 0.59, 1), size_hint_x=0.3, bold=True)
        menu_b.bind(on_release=lambda x: self.show_main_menu())
        title_txt = f"Level {self.current_level}" if mode == "campaign" else f"Mode: {mode.upper()}"
        if mode == "campaign":
            if self.current_level == 10:
                title_txt = "Level 10 (+3,000 Gems!)"
            elif self.current_level == 20:
                title_txt = "Level 20 (+10,000 Gems!)"
            elif self.current_level % 100 == 0:
                title_txt = f"BOSS LEVEL {self.current_level}"
        self.status_lbl = Label(text=title_txt, color=(0, 0, 0, 1), bold=True, font_size="17sp")
        top.add_widget(menu_b)
        top.add_widget(self.status_lbl)
        self.root_layout.add_widget(top)

        self.track = RaceTrack(self, size_hint_y=0.62)
        self.track.reset_positions(mode)
        self.root_layout.add_widget(self.track)

        self.controls_box = BoxLayout(size_hint_y=0.27, spacing=12)
        if mode == "2p":
            b1 = RoundButton(text="TAP\nP1", bg_color=(0.9, 0.1, 0.1, 1), is_circle=True, bold=True, font_size="20sp")
            b1.bind(on_press=lambda x: self.move_p1())
            b2 = RoundButton(text="TAP\nP2", bg_color=(0.1, 0.35, 0.9, 1), is_circle=True, bold=True, font_size="20sp")
            b2.bind(on_press=lambda x: self.move_p2())
            self.controls_box.add_widget(b1)
            self.controls_box.add_widget(b2)
        elif mode == "3p":
            b1 = RoundButton(text="P1", bg_color=(0.9, 0.1, 0.1, 1), is_circle=True, bold=True, font_size="20sp")
            b1.bind(on_press=lambda x: self.move_p1())
            b2 = RoundButton(text="P2", bg_color=(0.1, 0.35, 0.9, 1), is_circle=True, bold=True, font_size="20sp")
            b2.bind(on_press=lambda x: self.move_p2())
            b3 = RoundButton(text="P3", bg_color=(0.15, 0.65, 0.25, 1), is_circle=True, bold=True, font_size="20sp")
            b3.bind(on_press=lambda x: self.move_p3())
            self.controls_box.add_widget(b1)
            self.controls_box.add_widget(b2)
            self.controls_box.add_widget(b3)
        elif mode == "cpu":
            b1 = RoundButton(text="TAP!", bg_color=(0.17, 0.54, 0.24, 1), is_circle=True, bold=True, font_size="24sp")
            b1.bind(on_press=lambda x: self.move_p1())
            self.controls_box.add_widget(b1)
        elif mode == "campaign":
            b1 = RoundButton(text="TAP!", bg_color=(0.17, 0.54, 0.24, 1), is_circle=True, bold=True, font_size="24sp")
            b1.bind(on_press=lambda x: self.move_p1())
            boost_b = RoundButton(text="Rocket\n(Ad)", bg_color=(0.97, 0.4, 0.03, 1), is_circle=True, bold=True, font_size="16sp")
            boost_b.bind(on_release=lambda x: self.rocket_boost_ad())
            self.controls_box.add_widget(b1)
            self.controls_box.add_widget(boost_b)
        self.root_layout.add_widget(self.controls_box)

    def rocket_boost_ad(self):
        if self.game_active and self.game_mode == "campaign":
            def apply_boost():
                self.player_speed += 0.025
                self.track.p1_x += 0.18
                self.track.redraw()
                self.check_winner()

            self.play_rewarded_ad(apply_boost)

    def move_p1(self):
        if self.game_active:
            self.track.p1_x += self.player_speed
            self.track.redraw()
            self.check_winner()

    def move_p2(self):
        if self.game_active and self.game_mode in ["2p", "3p"]:
            self.track.p2_x += 0.032
            self.track.redraw()
            self.check_winner()

    def move_p3(self):
        if self.game_active and self.game_mode == "3p":
            self.track.p3_x += 0.032
            self.track.redraw()
            self.check_winner()

    def claim_double_gems(self):
        if not self.doubled_reward and self.last_reward > 0:
            def apply_double():
                self.doubled_reward = True
                self.gems += self.last_reward
                self.save_progress()
                self.status_lbl.text = f"DOUBLED! +{self.last_reward * 2:,} Gems!"

            self.play_rewarded_ad(apply_double)

    def check_winner(self):
        winner = None
        if self.track.p1_x >= 0.85:
            winner = SHOP_ITEMS[self.equipped_id]["name"]
        elif self.track.p2_x >= 0.85:
            winner = "CPU" if self.game_mode in ["cpu", "campaign"] else "Player 2"
        elif self.game_mode == "3p" and self.track.p3_x >= 0.85:
            winner = "Player 3"

        if winner:
            self.game_active = False
            reward = 0
            milestone_bonus = 0
            p1_won = (self.track.p1_x >= 0.85)

            if p1_won:
                if self.game_mode == "campaign":
                    if self.current_level == 1000:
                        self.beat_level_1000 = True
                        reward = 150000
                    elif self.current_level % 100 == 0:
                        reward = 5000 + (self.current_level * 10)
                    else:
                        reward = 50 + (self.current_level // 2)

                    if self.current_level % 10 == 0 and self.current_level not in self.claimed_milestones:
                        self.claimed_milestones.append(self.current_level)
                        if self.current_level == 10:
                            milestone_bonus = 3000
                        elif self.current_level == 20:
                            milestone_bonus = 10000
                        else:
                            milestone_bonus = 10000 + ((self.current_level - 20) * 200)

                    if self.current_level == self.unlocked_level and self.unlocked_level < 1000:
                        self.unlocked_level += 1
                elif self.game_mode == "cpu":
                    reward = int(self.cpu_speed * 3000)

                self.gems += (reward + milestone_bonus)
                self.save_progress()

            self.last_reward = reward + milestone_bonus
            msg = f"{winner} Wins! (+{self.last_reward:,} Gems)" if self.last_reward > 0 else f"{winner} Wins!"
            self.status_lbl.text = msg

            self.controls_box.clear_widgets()
            if self.game_mode == "campaign" and p1_won:
                dbl_b = RoundButton(text="x2 Gems\n(Ad)", bg_color=(0.61, 0.21, 0.71, 1), is_circle=True, bold=True)
                dbl_b.bind(on_release=lambda x: self.claim_double_gems())
                self.controls_box.add_widget(dbl_b)

                if self.current_level < 1000:
                    nxt_b = RoundButton(text="Next\nLevel", bg_color=(0.17, 0.54, 0.24, 1), is_circle=True, bold=True)
                    nxt_b.bind(on_release=lambda x: self.start_campaign_level(self.current_level + 1))
                    self.controls_box.add_widget(nxt_b)
                else:
                    win_b = RoundButton(text="Victory\nMap", bg_color=(1.0, 0.84, 0.0, 1), is_circle=True, color=(0, 0, 0, 1), bold=True)
                    win_b.bind(on_release=lambda x: self.show_levels_map(981))
                    self.controls_box.add_widget(win_b)
            else:
                again = RoundButton(text="Play\nAgain", bg_color=(0.25, 0.75, 0.34, 1), is_circle=True, bold=True)
                again.bind(on_release=lambda x: self.start_campaign_level(self.current_level) if self.game_mode == "campaign" else self.start_race(self.game_mode))
                self.controls_box.add_widget(again)

    def game_loop(self, dt):
        if self.game_active:
            if self.game_mode in ["cpu", "campaign"]:
                self.track.p2_x += self.cpu_speed
                self.check_winner()

            if self.equipped_id == 48:
                self.track.particles = [
                    (self.track.p1_x - random.uniform(0.01, 0.06), 0.68 + random.uniform(-0.02, 0.05),
                     random.choice([(1, 0.57, 0.17, 1), (0.98, 0.32, 0.32, 1), (1, 0.84, 0, 1)]), random.randint(8, 16))
                    for _ in range(6)
                ]
            elif self.equipped_id == 49:
                self.track.particles = [
                    (self.track.p1_x - (0.02 + k * 0.015), 0.70, (0, 0.96, 0.83, 1), 10)
                    for k in range(4)
                ]
            self.track.redraw()


if __name__ == "__main__":
    TurtleRaceApp().run()
