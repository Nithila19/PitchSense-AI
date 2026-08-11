import math

# Ball center coordinates
frame1 = (550, 330)
frame2 = (575, 340)

# FPS of your video
fps = 30

# Distance moved in pixels
distance = math.sqrt((frame2[0] - frame1[0])**2 + (frame2[1] - frame1[1])**2)

# Time between frames
time = 1 / fps

# Speed in pixels per second
speed = distance / time

print("Distance:", round(distance, 2), "pixels")
print("Time:", round(time, 4), "seconds")
print("Ball Speed:", round(speed, 2), "pixels/second")