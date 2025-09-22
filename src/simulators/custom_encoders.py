import numpy as np
from config.simulator_config import T, DT, TAU_MEM, V_REST, V_THRESH, V_RESET, REFRACTORY

def encode_rate_to_spikes(img, timesteps=T):
    """
    Encode image intensities to spike trains using rate coding.
    """
    x = img.astype(float)
    if x.max() > 1.0:
        x = x / x.max()
    spikes = np.random.rand(timesteps, x.size) < x[np.newaxis, :]
    return spikes.astype(np.float32)  # shape (T, n_features)

def lif_simulate(spike_trains, tau=TAU_MEM, dt=DT, v_rest=V_REST, v_thresh=V_THRESH, v_reset=V_RESET, refractory_steps=REFRACTORY):
    """
    Simulate Leaky Integrate-and-Fire neuron.
    """
    T, N = spike_trains.shape
    v = np.zeros(N) + v_rest
    refr = np.zeros(N, dtype=int)
    spike_counts = np.zeros(N, dtype=int)
    for t in range(T):
        inp = spike_trains[t]
        refr = np.maximum(0, refr - 1)
        not_refr = refr == 0
        dv = (-v + inp) * (dt / tau)
        v = v + dv * not_refr.astype(float)
        fired = v >= v_thresh
        if fired.any():
            spike_counts += fired.astype(int)
            v[fired] = v_reset
            refr[fired] = refractory_steps
    return spike_counts

def build_snn_features(X, timesteps=T):
    """
    Build SNN features for dataset X.
    """
    N, D = X.shape
    features = np.zeros((N, D), dtype=np.int32)
    for i in range(N):
        spikes = encode_rate_to_spikes(X[i], timesteps=timesteps)
        counts = lif_simulate(spikes)
        features[i] = counts
    return features