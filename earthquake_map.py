import json
import urllib.request
import customtkinter as ctk
import webbrowser
import os

from plotly import offline

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

URLS = {
    ("day", "1.0"):   "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/1.0_day.geojson",
    ("day", "2.5"):   "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/2.5_day.geojson",
    ("day", "4.5"):   "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_day.geojson",
    ("week", "1.0"):  "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/1.0_week.geojson",
    ("week", "2.5"):  "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/2.5_week.geojson",
    ("week", "4.5"):  "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_week.geojson",
    ("month", "1.0"): "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/1.0_month.geojson",
    ("month", "2.5"): "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/2.5_month.geojson",
    ("month", "4.5"): "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_month.geojson",
}

class EarthquakeApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Earthquake Map")
        self.geometry("440x440")
        self.resizable(False, False)

        self.period = "month"
        self.magnitude = "1.0"

        self.period_buttons = {}
        self.mag_buttons = {}

        self._build_ui()
        self._select_period("month")
        self._select_mag("1.0")

    def _build_ui(self):
        ctk.CTkLabel(self, text="🌍 Earthquake Map",
                     font=ctk.CTkFont(size=20, weight="bold")).pack(pady=(24, 4))
        ctk.CTkLabel(self, text="Configure filters and build an interactive map.",
                     font=ctk.CTkFont(size=13), text_color="gray").pack(pady=(0, 20))

        # Period
        ctk.CTkLabel(self, text="Period",
                     font=ctk.CTkFont(size=13, weight="bold")).pack(anchor="w", padx=36)
        period_frame = ctk.CTkFrame(self, fg_color="transparent")
        period_frame.pack(fill="x", padx=36, pady=(6, 16))
        for label, value in [("Day", "day"), ("Week", "week"), ("Month", "month")]:
            btn = ctk.CTkButton(
                period_frame, text=label, width=115, height=32,
                fg_color="transparent", border_width=1,
                text_color=("gray10", "gray90"),
                command=lambda v=value: self._select_period(v)
            )
            btn.pack(side="left", padx=4)
            self.period_buttons[value] = btn

        # Magnitude
        ctk.CTkLabel(self, text="Minimum magnitude",
                     font=ctk.CTkFont(size=13, weight="bold")).pack(anchor="w", padx=36)
        mag_frame = ctk.CTkFrame(self, fg_color="transparent")
        mag_frame.pack(fill="x", padx=36, pady=(6, 16))
        for label, value in [("1.0+  all", "1.0"), ("2.5+  mid", "2.5"), ("4.5+  strong", "4.5")]:
            btn = ctk.CTkButton(
                mag_frame, text=label, width=115, height=32,
                fg_color="transparent", border_width=1,
                text_color=("gray10", "gray90"),
                command=lambda v=value: self._select_mag(v)
            )
            btn.pack(side="left", padx=4)
            self.mag_buttons[value] = btn

        # Status
        self.status_label = ctk.CTkLabel(
            self, text="Ready. Select filters and click the button.",
            font=ctk.CTkFont(size=12), text_color="gray")
        self.status_label.pack(pady=(8, 16))

        # Build button
        ctk.CTkButton(self, text="🗺  Build map", height=42,
                      command=self.build_map).pack(padx=36, fill="x")

    def _select_period(self, value):
        self.period = value
        for v, btn in self.period_buttons.items():
            if v == value:
                btn.configure(fg_color=("gray75", "gray30"), border_width=2)
            else:
                btn.configure(fg_color="transparent", border_width=1)

    def _select_mag(self, value):
        self.magnitude = value
        for v, btn in self.mag_buttons.items():
            if v == value:
                btn.configure(fg_color=("gray75", "gray30"), border_width=2)
            else:
                btn.configure(fg_color="transparent", border_width=1)

    def build_map(self):
        url = URLS[(self.period, self.magnitude)]
        self.status_label.configure(text="⏳ Downloading data...", text_color="gray")
        self.update()

        try:
            filename = "weather_data/eq_data.json"
            urllib.request.urlretrieve(url, filename)

            with open(filename, encoding="utf-8") as f:
                all_eq_data = json.load(f)

            features = all_eq_data["features"]
            mags, lons, lats, texts = [], [], [], []
            for eq in features:
                mags.append(eq["properties"]["mag"])
                lons.append(eq["geometry"]["coordinates"][0])
                lats.append(eq["geometry"]["coordinates"][1])
                texts.append(eq["properties"]["title"])

            data = [{
                "type": "scattergeo",
                "lon": lons, "lat": lats, "text": texts,
                "marker": {
                    "size": [3 * m for m in mags],
                    "color": mags,
                    "colorscale": "Viridis",
                    "reversescale": True,
                    "colorbar": {"title": "Magnitude"},
                },
            }]
            layout = {"title": all_eq_data["metadata"]["title"]}
            fig = {"data": data, "layout": layout}

            output = "global_earthquakes.html"
            offline.plot(fig, filename=output, auto_open=False)
            webbrowser.open("file://" + os.path.abspath(output))

            self.status_label.configure(
                text=f"✅ Done! {len(features)} earthquakes found.", text_color="green")

        except Exception as e:
            self.status_label.configure(text=f"❌ Error: {e}", text_color="red")

if __name__ == "__main__":
    app = EarthquakeApp()
    app.mainloop()