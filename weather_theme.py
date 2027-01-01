"""Recolour the README accent to match the current weather."""
import json
import re
import urllib.request

LATITUDE, LONGITUDE = 28.61, 77.21  # Delhi; change for another city

COLORS = {
    "pleasant": "00ff7f",  # your original green
    "sunny": "ffb000",
    "hot": "ff5e3a",
    "night": "6c7bff",
    "cloudy": "9aa8b8",
    "fog": "c3c9d1",
    "rain": "2f9bff",
    "storm": "a855f7",
    "snow": "8fe3ff",
}


def pick(code, temp, is_day):
    if code >= 95:
        return "storm"
    if 71 <= code <= 77 or code in (85, 86):
        return "snow"
    if 51 <= code <= 67 or 80 <= code <= 82:
        return "rain"
    if code in (45, 48):
        return "fog"
    if not is_day:
        return "night"
    if temp >= 38:
        return "hot"
    if code in (2, 3):
        return "cloudy"
    return "sunny" if temp >= 28 else "pleasant"


def recolor(text, color):
    return re.sub("|".join(COLORS.values()), color, text, flags=re.IGNORECASE)


def main():
    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={LATITUDE}&longitude={LONGITUDE}"
        "&current=temperature_2m,weather_code,is_day"
    )
    with urllib.request.urlopen(url, timeout=30) as response:
        now = json.load(response)["current"]

    mood = pick(now["weather_code"], now["temperature_2m"], now["is_day"])

    with open("README.md", encoding="utf-8", newline="") as f:
        readme = f.read()
    with open("README.md", "w", encoding="utf-8", newline="") as f:
        f.write(recolor(readme, COLORS[mood]))
    print(f"Weather theme: {mood}")


if __name__ == "__main__":
    main()
