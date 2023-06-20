def PCA():

	loop = 800
	
	import numpy as np
	import matplotlib.pyplot as plt
	from sklearn.decomposition import PCA
	
	spike_count_A_whole = [[] for i in range(8)]
	spike_count_B_whole = [[] for i in range(8)]
	spike_count_C_whole = [[] for i in range(8)]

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
			spike_count_A_whole[(sim_id - 1) % 8].append(i)
		
		for i in spike_count_B:
			spike_count_B_whole[(sim_id - 1) % 8].append(i)

		for i in spike_count_C:
			spike_count_C_whole[(sim_id - 1) % 8].append(i)
			
			




	for i in range(8):
	
		if i == 0:
			pattern = "111"
		if i == 1:
			pattern = "101"
		if i == 2:
			pattern = "110"
		if i == 3:
			pattern = "100"
		if i == 4:
			pattern = "011"
		if i == 5:
			pattern = "001"
		if i == 6:
			pattern = "010"
		if i == 7:
			pattern = "000"
			
		pca = PCA(n_components = 3).fit(spike_count_A_whole[i])
		values_A = pca.transform(spike_count_A_whole[i])
		A_ratio = pca.explained_variance_ratio_

		pca = PCA(n_components = 3).fit(spike_count_B_whole[i])
		values_B = pca.transform(spike_count_B_whole[i])
		B_ratio = pca.explained_variance_ratio_

		pca = PCA(n_components = 3).fit(spike_count_C_whole[i])
		values_C = pca.transform(spike_count_C_whole[i])
		C_ratio = pca.explained_variance_ratio_




		def depict_graph(values, ratio, area, pattern):
			fig = plt.figure()
			ax = fig.add_subplot(projection = '3d')
			step = (tstop - tstart) // segment
			
			for row in range(step, step * (loop // 8) + step , step):
				ax.plot(values[row-step:row, 0], values[row-step:row, 1], values[row-step:row, 2])
			ax.set_xlabel(f"PC1({ratio[0] :.2f})", size = 10)
			ax.set_ylabel(f"PC2({ratio[1] :.2f})", size = 10)
			ax.set_zlabel(f"PC3({ratio[2] :.2f})", size = 10)
			plt.title(f"PCA ({area}) (Glu, GABA, ACh) = ({pattern})")
			#plt.show()
			plt.savefig(f"./tmp/PCA/{area}_PCA_{pattern}.png", facecolor = "azure", edgecolor = "coral")
			plt.close()

		depict_graph(values_A, A_ratio, area_A, pattern)
		depict_graph(values_B, B_ratio, area_B, pattern)
		depict_graph(values_C, C_ratio, area_C, pattern)	
