def FFT():
	import matplotlib.pyplot as plt
	import numpy as np
	from scipy import signal


	V_csv = np.loadtxt(f'./tmp/LFP/LFP1.csv', delimiter=',')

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

	plt.title(f"Power Spectrum", y = 1.0)
	plt.ylabel("Amplitude (a.u)")
	plt.savefig(f"./tmp/FFT/HPC_FFT.png", facecolor = "white", edgecolor = "coral")
	#plt.show()
	plt.close()
