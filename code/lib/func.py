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



def initialize_connection_file(filename, sim_count):
    with open("../data/connection/" + filename + str(sim_count + 1) + ".csv", "w") as f:
        pass

def connection_save(filename, cell_num, sim_count):
    with open("../data/connection/" + filename + str(sim_count + 1) + ".csv", "a", newline = "") as f:
        writer = csv.writer(f)
        writer.writerow(cell_num)   

def connection_save_mag(filename, purpose_mag, fromcell, tocell, sim_count, seed_con, seed_wei):
    if glob.glob(f"../data/connection_mag/{filename}_{purpose_mag:.2f}_{sim_count + 1}.csv"):
        pass
    else:
        if len(glob.glob(f"../data/connection_mag/{filename}_{purpose_mag:.2f}*.csv")) < 9:
            with open(f"../data/connection_mag/{filename}_{purpose_mag:.2f}_{sim_count + 1}.csv", "w", newline = "") as f:
                writer = csv.writer(f)
                writer.writerow([fromcell, tocell])
            #with open(f"../data/connection_mag/seed_purposedmag/seed_purposedmag.csv", "a", newline = "") as f:
                #writer = csv.writer(f)
                #writer.writerow([seed_con, seed_wei])
               