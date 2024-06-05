# Format spike time stamp csv file for analysis. p182
# FigS1

# (HPC) 0-799 PYR     800-999 BAS     1000-1199 OLM         (MS) 1200-1214 GABA   1215-1249 ACh   1250-1304 Glu      (LS) 1305-1334 GABA


import numpy as np
import csv

# a, b, c

id_list = [(15, 718, 6), (70, 817, 8), (800, 958, 5)]    # (from_id, to_id, sim_id)

for from_id, to_id, sim_id in id_list: 
    csv_HPC = np.loadtxt(f'spike_HPC{sim_id}.csv', delimiter=',')
    tvec_HPC = csv_HPC[0]
    idvec_HPC = csv_HPC[1]
    
    len_record = len(tvec_HPC)  # same as len(idvec_HPC)
    
    time_stamp_of_fromid = []   # time stamp (ms) when from_id cell was spiked
    time_stamp_of_toid = []     # time stamp (ms) when to_id cell was spiked
    
    for i in range(len_record):
        if idvec_HPC[i] == from_id:
            time_stamp_of_fromid.append(round(tvec_HPC[i], 2))   # until hoge.hoge
        elif idvec_HPC[i] == to_id:
            time_stamp_of_toid.append(round(tvec_HPC[i], 2))
    
    
    # adjust array length (padding "" into shorter array)
    shortage_length = max(len(time_stamp_of_fromid), len(time_stamp_of_toid)) - min(len(time_stamp_of_fromid), len(time_stamp_of_toid))
    
    if len(time_stamp_of_fromid) < len(time_stamp_of_toid):
        for _ in range(shortage_length):
            time_stamp_of_fromid.append("")
    
    elif len(time_stamp_of_fromid) > len(time_stamp_of_toid):
        for _ in range(shortage_length):
            time_stamp_of_toid.append("")


    # output .csv file
    with open(f"{from_id}_{to_id}.csv", "w", newline = "") as f:
        for t1, t2 in zip(time_stamp_of_fromid, time_stamp_of_toid):
            csv.writer(f).writerow([t1, t2])




# d, e

id_list = [(1283, 543, 52), (1255, 1102, 5)]    # (from_id, to_id, sim_id)

for from_id, to_id, sim_id in id_list:
    
    csv_MS = np.loadtxt(f'spike_MS{sim_id}.csv', delimiter=',')
    tvec_MS = csv_MS[0]
    idvec_MS = csv_MS[1]
    
    csv_HPC = np.loadtxt(f'spike_HPC{sim_id}.csv', delimiter=',')
    tvec_HPC = csv_HPC[0]
    idvec_HPC = csv_HPC[1]
    
    
    # MS (from)
    len_record = len(tvec_MS)  # same as len(idvec_MS)
    
    time_stamp_of_fromid = []     # time stamp (ms) when from_id cell was spiked
    
    for i in range(len_record):
        if idvec_MS[i] + 1200 == from_id:
            time_stamp_of_fromid.append(round(tvec_MS[i], 2))   # until hoge.hoge
    
    
    # HPC (to)
    len_record = len(tvec_HPC)  # same as len(idvec_HPC)
    
    time_stamp_of_toid = []     # time stamp (ms) when to_id cell was spiked
    
    for i in range(len_record):
        if idvec_HPC[i] == to_id:
            time_stamp_of_toid.append(round(tvec_HPC[i], 2))   # until hoge.hoge
    
    
    
    # adjust array length (padding "" into shorter array)
    shortage_length = max(len(time_stamp_of_fromid), len(time_stamp_of_toid)) - min(len(time_stamp_of_fromid), len(time_stamp_of_toid))
    
    if len(time_stamp_of_fromid) < len(time_stamp_of_toid):
        for _ in range(shortage_length):
            time_stamp_of_fromid.append("")
    
    elif len(time_stamp_of_fromid) > len(time_stamp_of_toid):
        for _ in range(shortage_length):
            time_stamp_of_toid.append("")


    # output .csv file
    with open(f"{from_id}_{to_id}.csv", "w", newline = "") as f:
        for t1, t2 in zip(time_stamp_of_fromid, time_stamp_of_toid):
            csv.writer(f).writerow([t1, t2])






# f

id_list = [(1282, 1213, 79)]    # (from_id, to_id, sim_id)

for from_id, to_id, sim_id in id_list: 
    csv_MS = np.loadtxt(f'spike_MS{sim_id}.csv', delimiter=',')
    tvec_MS = csv_MS[0]
    idvec_MS = csv_MS[1]
    
    len_record = len(tvec_MS)  # same as len(idvec_MS)
    
    time_stamp_of_fromid = []   # time stamp (ms) when from_id cell was spiked
    time_stamp_of_toid = []     # time stamp (ms) when to_id cell was spiked
    
    for i in range(len_record):
        if idvec_MS[i] + 1200 == from_id:
            time_stamp_of_fromid.append(round(tvec_MS[i], 2))   # until hoge.hoge
        elif idvec_MS[i] + 1200 == to_id:
            time_stamp_of_toid.append(round(tvec_MS[i], 2))
    
    
    # adjust array length (padding "" into shorter array)
    shortage_length = max(len(time_stamp_of_fromid), len(time_stamp_of_toid)) - min(len(time_stamp_of_fromid), len(time_stamp_of_toid))
    
    if len(time_stamp_of_fromid) < len(time_stamp_of_toid):
        for _ in range(shortage_length):
            time_stamp_of_fromid.append("")
    
    elif len(time_stamp_of_fromid) > len(time_stamp_of_toid):
        for _ in range(shortage_length):
            time_stamp_of_toid.append("")


    # output .csv file
    with open(f"{from_id}_{to_id}.csv", "w", newline = "") as f:
        for t1, t2 in zip(time_stamp_of_fromid, time_stamp_of_toid):
            csv.writer(f).writerow([t1, t2])

