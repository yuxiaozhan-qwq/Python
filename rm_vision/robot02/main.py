from time import sleep
from models import detector, geometry, utils


def main():
    while True:
        coords = detector.detect()
        distances = geometry.calculate_distances(coords)
        closest_distance = geometry.get_closest_distance(distances)
        can_attack = geometry.is_target_attackable(closest_distance)
        utils.log(coords, distances, closest_distance, can_attack)
        
        sleep(1)


if __name__ == '__main__':
    main()