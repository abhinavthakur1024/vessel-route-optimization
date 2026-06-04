import re

def load_route():

    with open(
        "data/route_waypoints.txt",
        "r",
        encoding="utf-8"
    ) as f:

        content = f.read()

    start = content.find("Route: 2")

    if start == -1:
        return []

    end = content.find("]", start)

    route_section = content[start:]

    numbers = re.findall(
        r"-?\d+\.\d+",
        route_section
    )

    route = []

    for i in range(0, len(numbers), 2):

        try:

            lat = float(numbers[i])
            lon = float(numbers[i + 1])

            route.append([lat, lon])

        except:
            pass

    return route


if __name__ == "__main__":

    route = load_route()

    print("Total Points:", len(route))

    print(route[:5])

    print(route[-5:])