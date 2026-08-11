import math

# Bat coordinates (Frame 2)
bat_x1, bat_y1, bat_x2, bat_y2 = 355, 262, 512, 652

# Ball center (Frame 2)
ball_x = (565 + 585) / 2
ball_y = (330 + 350) / 2

# Find nearest point on bat rectangle
nearest_x = max(bat_x1, min(ball_x, bat_x2))
nearest_y = max(bat_y1, min(ball_y, bat_y2))

# Distance between ball and bat
distance = math.sqrt((ball_x - nearest_x) ** 2 + (ball_y - nearest_y) ** 2)

print(f"Distance between bat and ball: {distance:.2f} pixels")

# Decision
if distance < 30:
    print("🏏 Decision: Ball Hit the Bat")
else:
    print("❌ Decision: Ball Hit the Land")