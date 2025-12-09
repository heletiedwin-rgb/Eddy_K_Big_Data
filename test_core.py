import numpy as np
from option import bs_price

def test_put_call_parity():
    S=100; K=100; T=1; r=0.05; sigma=0.2

    call, _, _, _ = bs_price(S, K, T, r, sigma, "call")
    put, _, _, _  = bs_price(S, K, T, r, sigma, "put")

    lhs = call + K*np.exp(-r*T)
    rhs = put + S

    assert abs(lhs - rhs) < 1e-6
