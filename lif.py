import math

class LIF:
    def __init__(self, tau_m, R, u_rest, theta, u_reset, dt):
        """
        tau_m   = membrane time constant (how quickly the voltage changes)
        R       = membrane resistance
        u_rest  = resting membrane potential 
        theta   = firing threshold
        u_reset = voltage after the neuron fires
        dt      = simulation time step
        """
        self.tau_m = tau_m
        self.R = R
        self.u_rest = u_rest
        self.theta = theta
        self.u_reset = u_reset
        self.dt = dt

    def run(self, I, T, u0=None):
        """
        I:  input current 
        T:  total simulation time 
        u0: initial membrane potential (u_rest)

        Returns:
        t:      list of simulation times
        u:      membrane potential at each time point
        spikes: times when the neuron fired
        """
        n_steps = int(round(T / self.dt))
        t = [n * self.dt for n in range(n_steps + 1)]

        I_t = list(I)
        if len(I_t) < n_steps + 1:
            last = I_t[-1] if I_t else 0.0
            I_t = I_t + [last] * (n_steps + 1 - len(I_t))

        u = [0.0] * (n_steps + 1)
        u[0] = self.u_rest if u0 is None else u0
        spikes = []
        for n in range(n_steps):
            # du = -(u - u_rest) + RI * (dt / tau_m)
            # du = (leak) + input x (time step)
            du = (-(u[n] - self.u_rest) + self.R * I_t[n]) * (self.dt / self.tau_m)
            u_next = u[n] + du

            if u_next >= self.theta:
                spikes.append(t[n + 1])
                u_next = self.u_reset
            u[n + 1] = u_next
        return t, u, spikes

