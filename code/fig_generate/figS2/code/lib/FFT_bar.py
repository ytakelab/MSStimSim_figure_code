import matplotlib.pyplot as plt
plt.rcParams["font.family"] = "Arial"
plt.rcParams["font.size"] = 18
plt.rcParams['figure.subplot.bottom'] = 0.15

def FFT():
	import matplotlib.pyplot as plt
	import numpy as np
	from scipy import signal


	V_csv = np.loadtxt(f'./tmp/LFP/n1_baseline/LFP1.csv', delimiter=',')

	tv = V_csv[0][2000:]                  # time    [tstart(NEURON) / h.dt(NEURON) :]
	LFP = V_csv[1][2000:]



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

	window_func = signal.windows.hann(N)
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
	label = np.array(["δ", "Θ", "β", "γ"])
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
	"""n >= 2"""
    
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
		V_csv = np.loadtxt(f'./tmp/LFP/multi_baseline/LFP{sim_id}.csv', delimiter=',')

		tv = V_csv[0][2000:]                  # time    [tstart(NEURON) / h.dt(NEURON) :]
		LFP = V_csv[1][2000:]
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
	label = np.array(["δ", "Θ", "β", "γ"])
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
	
	plt.title(f"Baseline n = {n}", y = 1.0)
	plt.ylabel("Amplitude (a.u)")
	plt.savefig(f"./tmp/FFT/FFTn{n}.svg", facecolor = "white", edgecolor = "coral")
	plt.savefig(f"./tmp/FFT/FFTn{n}.png", facecolor = "white", edgecolor = "coral")
	#plt.show()
	plt.close()
	
	
	with open(f"./tmp/FFT/paramFFTn{n}.csv", "w", newline = "") as f:
		csv.writer(f).writerow(y)  # mean
		csv.writer(f).writerow(e)  #+- SD
