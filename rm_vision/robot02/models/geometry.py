import math
try:
    from . import config
except :
    import config        #临时测试用


def calculate_distances(coords):
    distances = []
    for coord in coords:
        distance = math.floor(math.sqrt(coord[0]**2 + coord[1]**2))
        distances.append(distance)
    return distances


def get_closest_distance(distances):
    if not distances:
        return None
    return min(distances)

def is_target_attackable(distance):
    if distance is None:
        return False
    return distance < config.THRESHOLD


if __name__ == '__main__':
    test_coords = []

    distances = calculate_distances(test_coords)
    print(f'计算距离：{distances}')
    
    print(get_closest_distance(distances))

    print(is_target_attackable(get_closest_distance(distances)))