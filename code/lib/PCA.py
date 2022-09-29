def PCA(id, projection = "111"):
	import numpy as np
	import matplotlib.pyplot as plt
	from sklearn.decomposition import PCA

	sim_id = id


	spike_HPC = np.loadtxt("./tmp/spike/" + f"spike_HPC{sim_id}.csv", delimiter = ",")
	HPC_time = spike_HPC[0]
	HPC_id = spike_HPC[1]

	spike_MS = np.loadtxt("./tmp/spike/" + f"spike_MS{sim_id}.csv", delimiter = ",")
	MS_time = spike_MS[0]
	MS_id = spike_MS[1]

	spike_LS = np.loadtxt("./tmp/spike/" + f"spike_LS{sim_id}.csv", delimiter = ",")
	LS_time = spike_LS[0]
	LS_id = spike_LS[1]


	tstart = 200    # ms
	tstop = 1200    # ms
	segment = 100   # ms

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





	pca = PCA(n_components = 3).fit(spike_count_A)
	values_A = pca.transform(spike_count_A)
	A_ratio = pca.explained_variance_ratio_

	pca = PCA(n_components = 3).fit(spike_count_B)
	values_B = pca.transform(spike_count_B)
	B_ratio = pca.explained_variance_ratio_

	pca = PCA(n_components = 3).fit(spike_count_C)
	values_C = pca.transform(spike_count_C)
	C_ratio = pca.explained_variance_ratio_





	fig = plt.figure()
	ax = fig.add_subplot(projection = '3d')
	ax.plot(values_A[:,0], values_A[:,1], values_A[:,2])
	ax.set_xlabel(f"PC1({A_ratio[0] :.2f})", size = 10)
	ax.set_ylabel(f"PC2({A_ratio[1] :.2f})", size = 10)
	ax.set_zlabel(f"PC3({A_ratio[2] :.2f})", size = 10)
	plt.title(f"PCA (HPC) (Glu, GABA, ACh) = {projection}")
	#plt.show()
	plt.savefig(f"./tmp/PCA/HPC_PCA{sim_id}.png", facecolor = "azure", edgecolor = "coral")
	plt.close()
	

	fig = plt.figure()
	ax = fig.add_subplot(projection = '3d')
	ax.plot(values_B[:,0], values_B[:,1], values_B[:,2])
	ax.set_xlabel(f"PC1({B_ratio[0] :.2f})", size = 10)
	ax.set_ylabel(f"PC2({B_ratio[1] :.2f})", size = 10)
	ax.set_zlabel(f"PC3({B_ratio[2] :.2f})", size = 10)
	plt.title(f"PCA (MS) (Glu, GABA, ACh) = {projection}")
	plt.savefig(f"./tmp/PCA/MS_PCA{sim_id}.png", facecolor = "azure", edgecolor = "coral")
	#plt.show()
	plt.close()

	fig = plt.figure()
	ax = fig.add_subplot(projection = '3d')
	ax.plot(values_C[:,0], values_C[:,1], values_C[:,2])
	ax.set_xlabel(f"PC1({C_ratio[0] :.2f})", size = 10)
	ax.set_ylabel(f"PC2({C_ratio[1] :.2f})", size = 10)
	ax.set_zlabel(f"PC3({C_ratio[2] :.2f})", size = 10)
	plt.title(f"PCA (LS) (Glu, GABA, ACh) = {projection}")
	#plt.show()
	plt.savefig(f"./tmp/PCA/LS_PCA{sim_id}.png", facecolor = "azure", edgecolor = "coral")
	plt.close()
