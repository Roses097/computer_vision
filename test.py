# wireframe sphere

radius = 200                    # size of sphere
center (coo(handLandmark.landmark[9])) #wheres the center ??




# Rotation angles
ax = np.radians(25) #vision de la sphere en X
ay = np.radians(30) #vision de la sphere en Y




Rx = np.array([
    [1, 0, 0],
    [0, np.cos(ax), -np.sin(ax)],
    [0, np.sin(ax), np.cos(ax)]
])

Ry = np.array([
    [np.cos(ay), 0, np.sin(ay)],
    [0, 1, 0],
    [-np.sin(ay), 0, np.cos(ay)]
])

R = Ry @ Rx

# Mesh resolution
n_lat = 16
n_lon = 24

points = []

# Generate sphere points
for i in range(n_lat + 1):
    theta = np.pi * i / n_lat

    row = []
    for j in range(n_lon):
        phi = 2 * np.pi * j / n_lon

        x = radius * np.sin(theta) * np.cos(phi)
        y = radius * np.cos(theta)
        z = radius * np.sin(theta) * np.sin(phi)

        p = R @ np.array([x, y, z])

        # Simple perspective projection
        d = 600
        scale = d / (d - p[2])

        px = int(center[0] + p[0] * scale)
        py = int(center[1] - p[1] * scale)

        row.append((px, py))
    points.append(row)

# Draw longitude lines
for j in range(n_lon):
    for i in range(n_lat):
        cv2.line(
            img,
            points[i][j],
            points[i + 1][j],
            (0, 255, 0),
            1
        )

# Draw latitude rings
for i in range(n_lat + 1):
    for j in range(n_lon):
        cv2.line(
            img,
            points[i][j],
            points[i][(j + 1) % n_lon],
            (0, 255, 0),
            1
        )