# =========================================================
#   SIMPLE OPTION VALUATION (BLACK–SCHOLES IMPLEMENTATION)
# =========================================================

import numpy as np
from scipy.stats import norm

print("Black–Scholes engine active")
print("---------------------------")

def black_scholes(S0, K, maturity, rate, vol, style="call"):
    """
    Computes the Black–Scholes value and Greeks for a vanilla option.
    Parameters:
        S0     : spot price
        K      : strike price
        maturity : time to expiry (in years)
        rate   : risk-free rate
        vol    : volatility (annualized)
        style  : 'call' or 'put'
    """

    # core terms
    tau = np.sqrt(maturity)
    d1 = (np.log(S0 / K) + (rate + 0.5 * vol**2) * maturity) / (vol * tau)
    d2 = d1 - vol * tau

    # pricing formulas
    if style.lower() == "call":
        val = S0 * norm.cdf(d1) - K * np.exp(-rate * maturity) * norm.cdf(d2)
        delta = norm.cdf(d1)
    else:
        val = K * np.exp(-rate * maturity) * norm.cdf(-d2) - S0 * norm.cdf(-d1)
        delta = -norm.cdf(-d1)

    # greeks
    gamma = norm.pdf(d1) / (S0 * vol * tau)
    vega = (S0 * norm.pdf(d1) * tau) * 0.01   # vega per 1% vol change

    return val, delta, gamma, vega


# Example run
call_val, dlt, gmm, veg = black_scholes(100, 100, 1.0, 0.05, 0.20, "call")

print(f"Call Value : {call_val:.4f}")
print(f"Delta      : {dlt:.4f}")
print(f"Gamma      : {gmm:.6f}")
print(f"Vega       : {veg:.3f}")
