import math

class LIF:
    def __init__(self, tau_m, R, u_rest, theta, u_reset, dt):
        self.tau_m = tau_m
        self.R = R
        self.u_rest = u_rest
        self.u_reset = u_reset
        self.theta = theta
        self.dt = dt

    def run(self, I, T, u0=None):
        """
        I_t: a sequence of current values sampled at dt 
        T: total simulation time 
        u0: initial membrane potential (u_rest)
        """
        n_steps = int(round(T / self.dt))
        t = [n * self.dt for n in range(n_steps + 1)]

        if callable(I):
            I_t = [I(tt) for tt in t]
        else:
            I_t = list(I)
            if len(I_t) < n_steps + 1:
                last = I_t[-1] if I_t else 0.0
                I_t = I_t + [last] * (n_steps + 1 - len(I_t))

        u = [0.0] * (n_steps + 1)
        u[0] = self.u_rest if u0 is None else u0
        spikes = []
        for n in range(n_steps):
            du = (-(u[n] - self.u_rest) + self.R * I_t[n]) * (self.dt / self.tau_m)
            u_next = u[n] + du

            if u_next >= self.theta:
                spikes.append(t[n + 1])
                u_next = self.u_reset
            u[n + 1] = u_next
        return t, u, spikes

