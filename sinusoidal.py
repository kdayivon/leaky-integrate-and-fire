from lif import LIF 
import matplotlib.pyplot as plt
import math

#neuron = LIF(10.0, 1.0, 0.0, 1.0, 0.2, 0.01)
neuron = LIF(
        tau_m=8.0, 
        R=10, 
        u_rest=-70, 
        theta=-50, 
        u_reset=-65, 
        refra_p=1,
        dt=0.1)
T = 100.0
n_steps = int(round(T/neuron.dt))
I = []

for n in range(n_steps + 1):
    t = n * neuron.dt
    I.append(2 + math.sin(2 * math.pi * t /10.0))
        
t, u, spikes = neuron.run(I, T)

fig, axes = plt.subplots(2, 1, figsize=(9, 6), sharex=True,
                          gridspec_kw={"height_ratios": [1, 3]})
 
# top: input current
axes[0].plot(t, I[:len(t)], color="tab:orange", lw=1.5)
axes[0].set_ylabel("Input current")
axes[0].set_xlabel("t[ms]")
axes[0].set_ylim(0.0, 4.0 * 1.3)
axes[0].set_title("Leaky Integrate-and-Fire neuron (Sinusoidal Step Current)")
 
# bottom: membrane potential, normalized by threshold as in Fig. 1.9A
axes[1].plot(t, u, color="tab:blue", lw=1.2, label=r"vm")
axes[1].axhline(neuron.theta, color="red", ls="--", lw=1, label=r"threshold $\vartheta$")
axes[1].set_xlabel("t[ms]")
axes[1].set_ylabel("Membrane voltage [mV]")
axes[1].legend(loc="lower right")
 
fig.tight_layout()
plt.show()
