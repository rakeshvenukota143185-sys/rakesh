import numpy as np
import matplotlib.pyplot as plt

def time_shift(sig, k):
    out = np.zeros_like(sig)
    if k > 0: out[k:] = sig[:-k]
    elif k < 0: out[:k] = sig[-k:]
    else: out = sig.copy()
    plt.stem(out); plt.title(f"Shift k={k}"); plt.show()
    return out

def time_scale(sig, k):
    if k > 1: out = sig[::k]
    elif k == 1: out = sig.copy()
    else: raise ValueError("k>=1 only")
    plt.stem(out); plt.title(f"Scale k={k}"); plt.show()
    return out

def pad(s1, s2):
    m = max(len(s1), len(s2))
    return np.pad(s1,(0,m-len(s1))), np.pad(s2,(0,m-len(s2)))

def signal_add(s1, s2):
    s1,s2 = pad(s1,s2); out = s1+s2
    plt.stem(out); plt.title("Addition"); plt.show(); return out

def signal_mul(s1, s2):
    s1,s2 = pad(s1,s2); out = s1*s2
    plt.stem(out); plt.title("Multiplication"); plt.show(); return out

# Example
x = np.array([1,2,3,4,5])
time_shift(x,2)
time_scale(x,2)
signal_add(x,[10,20,30])
signal_mul(x,[1,0,1,0,1])
