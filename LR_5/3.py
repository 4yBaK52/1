colors = {
    "red": (255, 0, 0),
    "green": (0, 255, 0),
    "blue": (0, 0, 255),
    "yellow": (255, 255, 0),
    "white": (255, 255, 255),
    "black": (0, 0, 0)
}

color1 = colors["red"]
color2 = colors["blue"]
mixed_color = tuple((c1 + c2) // 2 for c1, c2 in zip(color1, color2))

inverted_green = tuple(255 - c for c in colors["green"])

print(f"Смешивание red и blue: {mixed_color}")
print(f"Инвертированный green: {inverted_green}")
