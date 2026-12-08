import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        text = input("Enter new coordinates as floats in format 'x,y,z': ")
        parts = text.split(",")

        if len(parts) != 3:
            print("Invalid syntax")
            continue

        try:
            x = float(parts[0].strip())
        except ValueError as error:
            print(f"Error on parameter '{parts[0].strip()}': {error}")
            continue

        try:
            y = float(parts[1].strip())
        except ValueError as error:
            print(f"Error on parameter '{parts[1].strip()}': {error}")
            continue

        try:
            z = float(parts[2].strip())
        except ValueError as error:
            print(f"Error on parameter '{parts[2].strip()}': {error}")
            continue

        return (x, y, z)


def ft_coordinate_system() -> None:
    print("=== Game Coordinate System ===")

    print("Get a first set of coordinates")
    first = get_player_pos()
    print(f"Got a first tuple: {first}")
    print(f"It includes: X={first[0]}, Y={first[1]}, Z={first[2]}")

    distance_to_center = math.sqrt(
        (first[0] - 0) ** 2
        + (first[1] - 0) ** 2
        + (first[2] - 0) ** 2
    )
    print(f"Distance to center: {round(distance_to_center, 4)}")

    print("Get a second set of coordinates")
    second = get_player_pos()

    distance_between = math.sqrt(
        (second[0] - first[0]) ** 2
        + (second[1] - first[1]) ** 2
        + (second[2] - first[2]) ** 2
    )
    print(
        "Distance between the 2 sets of coordinates: "
        f"{round(distance_between, 4)}"
    )


if __name__ == "__main__":
    ft_coordinate_system()
