import csv
import glob


def boot_weight(weight):
    dist = [100, 50, 50, 20, 20, 5, 5, 2, 2]

    boot = []
    weight_list = [weight, weight * 1/3, weight * 3, weight * 1/10, weight * 10, weight * 1/30, weight * 30, weight * 1/100, weight * 100 ]
    for i in range(len(dist)):
        for j in range(dist[i]):
            boot.append(weight_list[i])

    return boot