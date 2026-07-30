## Leaky-Integrate-and-Fire Simulation based on Neuronal Dynamics Book
Neuronal Dynamics Reference: https://neuronaldynamics.epfl.ch/online/Ch1.S3.html

## Small Explanation
This simulation follows the book's model where sbthreshold dynamics (integrated with forward Euler), the threshold, and the reset are computed using the equations (Eq. 1.5, Eq. 1.12, Eq. 1.13).

The run() methodes takes either a current array or a callable I(t), in order to drive it with constant, step, sinusoidal, or noisy input. In this example, we reproduce Fig. 1.9A, where normalized units 
(u_rest = 0, theta=1) with constant IO=1.5, giving perfectly regular firing (ISI = 10.99ms) since with constant input the trajectory always restarts from the same u_r and recharges identically each time. 

The simulation repeats these steps at each time step:

1. Read the current input `I`
2. Compute how the membrane potential changes 
3. Update the membrane using the Euler method
4. If the updated potential reaches or exceeds the threshold:
    - record the spike time
    - reset the potential to `u_reset`
5. Continue until the total simulation time `T` is reached

## Demo Figure
### Example 1: Discrete Step Current 
![LIF simulation - Discrete](assets/lif_demo.png)

### Example 2: Heaviside Step Current 
![LIF simulation - Heaviside](assets/heaviside_demo.png)

### Example 3: Sinusoidal Step Current 
![LIF simulation - Sinusoidal](assets/sinusoidal_demo.png)

## Run
```console
$ py discrete_time.py
$ py heaviside.py
$ py sinusoidal.py
```
