def FFT():
	""" n = 1    delta, theta, beta. gamma  (bar graph)"""
	import matplotlib.pyplot as plt
	import numpy as np
	from scipy import signal


	V_csv = np.loadtxt(f'./tmp/LFP/LFP1.csv', delimiter=',')

	tv = V_csv[0][10000:]                  # time    [tstart(NEURON) / h.dt(NEURON) :]
	LFP = V_csv[1][10000:]



	#print(f"{len(LFP) = }")

	N = 2 ** 13                    # number of sample      N should be 2 ** x    and    N < len(LFP)
	dt = 0.0001                    # Sampling time [s]     h.dt(NEURON) / 1000
	fn = 1/(dt * 2)                # Nyquist frequency

	#print(f"{N = }")




	LFP = LFP[:N]

	fig, ax = plt.subplots()
	ax.plot(tv[:N], LFP)
	ax.set_xlabel("Time [ms]")
	ax.set_ylabel("LFP")
	ax.grid()
	#plt.show()
	plt.close()






	# anti aliasing filter (low pass filter)

	fp = 4500                      
	fs = 5000                     
	gpass = 1                     
	gstop = 40                     

	Wp = fp/fn                     
	Ws = fs/fn


	Nn, Wn = signal.buttord(Wp, Ws, gpass, gstop)
	Nn = 3                                                    # Nn is Order of Butterworth filter.
	b1, a1 = signal.butter(Nn, Wn, "low")
	LFP_after_filter = signal.filtfilt(b1, a1, LFP)

	fig, ax = plt.subplots()
	ax.plot(tv[:len(LFP_after_filter)], LFP_after_filter)
	ax.set_xlabel("Time [ms]")
	ax.set_ylabel("LFP after filter")
	ax.grid()
	#plt.show()
	plt.close()



	# window function process

	window_func = signal.hann(N)
	LFP_after_window = LFP_after_filter * window_func

	fig, ax = plt.subplots()
	ax.plot(tv[:len(LFP_after_window)], LFP_after_window)
	ax.set_xlabel("Time [ms]")
	ax.set_ylabel("LFP after window")
	ax.grid()
	#plt.show()
	plt.close()






	F = np.fft.fft(LFP_after_window)            
	freq = np.fft.fftfreq(N, d=dt)     
	Amp = np.abs(F/(N/2))       

	fig, ax = plt.subplots()
	ax.plot(freq[1:int(N/2)], Amp[1:int(N/2)])
	ax.set_xlabel("Freqency [Hz]")
	ax.set_ylabel("Amplitude")
	ax.set_xlim(0,150)
	ax.grid()
	#plt.show()
	plt.close()



	# depict bar graph


	freq = freq[1:int(N/2)]
	Amp = Amp[1:int(N/2)]


	delta_index = np.where((1 <= freq) & (freq <= 3))[0]
	theta_index = np.where((3 <= freq) & (freq <= 14))[0]
	beta_index = np.where((14 <= freq) & (freq <= 30))[0]
	gamma_index = np.where((30 <= freq) & (freq <= 100))[0]


	delta_amp = sum(Amp[np.min(delta_index) : np.max(delta_index) + 1])
	theta_amp = sum(Amp[np.min(theta_index) : np.max(theta_index) + 1])
	beta_amp = sum(Amp[np.min(beta_index) : np.max(beta_index) + 1])
	gamma_amp = sum(Amp[np.min(gamma_index) : np.max(gamma_index) + 1])


	x = np.arange(4)
	label = np.array(["δ(delta)", "Θ(theta)", "β(beta)", "γ(gamma)"])
	y = np.array([delta_amp, theta_amp, beta_amp, gamma_amp])
	plt.bar(x, y, tick_label = label, align = "center", color = ["black" for _ in range(4)])
	
	plt.gca().spines['right'].set_visible(False)
	plt.gca().spines['top'].set_visible(False)

	#plt.title(f"Power Spectrum", y = 1.0)
	plt.ylabel("Amplitude (a.u)")
	plt.savefig(f"./tmp/FFT/HPC_FFT.png", facecolor = "white", edgecolor = "coral")
	plt.savefig(f"./tmp/FFT/HPC_FFT.svg", facecolor = "white", edgecolor = "coral")
	#plt.show()
	plt.close()





















def FFT_multi():
	"""n >= 2    delta, theta, beta, gamma (mean +- SD bar)"""
    
	import matplotlib.pyplot as plt
	import numpy as np
	from scipy import signal
	import csv
	
	n = 50  # trials n
	
	# each List consists of amplitude for n trials
	d_amp = []
	t_amp = []
	b_amp = []
	g_amp = []

	for sim_id in range(1, n + 1):
		V_csv = np.loadtxt(f'./tmp/LFP/LFP{sim_id}.csv', delimiter=',')

		tv = V_csv[0][10000:]                  # time    [tstart(NEURON) / h.dt(NEURON) :]
		LFP = V_csv[1][10000:]
		#print(f"{len(LFP) = }")

		N = 2 ** 13                    # number of sample      N should be 2 ** x    and    N < len(LFP)
		dt = 0.0001                    # Sampling time [s]     h.dt(NEURON) / 1000
		fn = 1/(dt * 2)                # Nyquist frequency
		#print(f"{N = }")

		LFP = LFP[:N]
		fig, ax = plt.subplots()
		ax.plot(tv[:N], LFP)
		ax.set_xlabel("Time [ms]")
		ax.set_ylabel("LFP")
		ax.grid()
		#plt.show()
		plt.close()


		# anti aliasing filter (low pass filter)
		fp = 4500                      
		fs = 5000                     
		gpass = 1                     
		gstop = 40                     

		Wp = fp/fn                     
		Ws = fs/fn

		Nn, Wn = signal.buttord(Wp, Ws, gpass, gstop)
		Nn = 3                                                    # Nn is Order of Butterworth filter.
		b1, a1 = signal.butter(Nn, Wn, "low")
		LFP_after_filter = signal.filtfilt(b1, a1, LFP)

		fig, ax = plt.subplots()
		ax.plot(tv[:len(LFP_after_filter)], LFP_after_filter)
		ax.set_xlabel("Time [ms]")
		ax.set_ylabel("LFP after filter")
		ax.grid()
		#plt.show()
		plt.close()


		# window function process
		window_func = signal.hann(N)
		LFP_after_window = LFP_after_filter * window_func

		fig, ax = plt.subplots()
		ax.plot(tv[:len(LFP_after_window)], LFP_after_window)
		ax.set_xlabel("Time [ms]")
		ax.set_ylabel("LFP after window")
		ax.grid()
		#plt.show()
		plt.close()


		# conduct FFT
		F = np.fft.fft(LFP_after_window)            
		freq = np.fft.fftfreq(N, d=dt)     
		Amp = np.abs(F/(N/2))       

		fig, ax = plt.subplots()
		ax.plot(freq[1:int(N/2)], Amp[1:int(N/2)])
		ax.set_xlabel("Freqency [Hz]")
		ax.set_ylabel("Amplitude")
		ax.set_xlim(0,150)
		ax.grid()
		#plt.show()
		plt.close()



		# calculate amplitude
		freq = freq[1:int(N/2)]
		Amp = Amp[1:int(N/2)]

		delta_index = np.where((1 <= freq) & (freq <= 3))[0]
		theta_index = np.where((3 <= freq) & (freq <= 14))[0]
		beta_index = np.where((14 <= freq) & (freq <= 30))[0]
		gamma_index = np.where((30 <= freq) & (freq <= 100))[0]

		delta_amp = sum(Amp[np.min(delta_index) : np.max(delta_index) + 1])
		theta_amp = sum(Amp[np.min(theta_index) : np.max(theta_index) + 1])
		beta_amp = sum(Amp[np.min(beta_index) : np.max(beta_index) + 1])
		gamma_amp = sum(Amp[np.min(gamma_index) : np.max(gamma_index) + 1])

		d_amp.append(delta_amp)
		t_amp.append(theta_amp)
		b_amp.append(beta_amp)
		g_amp.append(gamma_amp)
		
		
		
		
	#calculate mean and SD
	d_mean = np.mean(d_amp)
	t_mean = np.mean(t_amp)
	b_mean = np.mean(b_amp)
	g_mean = np.mean(g_amp)

	d_std = np.std(d_amp)
	t_std = np.std(t_amp)
	b_std = np.std(b_amp)
	g_std = np.std(g_amp)
	

	
	# depict bar graph
	fig, ax = plt.subplots()
	colors = ["gray", "gray", "gray", "gray"]
	x = np.arange(4)
	label = np.array(["δ(delta)", "Θ(theta)", "β(beta)", "γ(gamma)"])
	error_bar_set = dict(lw = 1, capthick = 1, capsize = 20)
	
	y = np.array([d_mean, t_mean, b_mean, g_mean])
	e = np.array([d_std, t_std, b_std, g_std])
	
	plt.bar(x, y, 
	        yerr = e, 
	        tick_label = label,
	        error_kw = error_bar_set,
	        align = "center",
	        color = colors, 
	        edgecolor = "black")
	
	
	y_height = (max(y) + max(e)) * 1.2   # y_axis limit
	plt.ylim(0, y_height)
	
	plt.gca().spines['right'].set_visible(False)
	plt.gca().spines['top'].set_visible(False)
	
	plt.title(f"Baseline n = {n}", size = 40,  y = 1.0)
	plt.ylabel("Amplitude (a.u)", size = 18)
	plt.tick_params(labelsize = 18)  # font size of tick
	plt.savefig(f"./tmp/FFT/FFTn{n}.svg", facecolor = "white", edgecolor = "coral")
	plt.savefig(f"./tmp/FFT/FFTn{n}.png", facecolor = "white", edgecolor = "coral")
	#plt.show()
	plt.close()
	
	
	with open(f"./tmp/FFT/paramFFTn{n}.csv", "w", newline = "") as f:
		csv.writer(f).writerow(y)  # mean
		csv.writer(f).writerow(e)  #+- SD











def FFT_stim():
	""" + or - stim pattern into MS three types cells.  Bar graph title is delta or theta or beta or gamma, and x-axis is (+, -, +)etc stim pattern. """

	n = 50  # nums of simualtion in one stim pattern 
	stim_pattern = 8  # 8 pattern
	loop = n * stim_pattern  # basic 400  (n = 50 loop simualtion × 8 stim pattern) 
	
	"""
	(Glu, GABA, ACh) = ( , , ) stim pattern
	LFP1.csv (-, -, -)  LFP2.csv (-, +, -)  LFP3.csv (-, -, +)  LFP4.csv (-, +, +)  LFP5.csv (+, -, -)  LFP6.csv (+, +, -)  LFP7.csv (+, -, +)  LFP8.csv (+, +, +) ......
	"""

	import matplotlib.pyplot as plt
	import numpy as np
	from scipy import signal
	import scipy.stats as stats
	import csv
	from statsmodels.sandbox.stats.multicomp import multipletests

	delta_amp_list = [[] for i in range(stim_pattern)]
	theta_amp_list = [[] for i in range(stim_pattern)]
	beta_amp_list = [[] for i in range(stim_pattern)]
	gamma_amp_list = [[] for i in range(stim_pattern)]

	for id in range(1, loop + 1):
		V_csv = np.loadtxt(f'./tmp/LFP/LFP{id}.csv', delimiter=',')

		tv = V_csv[0][10000:]                  # time    [tstart(NEURON) / h.dt(NEURON) :]
		LFP = V_csv[1][10000:]

		#print(f"{len(LFP) = }")

		N = 2 ** 13                    # number of sample      N should be 2 ** x    and    N < len(LFP)
		dt = 0.0001                    # Sampling time [s]     h.dt(NEURON) / 1000
		fn = 1/(dt * 2)                # Nyquist frequency

		#print(f"{N = }")

		LFP = LFP[:N]

		# anti aliasing filter (low pass filter)
		fp = 4500                      
		fs = 5000                     
		gpass = 1                     
		gstop = 40                     

		Wp = fp/fn                     
		Ws = fs/fn


		Nn, Wn = signal.buttord(Wp, Ws, gpass, gstop)
		Nn = 3                                                    # Nn is Order of Butterworth filter.
		b1, a1 = signal.butter(Nn, Wn, "low")
		LFP_after_filter = signal.filtfilt(b1, a1, LFP)

		# window function process
		window_func = signal.hann(N)
		LFP_after_window = LFP_after_filter * window_func


		# FFT
		F = np.fft.fft(LFP_after_window)            
		freq = np.fft.fftfreq(N, d=dt)     
		Amp = np.abs(F/(N/2))       

		# record amplitude of each frequency zone
		freq = freq[1:int(N/2)]
		Amp = Amp[1:int(N/2)]
		
		delta_index = np.where((1 <= freq) & (freq <= 3))[0]
		theta_index = np.where((3 <= freq) & (freq <= 14))[0]
		beta_index = np.where((14 <= freq) & (freq <= 30))[0]
		gamma_index = np.where((30 <= freq) & (freq <= 100))[0]

		delta_amp = sum(Amp[np.min(delta_index) : np.max(delta_index) + 1])
		theta_amp = sum(Amp[np.min(theta_index) : np.max(theta_index) + 1])
		beta_amp = sum(Amp[np.min(beta_index) : np.max(beta_index) + 1])
		gamma_amp = sum(Amp[np.min(gamma_index) : np.max(gamma_index) + 1])
		
		# save each frequnency Amplitude in each stim pattern
		delta_amp_list[(id - 1) % stim_pattern].append(delta_amp)
		theta_amp_list[(id - 1) % stim_pattern].append(theta_amp)
		beta_amp_list[(id - 1) % stim_pattern].append(beta_amp)
		gamma_amp_list[(id - 1) % stim_pattern].append(gamma_amp)






	#calculate mean and SD

	delta_mean = [np.mean(delta_amp_list[i]) for i in range(stim_pattern)]
	theta_mean = [np.mean(theta_amp_list[i]) for i in range(stim_pattern)]
	beta_mean = [np.mean(beta_amp_list[i]) for i in range(stim_pattern)]
	gamma_mean = [np.mean(gamma_amp_list[i]) for i in range(stim_pattern)]

	delta_std = [np.std(delta_amp_list[i]) for i in range(stim_pattern)]
	theta_std = [np.std(theta_amp_list[i]) for i in range(stim_pattern)]
	beta_std = [np.std(beta_amp_list[i]) for i in range(stim_pattern)]
	gamma_std = [np.std(gamma_amp_list[i]) for i in range(stim_pattern)]
	
	error_bar_set = dict(lw = 1, capthick = 1, capsize = 20)
	
	
	# t-test and bonferroni
	p_value_delta = []
	p_value_theta = []
	p_value_beta = []
	p_value_gamma = []

	t_value_delta = []
	t_value_theta = []
	t_value_beta = []
	t_value_gamma = []
	
	free_delta = []  # degree of freedom
	free_theta = []
	free_beta = []
	free_gamma = []
	
	def t_test(p_value_list, t_value_list, free, F_amp_list):
		for i in range(1, stim_pattern):
			p_value_list.append(stats.ttest_ind(F_amp_list[0], F_amp_list[i])[1])
			t_value_list.append(stats.ttest_ind(F_amp_list[0], F_amp_list[i])[0])
			free.append(len(F_amp_list[0]) + len(F_amp_list[i]) - 2)
			
	
	def bonferroni(p_value_list):
		result = multipletests(p_value_list, method = "bonferroni")
		return result[1]  # this is np.array consisted of p-value(after bonferroni)
		
	t_test(p_value_delta, t_value_delta, free_delta, delta_amp_list)
	t_test(p_value_theta, t_value_theta, free_theta, theta_amp_list)
	t_test(p_value_beta, t_value_beta, free_beta, beta_amp_list)
	t_test(p_value_gamma, t_value_gamma, free_gamma, gamma_amp_list)
	
	p_delta_bon = bonferroni(p_value_delta)    # p-value of after bonferroni test (delta) 
	p_theta_bon = bonferroni(p_value_theta)
	p_beta_bon = bonferroni(p_value_beta)
	p_gamma_bon = bonferroni(p_value_gamma)
	
	with open(f"./tmp/FFT/delta_p_t_free.csv", "w", newline = "") as f:
		csv.writer(f).writerow(p_delta_bon)
		csv.writer(f).writerow(t_value_delta)
		csv.writer(f).writerow(free_delta)
	with open(f"./tmp/FFT/theta_p_t_free.csv", "w", newline = "") as f:
		csv.writer(f).writerow(p_theta_bon)
		csv.writer(f).writerow(t_value_theta)
		csv.writer(f).writerow(free_theta)
	with open(f"./tmp/FFT/beta_p_t_free.csv", "w", newline = "") as f:
		csv.writer(f).writerow(p_beta_bon)
		csv.writer(f).writerow(t_value_beta)
		csv.writer(f).writerow(free_beta)
	with open(f"./tmp/FFT/gamma_p_t_free.csv", "w", newline = "") as f:
		csv.writer(f).writerow(p_gamma_bon)
		csv.writer(f).writerow(t_value_gamma)
		csv.writer(f).writerow(free_gamma)




	
	# prepare * mark according to p-value
	def prepare_mark(p_value_list):
		mark = []
		for p in p_value_list:
			if p <= 0.001:
				mark.append("*\n*\n*")
			elif p <= 0.01:
				mark.append("*\n*")
			elif p <= 0.05:
				mark.append("*")
			else:
				mark.append("")
		
		return mark
	
	mark_d = prepare_mark(p_delta_bon)
	mark_t = prepare_mark(p_theta_bon)
	mark_b = prepare_mark(p_beta_bon)
	mark_g = prepare_mark(p_gamma_bon)




	# depict bar graph
	def depict_bar(mean, std, filename, mark):
		fig, ax = plt.subplots()
		colors = ["white", "gray", "gray","gray","gray","gray","gray","gray"]
		x = np.arange(stim_pattern)
		label = np.array(["-\n-\n-", "-\n+\n-", "-\n-\n+", "-\n+\n+", "+\n-\n-", "+\n+\n-", "+\n-\n+", "+\n+\n+"])
		ax.text(-0.1, -0.02, "Glu\nGABA\nACh", verticalalignment='top', transform=ax.transAxes)
		
		y = np.array([mean[i] for i in range(stim_pattern)])
		e = np.array([std[i] for i in range(stim_pattern)])
		plt.bar(x, y, 
		        yerr = e, 
		        tick_label = label,
		        error_kw = error_bar_set,
		        align = "center",
		        color = colors,
		        edgecolor = "black")
		
		
		loc_x = 0.95   # location of * mark
		loc_y = (max(y) + max(e)) * 1.025   # location of * mark
		for m in mark:
			plt.text(loc_x, loc_y, m)
			loc_x += 1
		
		y_height = (max(y) + max(e)) * 1.2   # y_axis limit
		plt.ylim(0, y_height)
		
		plt.gca().spines['right'].set_visible(False)
		plt.gca().spines['top'].set_visible(False)
		
		plt.title(f"{filename}", size = 40, y = 1.0)
		plt.ylabel("Amplitude (a.u)", size = 18)
		plt.savefig(f"./tmp/FFT/HPC_FFT_{filename}.png", facecolor = "white", edgecolor = "coral")
		plt.savefig(f"./tmp/FFT/HPC_FFT_{filename}.svg", facecolor = "white", edgecolor = "coral")
		#plt.show()
		plt.close()

		with open(f"./tmp/FFT/meanSD{filename}.csv", "w", newline = "") as f:
			csv.writer(f).writerow(y)
			csv.writer(f).writerow(e)


	depict_bar(delta_mean, delta_std, "delta", mark_d)
	depict_bar(theta_mean, theta_std, "theta", mark_t)
	depict_bar(beta_mean, beta_std, "beta", mark_b)
	depict_bar(gamma_mean, gamma_std, "gamma", mark_g)











def FFT_withoutProj():
	""" + or - projection pattern from MS into HPC.  Bar graph title is delta or theta or beta or gamma, and x-axis is (+, -, +)etc projection pattern. """

	n = 50  # nums of simualtion in one proj pattern 
	proj_pattern = 8  # 8 pattern
	loop = n * proj_pattern  # basic 400  (n = 50 loop simualtion × 8 proj pattern) 
	
	"""
	(Glu, GABA, ACh) = ( , , ) proj pattern
	LFP1.csv (+, +, +)  LFP2.csv (+, -, +)  LFP3.csv (+, +, -)  LFP4.csv (+, -, -)  LFP5.csv (-, +, +)  LFP6.csv (-, -, +)  LFP7.csv (-, +, -)  LFP8.csv (-, -, -) ......
	"""

	import matplotlib.pyplot as plt
	import numpy as np
	from scipy import signal
	import scipy.stats as stats
	import csv
	from statsmodels.sandbox.stats.multicomp import multipletests

	delta_amp_list = [[] for i in range(proj_pattern)]
	theta_amp_list = [[] for i in range(proj_pattern)]
	beta_amp_list = [[] for i in range(proj_pattern)]
	gamma_amp_list = [[] for i in range(proj_pattern)]

	for id in range(1, loop + 1):
		V_csv = np.loadtxt(f'./tmp/LFP/LFP{id}.csv', delimiter=',')

		tv = V_csv[0][10000:]                  # time    [tstart(NEURON) / h.dt(NEURON) :]
		LFP = V_csv[1][10000:]

		#print(f"{len(LFP) = }")

		N = 2 ** 13                    # number of sample      N should be 2 ** x    and    N < len(LFP)
		dt = 0.0001                    # Sampling time [s]     h.dt(NEURON) / 1000
		fn = 1/(dt * 2)                # Nyquist frequency

		#print(f"{N = }")

		LFP = LFP[:N]

		# anti aliasing filter (low pass filter)
		fp = 4500                      
		fs = 5000                     
		gpass = 1                     
		gstop = 40                     

		Wp = fp/fn                     
		Ws = fs/fn


		Nn, Wn = signal.buttord(Wp, Ws, gpass, gstop)
		Nn = 3                                                    # Nn is Order of Butterworth filter.
		b1, a1 = signal.butter(Nn, Wn, "low")
		LFP_after_filter = signal.filtfilt(b1, a1, LFP)

		# window function process
		window_func = signal.hann(N)
		LFP_after_window = LFP_after_filter * window_func


		# FFT
		F = np.fft.fft(LFP_after_window)            
		freq = np.fft.fftfreq(N, d=dt)     
		Amp = np.abs(F/(N/2))       

		# record amplitude of each frequency zone
		freq = freq[1:int(N/2)]
		Amp = Amp[1:int(N/2)]
		
		delta_index = np.where((1 <= freq) & (freq <= 3))[0]
		theta_index = np.where((3 <= freq) & (freq <= 14))[0]
		beta_index = np.where((14 <= freq) & (freq <= 30))[0]
		gamma_index = np.where((30 <= freq) & (freq <= 100))[0]

		delta_amp = sum(Amp[np.min(delta_index) : np.max(delta_index) + 1])
		theta_amp = sum(Amp[np.min(theta_index) : np.max(theta_index) + 1])
		beta_amp = sum(Amp[np.min(beta_index) : np.max(beta_index) + 1])
		gamma_amp = sum(Amp[np.min(gamma_index) : np.max(gamma_index) + 1])
		
		# save each frequnency Amplitude in each proj pattern
		delta_amp_list[(id - 1) % proj_pattern].append(delta_amp)
		theta_amp_list[(id - 1) % proj_pattern].append(theta_amp)
		beta_amp_list[(id - 1) % proj_pattern].append(beta_amp)
		gamma_amp_list[(id - 1) % proj_pattern].append(gamma_amp)






	#calculate mean and SD

	delta_mean = [np.mean(delta_amp_list[i]) for i in range(proj_pattern)]
	theta_mean = [np.mean(theta_amp_list[i]) for i in range(proj_pattern)]
	beta_mean = [np.mean(beta_amp_list[i]) for i in range(proj_pattern)]
	gamma_mean = [np.mean(gamma_amp_list[i]) for i in range(proj_pattern)]

	delta_std = [np.std(delta_amp_list[i]) for i in range(proj_pattern)]
	theta_std = [np.std(theta_amp_list[i]) for i in range(proj_pattern)]
	beta_std = [np.std(beta_amp_list[i]) for i in range(proj_pattern)]
	gamma_std = [np.std(gamma_amp_list[i]) for i in range(proj_pattern)]
	
	error_bar_set = dict(lw = 1, capthick = 1, capsize = 20)
	
	
	# t-test and bonferroni
	p_value_delta = []
	p_value_theta = []
	p_value_beta = []
	p_value_gamma = []

	t_value_delta = []
	t_value_theta = []
	t_value_beta = []
	t_value_gamma = []
	
	free_delta = []  # degree of freedom
	free_theta = []
	free_beta = []
	free_gamma = []
	
	def t_test(p_value_list, t_value_list, free, F_amp_list):
		for i in range(1, proj_pattern):
			p_value_list.append(stats.ttest_ind(F_amp_list[0], F_amp_list[i])[1])
			t_value_list.append(stats.ttest_ind(F_amp_list[0], F_amp_list[i])[0])
			free.append(len(F_amp_list[0]) + len(F_amp_list[i]) - 2)
			
	
	def bonferroni(p_value_list):
		result = multipletests(p_value_list, method = "bonferroni")
		return result[1]  # this is np.array consisted of p-value(after bonferroni)
		
	t_test(p_value_delta, t_value_delta, free_delta, delta_amp_list)
	t_test(p_value_theta, t_value_theta, free_theta, theta_amp_list)
	t_test(p_value_beta, t_value_beta, free_beta, beta_amp_list)
	t_test(p_value_gamma, t_value_gamma, free_gamma, gamma_amp_list)
	
	p_delta_bon = bonferroni(p_value_delta)    # p-value of after bonferroni test (delta) 
	p_theta_bon = bonferroni(p_value_theta)
	p_beta_bon = bonferroni(p_value_beta)
	p_gamma_bon = bonferroni(p_value_gamma)
	
	with open(f"./tmp/FFT/delta_p_t_free.csv", "w", newline = "") as f:
		csv.writer(f).writerow(p_delta_bon)
		csv.writer(f).writerow(t_value_delta)
		csv.writer(f).writerow(free_delta)
	with open(f"./tmp/FFT/theta_p_t_free.csv", "w", newline = "") as f:
		csv.writer(f).writerow(p_theta_bon)
		csv.writer(f).writerow(t_value_theta)
		csv.writer(f).writerow(free_theta)
	with open(f"./tmp/FFT/beta_p_t_free.csv", "w", newline = "") as f:
		csv.writer(f).writerow(p_beta_bon)
		csv.writer(f).writerow(t_value_beta)
		csv.writer(f).writerow(free_beta)
	with open(f"./tmp/FFT/gamma_p_t_free.csv", "w", newline = "") as f:
		csv.writer(f).writerow(p_gamma_bon)
		csv.writer(f).writerow(t_value_gamma)
		csv.writer(f).writerow(free_gamma)




	
	# prepare * mark according to p-value
	def prepare_mark(p_value_list):
		mark = []
		for p in p_value_list:
			if p <= 0.001:
				mark.append("*\n*\n*")
			elif p <= 0.01:
				mark.append("*\n*")
			elif p <= 0.05:
				mark.append("*")
			else:
				mark.append("")
		
		return mark
	
	mark_d = prepare_mark(p_delta_bon)
	mark_t = prepare_mark(p_theta_bon)
	mark_b = prepare_mark(p_beta_bon)
	mark_g = prepare_mark(p_gamma_bon)




	# depict bar graph
	def depict_bar(mean, std, filename, mark):
		fig, ax = plt.subplots()
		colors = ["white", "gray", "gray","gray","gray","gray","gray","gray"]
		x = np.arange(proj_pattern)
		label = np.array(["+\n+\n+", "+\n-\n+", "+\n+\n-", "+\n-\n-", "-\n+\n+", "-\n-\n+", "-\n+\n-", "-\n-\n-"])
		ax.text(-0.1, -0.02, "Glu\nGABA\nACh", verticalalignment='top', transform=ax.transAxes)
		
		y = np.array([mean[i] for i in range(proj_pattern)])
		e = np.array([std[i] for i in range(proj_pattern)])
		plt.bar(x, y, 
		        yerr = e, 
		        tick_label = label,
		        error_kw = error_bar_set,
		        align = "center",
		        color = colors,
		        edgecolor = "black")
		
		
		loc_x = 0.95   # location of * mark
		loc_y = (max(y) + max(e)) * 1.025   # location of * mark
		for m in mark:
			plt.text(loc_x, loc_y, m)
			loc_x += 1
		
		y_height = (max(y) + max(e)) * 1.2   # y_axis limit
		plt.ylim(0, y_height)
		
		plt.gca().spines['right'].set_visible(False)
		plt.gca().spines['top'].set_visible(False)
		
		plt.title(f"{filename}", size = 40, y = 1.0)
		plt.ylabel("Amplitude (a.u)", size = 18)
		plt.savefig(f"./tmp/FFT/HPC_FFT_{filename}.png", facecolor = "white", edgecolor = "coral")
		plt.savefig(f"./tmp/FFT/HPC_FFT_{filename}.svg", facecolor = "white", edgecolor = "coral")
		#plt.show()
		plt.close()

		with open(f"./tmp/FFT/meanSD{filename}.csv", "w", newline = "") as f:
			csv.writer(f).writerow(y)
			csv.writer(f).writerow(e)


	depict_bar(delta_mean, delta_std, "delta", mark_d)
	depict_bar(theta_mean, theta_std, "theta", mark_t)
	depict_bar(beta_mean, beta_std, "beta", mark_b)
	depict_bar(gamma_mean, gamma_std, "gamma", mark_g)








def FFT_VariousDelay():

	loop = 50

	import matplotlib.pyplot as plt
	import numpy as np
	from scipy import signal
	import scipy.stats as stats
	import csv
	from statsmodels.sandbox.stats.multicomp import multipletests

	delta_amp_list = [[] for i in range(8)]
	theta_amp_list = [[] for i in range(8)]
	beta_amp_list = [[] for i in range(8)]
	gamma_amp_list = [[] for i in range(8)]

	# CL +++ (delay 10ms - 70ms)
	for id in range(1, loop + 1):
		
		for delay in range(10, 80, 10):
			V_csv = np.loadtxt(f'./tmp/LFP/CLdelay{delay}/LFP{id}.csv', delimiter=',')

			tv = V_csv[0][10000:]                  # time    [tstart(NEURON) / h.dt(NEURON) :]
			LFP = V_csv[1][10000:]

			#print(f"{len(LFP) = }")

			N = 2 ** 13                    # number of sample      N should be 2 ** x    and    N < len(LFP)
			dt = 0.0001                    # Sampling time [s]     h.dt(NEURON) / 1000
			fn = 1/(dt * 2)                # Nyquist frequency

			#print(f"{N = }")

			LFP = LFP[:N]

			# anti aliasing filter (low pass filter)
			fp = 4500                      
			fs = 5000                     
			gpass = 1                     
			gstop = 40                     

			Wp = fp/fn                     
			Ws = fs/fn


			Nn, Wn = signal.buttord(Wp, Ws, gpass, gstop)
			Nn = 3                                                    # Nn is Order of Butterworth filter.
			b1, a1 = signal.butter(Nn, Wn, "low")
			LFP_after_filter = signal.filtfilt(b1, a1, LFP)

			# window function process
			window_func = signal.hann(N)
			LFP_after_window = LFP_after_filter * window_func


			# FFT
			F = np.fft.fft(LFP_after_window)            
			freq = np.fft.fftfreq(N, d=dt)     
			Amp = np.abs(F/(N/2))       

			# record amplitude of each frequency zone
			freq = freq[1:int(N/2)]
			Amp = Amp[1:int(N/2)]
			
			delta_index = np.where((1 <= freq) & (freq <= 3))[0]
			theta_index = np.where((3 <= freq) & (freq <= 14))[0]
			beta_index = np.where((14 <= freq) & (freq <= 30))[0]
			gamma_index = np.where((30 <= freq) & (freq <= 100))[0]

			delta_amp = sum(Amp[np.min(delta_index) : np.max(delta_index) + 1])
			theta_amp = sum(Amp[np.min(theta_index) : np.max(theta_index) + 1])
			beta_amp = sum(Amp[np.min(beta_index) : np.max(beta_index) + 1])
			gamma_amp = sum(Amp[np.min(gamma_index) : np.max(gamma_index) + 1])
			
			delta_amp_list[delay // 10].append(delta_amp)
			theta_amp_list[delay // 10].append(theta_amp)
			beta_amp_list[delay // 10].append(beta_amp)
			gamma_amp_list[delay // 10].append(gamma_amp)

	# CL off (---)
	for id in range(1, loop + 1):
		
		V_csv = np.loadtxt(f'./tmp/LFP/CLoff/LFP{id}.csv', delimiter=',')

		tv = V_csv[0][10000:]                  # time    [tstart(NEURON) / h.dt(NEURON) :]
		LFP = V_csv[1][10000:]

		#print(f"{len(LFP) = }")

		N = 2 ** 13                    # number of sample      N should be 2 ** x    and    N < len(LFP)
		dt = 0.0001                    # Sampling time [s]     h.dt(NEURON) / 1000
		fn = 1/(dt * 2)                # Nyquist frequency

		#print(f"{N = }")

		LFP = LFP[:N]

		# anti aliasing filter (low pass filter)
		fp = 4500                      
		fs = 5000                     
		gpass = 1                     
		gstop = 40                     

		Wp = fp/fn                     
		Ws = fs/fn


		Nn, Wn = signal.buttord(Wp, Ws, gpass, gstop)
		Nn = 3                                                    # Nn is Order of Butterworth filter.
		b1, a1 = signal.butter(Nn, Wn, "low")
		LFP_after_filter = signal.filtfilt(b1, a1, LFP)

		# window function process
		window_func = signal.hann(N)
		LFP_after_window = LFP_after_filter * window_func


		# FFT
		F = np.fft.fft(LFP_after_window)            
		freq = np.fft.fftfreq(N, d=dt)     
		Amp = np.abs(F/(N/2))       

		# record amplitude of each frequency zone
		freq = freq[1:int(N/2)]
		Amp = Amp[1:int(N/2)]
		
		delta_index = np.where((1 <= freq) & (freq <= 3))[0]
		theta_index = np.where((3 <= freq) & (freq <= 14))[0]
		beta_index = np.where((14 <= freq) & (freq <= 30))[0]
		gamma_index = np.where((30 <= freq) & (freq <= 100))[0]

		delta_amp = sum(Amp[np.min(delta_index) : np.max(delta_index) + 1])
		theta_amp = sum(Amp[np.min(theta_index) : np.max(theta_index) + 1])
		beta_amp = sum(Amp[np.min(beta_index) : np.max(beta_index) + 1])
		gamma_amp = sum(Amp[np.min(gamma_index) : np.max(gamma_index) + 1])
		
		delta_amp_list[0].append(delta_amp)
		theta_amp_list[0].append(theta_amp)
		beta_amp_list[0].append(beta_amp)
		gamma_amp_list[0].append(gamma_amp)



	#calculate mean and SD

	delta_mean = [np.mean(delta_amp_list[i]) for i in range(8)]
	theta_mean = [np.mean(theta_amp_list[i]) for i in range(8)]
	beta_mean = [np.mean(beta_amp_list[i]) for i in range(8)]
	gamma_mean = [np.mean(gamma_amp_list[i]) for i in range(8)]

	delta_std = [np.std(delta_amp_list[i]) for i in range(8)]
	theta_std = [np.std(theta_amp_list[i]) for i in range(8)]
	beta_std = [np.std(beta_amp_list[i]) for i in range(8)]
	gamma_std = [np.std(gamma_amp_list[i]) for i in range(8)]
	
	error_bar_set = dict(lw = 1, capthick = 1, capsize = 20)
	

	
	# t-test and bonferroni
	p_value_delta = []
	p_value_theta = []
	p_value_beta = []
	p_value_gamma = []

	t_value_delta = []
	t_value_theta = []
	t_value_beta = []
	t_value_gamma = []
	
	free_delta = []  # degree of freedom
	free_theta = []
	free_beta = []
	free_gamma = []
	
	def t_test(p_value_list, t_value_list, free, F_amp_list):
		for i in range(1, 8):
			p_value_list.append(stats.ttest_ind(F_amp_list[0], F_amp_list[i])[1])
			t_value_list.append(stats.ttest_ind(F_amp_list[0], F_amp_list[i])[0])
			free.append(len(F_amp_list[0]) + len(F_amp_list[i]) - 2)
			
	
	def bonferroni(p_value_list):
		result = multipletests(p_value_list, method = "bonferroni")
		return result[1]  # this is np.array consisted of p-value(after bonferroni)
		
	t_test(p_value_delta, t_value_delta, free_delta, delta_amp_list)
	t_test(p_value_theta, t_value_theta, free_theta, theta_amp_list)
	t_test(p_value_beta, t_value_beta, free_beta, beta_amp_list)
	t_test(p_value_gamma, t_value_gamma, free_gamma, gamma_amp_list)
	
	p_delta_bon = bonferroni(p_value_delta)    # p-value of after bonferroni test (delta) 
	p_theta_bon = bonferroni(p_value_theta)
	p_beta_bon = bonferroni(p_value_beta)
	p_gamma_bon = bonferroni(p_value_gamma)
	
	with open(f"./tmp/FFT/CL_variousDelay_delta_ttest.csv", "w", newline = "") as f:
		csv.writer(f).writerow(p_delta_bon)
		csv.writer(f).writerow(t_value_delta)
		csv.writer(f).writerow(free_delta)
	with open(f"./tmp/FFT/CL_variousDelay_theta_ttest.csv", "w", newline = "") as f:
		csv.writer(f).writerow(p_theta_bon)
		csv.writer(f).writerow(t_value_theta)
		csv.writer(f).writerow(free_theta)
	with open(f"./tmp/FFT/CL_variousDelay_beta_ttest.csv", "w", newline = "") as f:
		csv.writer(f).writerow(p_beta_bon)
		csv.writer(f).writerow(t_value_beta)
		csv.writer(f).writerow(free_beta)
	with open(f"./tmp/FFT/CL_variousDelay_gamma_ttest.csv", "w", newline = "") as f:
		csv.writer(f).writerow(p_gamma_bon)
		csv.writer(f).writerow(t_value_gamma)
		csv.writer(f).writerow(free_gamma)


	
	# prepare * mark according to p-value
	def prepare_mark(p_value_list):
		mark = []
		for p in p_value_list:
			if p <= 0.001:
				mark.append("*\n*\n*")
			elif p <= 0.01:
				mark.append("*\n*")
			elif p <= 0.05:
				mark.append("*")
			else:
				mark.append("")
		
		return mark
	
	mark_d = prepare_mark(p_delta_bon)
	mark_t = prepare_mark(p_theta_bon)
	mark_b = prepare_mark(p_beta_bon)
	mark_g = prepare_mark(p_gamma_bon)




	# depict bar graph
	def depict_bar(mean, std, filename, mark):
		fig, ax = plt.subplots()
		x = np.arange(8)
		label = np.array(["OFF\n---", "10\n+++", "20\n+++", "30\n+++\n delay (ms)", "40\n+++", "50\n+++", "60\n+++", "70\n+++"])
		
		y = np.array([mean[i] for i in range(8)])
		e = np.array([std[i] for i in range(8)])
		plt.bar(x, y, 
		        yerr = e, 
		        tick_label = label,
		        error_kw = error_bar_set,
		        align = "center",
		        color = ["white", "gray","gray","gray","gray","gray","gray","gray"],
		        edgecolor = "black")
		
		
		loc_x = 0.95   # location of * mark
		loc_y = (max(y) + max(e)) * 1.025   # location of * mark
		for m in mark:
			plt.text(loc_x, loc_y, m)
			loc_x += 1
		
		y_height = (max(y) + max(e)) * 1.2   # y_axis limit
		plt.ylim(0, y_height)
		
		plt.gca().spines['right'].set_visible(False)
		plt.gca().spines['top'].set_visible(False)
		
		plt.title(f"Closed-loop", size = 10, y = 1.0)
		plt.ylabel("Amplitude (a.u)", size = 10)
		plt.savefig(f"./tmp/FFT/CL_variousDelay_FFT_{filename}.svg", facecolor = "white", edgecolor = "coral")
		plt.savefig(f"./tmp/FFT/CL_variousDelay_FFT_{filename}.png", facecolor = "white", edgecolor = "coral")
		#plt.show()
		plt.close()
		
		
		with open(f"./tmp/FFT/CL_variousDelay_{filename}_meanSD.csv", "w", newline = "") as f:
			csv.writer(f).writerow(y)
			csv.writer(f).writerow(e)
		
		
		
	depict_bar(delta_mean, delta_std, "delta", mark_d)
	depict_bar(theta_mean, theta_std, "theta", mark_t)
	depict_bar(beta_mean, beta_std, "beta", mark_b)
	depict_bar(gamma_mean, gamma_std, "gamma", mark_g)



