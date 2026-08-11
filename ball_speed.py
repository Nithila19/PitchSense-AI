import math

# Ball center in Frame 1
x1 = (540 + 560) / 2
y1 = (320 + 340) / 2

# Ball center in Frame 2
x2 = (565 + 585) / 2
y2 = (330 + 350) / 2

distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

print("Ball moved:", round(distance, 2), "pixels")