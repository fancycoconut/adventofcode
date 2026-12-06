import math

def get_3d_points(lines: list[str]) -> list[list[int]]:
    output = []

    for line in lines:
        parts = line.strip().split(",")
        point = [ int(parts[0]), int(parts[1]), int(parts[2]) ]
        output.append(point)

    return output

def format_point(point: list[int]) -> str:
    return "(" + str(point[0]) + "," + str(point[1]) + "," + str(point[2]) + ")"

def get_euclidean_distance(point1: list[int], point2: list[int]) -> float:
    a = pow((point1[0] - point2[0]), 2)
    b = pow((point1[1] - point2[1]), 2)
    c = pow((point1[2] - point2[2]), 2)

    return math.sqrt(a + b + c)

lines = open("sample.txt").readlines()
points = get_3d_points(lines)

for point in points:
    for i in range(1, len(points)):
        point2 = points[i]

        distance = get_euclidean_distance(point, point2)
        log = "Distance between {} and {} is {}".format(format_point(point), format_point(point2), distance)
        print(log)