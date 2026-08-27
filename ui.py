import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime

from weather import get_weather


# ------------------------------------------------------------
# SkyCast V1 - Professional UI
# ------------------------------------------------------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# ---------- Theme ----------
BG = "#07111F"
NAV_BG = "#0B1728"
CARD = "#102238"
CARD_2 = "#132B45"
BORDER = "#1D3A57"
PRIMARY = "#38BDF8"
PRIMARY_DARK = "#0284C7"
TEXT = "#F8FAFC"
MUTED = "#94A3B8"
SUCCESS = "#34D399"
WARNING = "#FBBF24"


class WeatherApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("SkyCast")
        self.geometry("1120x760")
        self.minsize(900, 650)
        self.configure(fg_color=BG)

        self.current_city = "—"

        self.create_ui()

    # --------------------------------------------------------
    # Main UI
    # --------------------------------------------------------
    def create_ui(self):
        self.create_navbar()

        self.content = ctk.CTkScrollableFrame(
            self,
            fg_color=BG,
            corner_radius=0,
            scrollbar_button_color=BORDER,
            scrollbar_button_hover_color=PRIMARY_DARK,
        )
        self.content.pack(fill="both", expand=True, padx=0, pady=0)

        self.create_search_section()
        self.create_hero_weather()
        self.create_details_section()
        self.create_footer()

    # --------------------------------------------------------
    # Navbar
    # --------------------------------------------------------
    def create_navbar(self):
        navbar = ctk.CTkFrame(
            self,
            height=72,
            fg_color=NAV_BG,
            corner_radius=0,
            border_width=1,
            border_color=BORDER,
        )
        navbar.pack(fill="x", side="top")
        navbar.pack_propagate(False)

        # Logo
        logo_frame = ctk.CTkFrame(navbar, fg_color="transparent")
        logo_frame.pack(side="left", padx=(24, 10))

        ctk.CTkLabel(
            logo_frame,
            text="☀",
            font=("Segoe UI Emoji", 28),
            text_color="#FBBF24",
        ).pack(side="left", padx=(0, 8))

        logo_text = ctk.CTkFrame(logo_frame, fg_color="transparent")
        logo_text.pack(side="left")

        ctk.CTkLabel(
            logo_text,
            text="SkyCast",
            font=("Segoe UI", 21, "bold"),
            text_color=TEXT,
        ).pack(anchor="w")

        ctk.CTkLabel(
            logo_text,
            text="WEATHER",
            font=("Segoe UI", 8, "bold"),
            text_color=PRIMARY,
        ).pack(anchor="w")

        # Navigation
        nav = ctk.CTkFrame(navbar, fg_color="transparent")
        nav.pack(side="left", padx=25)

        self.nav_buttons = {}

        for name, icon in [
            ("Home", "⌂"),
            ("Weather", "☁"),
            ("Forecast", "▥"),
            ("Settings", "⚙"),
        ]:
            btn = ctk.CTkButton(
                nav,
                text=f"{icon}  {name}",
                width=105,
                height=38,
                fg_color="transparent",
                hover_color="#163451",
                text_color=TEXT if name == "Home" else MUTED,
                font=("Segoe UI", 13, "bold"),
                corner_radius=10,
                command=lambda n=name: self.nav_click(n),
            )
            btn.pack(side="left", padx=3)
            self.nav_buttons[name] = btn

        # Status on right
        status = ctk.CTkFrame(navbar, fg_color="transparent")
        status.pack(side="right", padx=24)

        ctk.CTkLabel(
            status,
            text="●",
            font=("Segoe UI", 13),
            text_color=SUCCESS,
        ).pack(side="left", padx=(0, 5))

        ctk.CTkLabel(
            status,
            text="LIVE",
            font=("Segoe UI", 10, "bold"),
            text_color=MUTED,
        ).pack(side="left")

    def nav_click(self, name):
        for nav_name, btn in self.nav_buttons.items():
            btn.configure(
                text_color=TEXT if nav_name == name else MUTED,
                fg_color="#163451" if nav_name == name else "transparent",
            )

        if name in ("Home", "Weather"):
            self.content._parent_canvas.yview_moveto(0)
        elif name == "Forecast":
            self.content._parent_canvas.yview_moveto(0.65)
        elif name == "Settings":
            messagebox.showinfo(
                "SkyCast Settings",
                "SkyCast is currently using Dark Mode.\n\n"
                "More settings will be added in a future update.",
            )

    # --------------------------------------------------------
    # Search
    # --------------------------------------------------------
    def create_search_section(self):
        wrapper = ctk.CTkFrame(self.content, fg_color="transparent")
        wrapper.pack(fill="x", padx=34, pady=(30, 16))

        ctk.CTkLabel(
            wrapper,
            text="Weather Dashboard",
            font=("Segoe UI", 28, "bold"),
            text_color=TEXT,
        ).pack(anchor="w")

        ctk.CTkLabel(
            wrapper,
            text="Search any city to get the latest weather conditions.",
            font=("Segoe UI", 13),
            text_color=MUTED,
        ).pack(anchor="w", pady=(3, 18))

        search_card = ctk.CTkFrame(
            wrapper,
            fg_color=CARD,
            corner_radius=16,
            border_width=1,
            border_color=BORDER,
            height=64,
        )
        search_card.pack(fill="x")
        search_card.pack_propagate(False)

        ctk.CTkLabel(
            search_card,
            text="⌕",
            font=("Segoe UI", 25),
            text_color=PRIMARY,
        ).pack(side="left", padx=(18, 8))

        self.city_entry = ctk.CTkEntry(
            search_card,
            placeholder_text="Enter city name...",
            height=42,
            fg_color="#0B192A",
            border_color="#1E3A56",
            text_color=TEXT,
            placeholder_text_color="#64748B",
            font=("Segoe UI", 14),
        )
        self.city_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.city_entry.bind("<Return>", lambda event: self.search_weather())

        self.search_btn = ctk.CTkButton(
            search_card,
            text="Search  →",
            width=125,
            height=42,
            corner_radius=10,
            fg_color=PRIMARY_DARK,
            hover_color=PRIMARY,
            text_color="white",
            font=("Segoe UI", 13, "bold"),
            command=self.search_weather,
        )
        self.search_btn.pack(side="right", padx=(0, 12))

    # --------------------------------------------------------
    # Main Weather Card
    # --------------------------------------------------------
    def create_hero_weather(self):
        hero = ctk.CTkFrame(
            self.content,
            fg_color=CARD,
            corner_radius=22,
            border_width=1,
            border_color=BORDER,
        )
        hero.pack(fill="x", padx=34, pady=10)

        left = ctk.CTkFrame(hero, fg_color="transparent")
        left.pack(side="left", fill="both", expand=True, padx=30, pady=28)

        ctk.CTkLabel(
            left,
            text="CURRENT WEATHER",
            font=("Segoe UI", 10, "bold"),
            text_color=PRIMARY,
        ).pack(anchor="w")

        self.city_label = ctk.CTkLabel(
            left,
            text="Search for a city",
            font=("Segoe UI", 25, "bold"),
            text_color=TEXT,
        )
        self.city_label.pack(anchor="w", pady=(5, 0))

        self.updated_label = ctk.CTkLabel(
            left,
            text="Updated: —",
            font=("Segoe UI", 11),
            text_color=MUTED,
        )
        self.updated_label.pack(anchor="w", pady=(2, 22))

        temp_row = ctk.CTkFrame(left, fg_color="transparent")
        temp_row.pack(anchor="w")

        self.icon = ctk.CTkLabel(
            temp_row,
            text="🌤️",
            font=("Segoe UI Emoji", 70),
        )
        self.icon.pack(side="left", padx=(0, 18))

        temp_info = ctk.CTkFrame(temp_row, fg_color="transparent")
        temp_info.pack(side="left")

        self.temp = ctk.CTkLabel(
            temp_info,
            text="--°C",
            font=("Segoe UI", 55, "bold"),
            text_color=TEXT,
        )
        self.temp.pack(anchor="w")

        self.condition = ctk.CTkLabel(
            temp_info,
            text="Waiting for weather data",
            font=("Segoe UI", 16),
            text_color=MUTED,
        )
        self.condition.pack(anchor="w")

        self.feels_like = ctk.CTkLabel(
            temp_info,
            text="Feels like --°C",
            font=("Segoe UI", 12),
            text_color=MUTED,
        )
        self.feels_like.pack(anchor="w", pady=(4, 0))

        # Right side visual
        right = ctk.CTkFrame(
            hero,
            width=245,
            fg_color=CARD_2,
            corner_radius=18,
        )
        right.pack(side="right", fill="y", padx=24, pady=24)
        right.pack_propagate(False)

        ctk.CTkLabel(
            right,
            text="TODAY",
            font=("Segoe UI", 10, "bold"),
            text_color=PRIMARY,
        ).pack(pady=(24, 3))

        ctk.CTkLabel(
            right,
            text="☀  ☁  ☂",
            font=("Segoe UI Emoji", 27),
            text_color=TEXT,
        ).pack(pady=6)

        self.day_condition = ctk.CTkLabel(
            right,
            text="—",
            font=("Segoe UI", 17, "bold"),
            text_color=TEXT,
        )
        self.day_condition.pack()

        ctk.CTkLabel(
            right,
            text="Live conditions",
            font=("Segoe UI", 11),
            text_color=MUTED,
        ).pack(pady=(2, 18))

        self.location_badge = ctk.CTkLabel(
            right,
            text="📍 —",
            font=("Segoe UI", 11),
            text_color=MUTED,
        )
        self.location_badge.pack()

    # --------------------------------------------------------
    # Weather Details
    # --------------------------------------------------------
    def create_details_section(self):
        section = ctk.CTkFrame(self.content, fg_color="transparent")
        section.pack(fill="x", padx=34, pady=(12, 10))

        ctk.CTkLabel(
            section,
            text="Weather Details",
            font=("Segoe UI", 21, "bold"),
            text_color=TEXT,
        ).pack(anchor="w", pady=(0, 12))

        grid = ctk.CTkFrame(section, fg_color="transparent")
        grid.pack(fill="x")

        self.detail_cards = {}

        details = [
            ("humidity", "💧", "Humidity", "--%", PRIMARY),
            ("wind", "🌬️", "Wind Speed", "-- m/s", "#60A5FA"),
            ("pressure", "◉", "Pressure", "---- hPa", "#A78BFA"),
            ("visibility", "◌", "Visibility", "-- km", "#34D399"),
            ("sunrise", "🌅", "Sunrise", "--", "#FBBF24"),
            ("sunset", "🌇", "Sunset", "--", "#FB7185"),
        ]

        for index, (key, icon, title, value, accent) in enumerate(details):
            card = ctk.CTkFrame(
                grid,
                fg_color=CARD,
                corner_radius=15,
                border_width=1,
                border_color=BORDER,
            )
            card.grid(
                row=index // 3,
                column=index % 3,
                sticky="nsew",
                padx=5,
                pady=5,
            )

            grid.grid_columnconfigure(index % 3, weight=1)

            icon_label = ctk.CTkLabel(
                card,
                text=icon,
                font=("Segoe UI Emoji", 25),
                text_color=accent,
            )
            icon_label.pack(anchor="w", padx=16, pady=(15, 5))

            ctk.CTkLabel(
                card,
                text=title,
                font=("Segoe UI", 11),
                text_color=MUTED,
            ).pack(anchor="w", padx=16)

            value_label = ctk.CTkLabel(
                card,
                text=value,
                font=("Segoe UI", 17, "bold"),
                text_color=TEXT,
            )
            value_label.pack(anchor="w", padx=16, pady=(2, 15))

            self.detail_cards[key] = value_label

    # --------------------------------------------------------
    # Footer
    # --------------------------------------------------------
    def create_footer(self):
        footer = ctk.CTkFrame(self.content, fg_color="transparent")
        footer.pack(fill="x", padx=34, pady=(20, 30))

        ctk.CTkLabel(
            footer,
            text="SkyCast",
            font=("Segoe UI", 14, "bold"),
            text_color=TEXT,
        ).pack(side="left")

        ctk.CTkLabel(
            footer,
            text="  •  Your weather, simplified.",
            font=("Segoe UI", 11),
            text_color=MUTED,
        ).pack(side="left")

        ctk.CTkLabel(
            footer,
            text="SkyCast V1",
            font=("Segoe UI", 10),
            text_color=MUTED,
        ).pack(side="right")

    # --------------------------------------------------------
    # Search / Weather Logic
    # --------------------------------------------------------
    def search_weather(self):
        city = self.city_entry.get().strip()

        if not city:
            messagebox.showwarning(
                "SkyCast",
                "Please enter a city name.",
            )
            return

        self.search_btn.configure(
            state="disabled",
            text="Loading...",
        )
        self.update_idletasks()

        try:
            data = get_weather(city)
        except Exception as error:
            self.search_btn.configure(
                state="normal",
                text="Search  →",
            )
            messagebox.showerror(
                "SkyCast Error",
                f"Unable to retrieve weather data.\n\n{error}",
            )
            return

        self.search_btn.configure(
            state="normal",
            text="Search  →",
        )

        if not data:
            messagebox.showerror(
                "SkyCast",
                "City not found or weather data is unavailable.",
            )
            return

        self.update_weather(data, city)

    def update_weather(self, data, city):
        self.current_city = city

        description = str(data.get("description", "Unknown")).strip()
        description_lower = description.lower()

        icon = self.get_weather_icon(description_lower)

        self.city_label.configure(text=city.title())
        self.location_badge.configure(text=f"📍 {city.title()}")
        self.temp.configure(text=f"{data.get('temp', '--')}°C")
        self.condition.configure(text=description.title())
        self.feels_like.configure(
            text=f"Feels like {data.get('feels', '--')}°C"
        )
        self.icon.configure(text=icon)
        self.day_condition.configure(text=description.title())

        self.updated_label.configure(
            text="Updated: " + datetime.now().strftime("%I:%M %p")
        )

        self.detail_cards["humidity"].configure(
            text=f"{data.get('humidity', '--')}%"
        )
        self.detail_cards["wind"].configure(
            text=f"{data.get('wind', '--')} m/s"
        )
        self.detail_cards["pressure"].configure(
            text=f"{data.get('pressure', '----')} hPa"
        )
        self.detail_cards["visibility"].configure(
            text=f"{data.get('visibility', '--')} km"
        )
        self.detail_cards["sunrise"].configure(
            text=str(data.get("sunrise", "--"))
        )
        self.detail_cards["sunset"].configure(
            text=str(data.get("sunset", "--"))
        )

    @staticmethod
    def get_weather_icon(description):
        if "thunder" in description or "storm" in description:
            return "⛈️"
        if "snow" in description or "sleet" in description:
            return "❄️"
        if "rain" in description or "drizzle" in description:
            return "🌧️"
        if "fog" in description or "mist" in description or "haze" in description:
            return "🌫️"
        if "cloud" in description:
            if "few" in description or "partly" in description:
                return "🌤️"
            return "☁️"
        if "clear" in description or "sun" in description:
            return "☀️"
        return "🌤️"


if __name__ == "__main__":
    app = WeatherApp()
    app.mainloop()
