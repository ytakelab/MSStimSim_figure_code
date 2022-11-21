# p155 New Program of cosine simularity
# p157 change weight between brain regions 

import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics.pairwise import cosine_similarity 

hpc_pyr = 800
hpc_bas = 200
hpc_olm = 200
ms_gaba = 15
ms_ach = 35
ms_glu = 55
ls_gaba = 30


def CosSim_TimeDif(sim_id):	
	
	spike_HPC = np.loadtxt("../tmp/spike/" + f"spike_HPC{sim_id}.csv", delimiter = ",")
	HPC_time = spike_HPC[0]
	HPC_id = spike_HPC[1]


	spike_MS = np.loadtxt("../tmp/spike/" + f"spike_MS{sim_id}.csv", delimiter = ",")
	MS_time = spike_MS[0]
	MS_id = spike_MS[1]


	spike_LS = np.loadtxt("../tmp/spike/" + f"spike_LS{sim_id}.csv", delimiter = ",")
	LS_time = spike_LS[0]
	LS_id = spike_LS[1]


	"""
	spike_HPC_PYR = spike_HPC[:, spike_HPC[1] <= hpc_pyr - 1]
	HPC_PYR_time = spike_HPC_PYR[0]
	HPC_PYR_id = spike_HPC_PYR[1]

	spike_HPC_BAS = spike_HPC[:, (hpc_pyr <= spike_HPC[1]) & (spike_HPC[1] <= hpc_pyr + hpc_bas - 1)]
	HPC_BAS_time = spike_HPC_BAS[0]
	HPC_BAS_id = spike_HPC_BAS[1] - hpc_pyr

	spike_HPC_OLM = spike_HPC[:, (hpc_pyr + hpc_bas <= spike_HPC[1]) & (spike_HPC[1] <= hpc_pyr + hpc_bas + hpc_olm - 1)]
	HPC_OLM_time = spike_HPC_OLM[0]
	HPC_OLM_id = spike_HPC_OLM[1] - hpc_pyr - hpc_bas

	spike_MS_GABA = spike_MS[:, spike_MS[1] <= ms_gaba - 1]
	MS_GABA_time = spike_MS_GABA[0]
	MS_GABA_id = spike_MS_GABA[1]

	spike_MS_ACh = spike_MS[:, (ms_gaba <= spike_MS[1]) & (spike_MS[1] <= ms_gaba + ms_ach - 1)]
	MS_ACh_time = spike_MS_ACh[0]
	MS_ACh_id = spike_MS_ACh[1] - ms_gaba

	spike_MS_Glu = spike_MS[:, (ms_gaba + ms_ach <= spike_MS[1]) & (spike_MS[1] <= ms_gaba + ms_ach  + ms_glu - 1)]
	MS_Glu_time = spike_MS_Glu[0]
	MS_Glu_id = spike_MS_Glu[1] - ms_gaba - ms_ach

	spike_LS_GABA = spike_LS[:, spike_LS[1] <= ls_gaba - 1]
	LS_GABA_time = spike_LS_GABA[0]
	LS_GABA_id = spike_LS_GABA[1]
	"""


	#************************************************************
	pattern_areaA = [("HPC", 1200, HPC_time, HPC_id), ("HPC", 1200, HPC_time, HPC_id), ("MS", 105, MS_time, MS_id), ("MS", 105, MS_time, MS_id), ("LS", 30, LS_time, LS_id), ("LS", 30, LS_time, LS_id)]
	pattern_areaB = [("MS", 105, MS_time, MS_id), ("LS", 30, LS_time, LS_id), ("LS", 30, LS_time, LS_id), ("HPC", 1200, HPC_time, HPC_id), ("HPC", 1200, HPC_time, HPC_id), ("MS", 105, MS_time, MS_id)]


	A_tstart = 2000   # ms    # from this time, caluculate values of cosine_simularity
	A_tstop = 18000   # ms
	
	B_tstart = 0
	B_tstop = 20000   # ms    # this is value of tstop in NEURON main scripts
	
	lag_zone = 2000 # ms    # time lag range is  from -lag_zone(ms) to +lag_zone(ms)
	# (A_tstart - lag_zone) must be more than 0, and (A_tstop + lag_zone) must be less than B_tstop 

	segment = 100   # ms


	#area_A = "HPC_PYR"
	#ncells_A = 800
	#time_A = HPC_PYR_time
	#id_A = HPC_PYR_id

	#area_B = "MS"
	#ncells_B = 105
	#time_B = MS_time
	#id_B = MS_id


	padding_type = "left"

	#************************************************************


	for a, b in zip(pattern_areaA, pattern_areaB):
		area_A, ncells_A, time_A, id_A = a
		area_B, ncells_B, time_B, id_B = b


		# spike count in segment
		def spike_count_inseg(area_time, area_id, ncells, tstart, tstop): 

			spike_count_array = np.zeros(((tstop - tstart) // segment  , ncells))
			row = 0

			for seg_time in range(tstart, tstop, segment):

				index_in_seg = np.where((seg_time <= area_time) & (area_time < seg_time + segment))[0]
				
				if len(index_in_seg) == 0:
					id_in_seg = np.array([])
				else:
					id_in_seg = area_id[min(index_in_seg) : max(index_in_seg) + 1]

				for cell_id in range(ncells):
					spike_count_array[row][cell_id] = np.count_nonzero(id_in_seg == cell_id)

				row += 1


			return spike_count_array


		spike_count_A = spike_count_inseg(time_A, id_A, ncells_A, A_tstart, A_tstop)
		spike_count_B = spike_count_inseg(time_B, id_B, ncells_B, B_tstart, B_tstop)


		# zero padding
		def padding(spike_count, type, dif):
			if type == "left":
				return np.insert(spike_count, 0, np.zeros((dif, 1)), axis = 1)

			elif type == "right":
				return np.insert(spike_count, spike_count.shape[1], np.zeros((dif, 1)), axis = 1)

			elif type == "center":
				if dif % 2 == 0:
					spike_count = np.insert(spike_count, 0, np.zeros((dif // 2, 1)), axis = 1)
					spike_count = np.insert(spike_count, spike_count.shape[1], np.zeros((dif // 2, 1)), axis = 1)

				elif dif % 2 == 1:
					spike_count = np.insert(spike_count, 0, np.zeros((dif // 2, 1)), axis = 1)
					spike_count = np.insert(spike_count, spike_count.shape[1], np.zeros((dif // 2 + 1, 1)), axis = 1)

				return spike_count


		if ncells_A < ncells_B:
			spike_count_A = padding(spike_count_A, padding_type, ncells_B - ncells_A) 

		elif ncells_B < ncells_A:
			spike_count_B = padding(spike_count_B, padding_type, ncells_A - ncells_B)   


		# Cosine similarity
		cos_sim_timelag = [[] for i in range(lag_zone * 2 // segment + 1)]  # values of cos_sim in each time lag
		B_start_index = (A_tstart - lag_zone) // segment
		B_end_index = (A_tstart + lag_zone) // segment
		for index_A in range((A_tstop - A_tstart) // segment):
			lag_index = 0
			for index_B in range(B_start_index, B_end_index + 1):
				cos_sim = cosine_similarity(spike_count_A[index_A].reshape(1, max(ncells_A, ncells_B)) , spike_count_B[index_B].reshape(1, max(ncells_A, ncells_B))) 
				cos_sim_timelag[lag_index].append(cos_sim[0][0])
				lag_index += 1
			B_start_index += 1
			B_end_index += 1
		
		# calculate mean values
		mean_values = [np.mean(cos_sim_list) for cos_sim_list in cos_sim_timelag]   # mean values of cosine simularity in each time lag

		# depict graph
		timelag = [i for i in range(-lag_zone, lag_zone + segment, segment)]
		plt.plot(timelag, mean_values)
		plt.xlabel("time lag (ms)")
		plt.ylabel("mean values of cosine simularity")
		plt.title(f"Cosine Similarity in Time Difference  {area_A} - {area_B}   time_segment = {segment}(ms)", x = 0.5, y = 1.05)
		plt.savefig(f"../tmp/cos_sim/timedif_{area_A}_{area_B}_{sim_id}.png", facecolor = "azure", edgecolor = "coral")
		#plt.show()
		plt.close()


for sim_id in range(1, 6):
	CosSim_TimeDif(sim_id)
