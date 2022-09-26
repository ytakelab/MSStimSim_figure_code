def PCA():

	seed_pattern = 6

	loop = 8 * seed_pattern    # 8 projection pattern ×  seed pattern 
	
	import numpy as np
	import matplotlib.pyplot as plt
	from sklearn.decomposition import PCA
	
	spike_count_HPC = [[] for i in range(seed_pattern)]
	spike_count_MS = [[] for i in range(seed_pattern)]
	spike_count_LS = [[] for i in range(seed_pattern)]

	tstart = 200    # ms
	tstop = 1200    # ms
	segment = 100   # ms

	
	for sim_id in range(1, loop + 1):
	
		spike_HPC = np.loadtxt("./tmp/spike/" + f"spike_HPC{sim_id}.csv", delimiter = ",")
		HPC_time = spike_HPC[0]
		HPC_id = spike_HPC[1]

		spike_MS = np.loadtxt("./tmp/spike/" + f"spike_MS{sim_id}.csv", delimiter = ",")
		MS_time = spike_MS[0]
		MS_id = spike_MS[1]

		spike_LS = np.loadtxt("./tmp/spike/" + f"spike_LS{sim_id}.csv", delimiter = ",")
		LS_time = spike_LS[0]
		LS_id = spike_LS[1]


		area_A = "HPC"
		ncells_A = 1200
		time_A = HPC_time
		id_A = HPC_id

		area_B = "MS"
		ncells_B = 105
		time_B = MS_time
		id_B = MS_id

		area_C = "LS"
		ncells_C = 30
		time_C = LS_time
		id_C = LS_id





		def spike_count_inseg(area_time, area_id, ncells): 

		    spike_count_array = np.zeros(((tstop - tstart) // segment  , ncells))
		    row = 0

		    for seg_time in range(tstart, tstop, segment):

		        index_in_seg = np.where((seg_time <= area_time) & (area_time < seg_time + segment))[0]
		        id_in_seg = area_id[min(index_in_seg) : max(index_in_seg) + 1]

		        for cell_id in range(ncells):
		             spike_count_array[row][cell_id] = np.count_nonzero(id_in_seg == cell_id)

		        row += 1

		    return spike_count_array





		spike_count_A = spike_count_inseg(time_A, id_A, ncells_A)
		spike_count_B = spike_count_inseg(time_B, id_B, ncells_B)
		spike_count_C = spike_count_inseg(time_C, id_C, ncells_C)
		
		
		for i in spike_count_A:
			spike_count_HPC[(sim_id - 1) // 8].append(i)
		
		for i in spike_count_B:
			spike_count_MS[(sim_id - 1) // 8].append(i)

		for i in spike_count_C:
			spike_count_LS[(sim_id - 1) // 8].append(i)
			
			




	for i in range(seed_pattern):
		seed = (i + 1) * 100
		
		pca = PCA(n_components = 3).fit(spike_count_HPC[i])
		values_A = pca.transform(spike_count_HPC[i])
		A_ratio = pca.explained_variance_ratio_

		pca = PCA(n_components = 3).fit(spike_count_MS[i])
		values_B = pca.transform(spike_count_MS[i])
		B_ratio = pca.explained_variance_ratio_

		pca = PCA(n_components = 3).fit(spike_count_LS[i])
		values_C = pca.transform(spike_count_LS[i])
		C_ratio = pca.explained_variance_ratio_




		def depict_graph(values, ratio, area, seed):
			fig = plt.figure()
			ax = fig.add_subplot(projection = '3d')
			step = (tstop - tstart) // segment
			
			for row in range(step, step * 8 + step , step):
				if row == 10:
					pattern = "111"
				elif row == 20:
					pattern = "101"
				elif row == 30:
					pattern = "110"
				elif row == 40:
					pattern = "100"
				elif row == 50:
					pattern = "011"
				elif row == 60:
					pattern = "001"
				elif row == 70:
					pattern = "010"
				elif row == 80:
					pattern = "000"

				ax.plot(values[row-step:row, 0], values[row-step:row, 1], values[row-step:row, 2], label = pattern)
			
			ax.set_xlabel(f"PC1({ratio[0] :.2f})", size = 10)
			ax.set_ylabel(f"PC2({ratio[1] :.2f})", size = 10)
			ax.set_zlabel(f"PC3({ratio[2] :.2f})", size = 10)
			plt.title(f"PCA ({area})  seed = {seed}  pattern = (Glu, GABA, ACh)")
			plt.legend(loc = "upper right")
			#plt.show()
			plt.savefig(f"./tmp/PCA/{area}_PCA_{seed}.png", facecolor = "azure", edgecolor = "coral")
			plt.close()

		depict_graph(values_A, A_ratio, area_A, seed)
		depict_graph(values_B, B_ratio, area_B, seed)
		depict_graph(values_C, C_ratio, area_C, seed)	
