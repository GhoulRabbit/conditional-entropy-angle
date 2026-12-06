"""Compute the sharp constants and test extremal directions. Python 3 and NumPy."""
import math
import numpy as np


def candidates(d, center):
    uniform = np.full(d, 1.0/d)
    spectra = [uniform]
    k = (d-1) * math.exp(-2*(center+1))
    if k <= 0.25:
        r = 2*k / (1 + math.sqrt(1-4*k))
        spectra.append(np.array([1-r] + [r/(d-1)]*(d-1)))
    return [(p, float(p @ (-np.log(p))), float(p @ ((-np.log(p)-center)**2)))
            for p in spectra]


def optimal(d):
    lo, hi = 0.0, math.log(d)
    for _ in range(75):
        c = (lo+hi)/2
        terms = candidates(d, c)
        _, h, _ = max(terms, key=lambda item: item[2])
        if c < h:
            lo = c
        else:
            hi = c
    c = (lo+hi)/2
    terms = candidates(d, c)
    upper = max(v for _, _, v in terms)
    active = sorted([item for item in terms if upper-item[2] < 1e-10],
                    key=lambda item: item[1])
    if len(active) == 1:
        joint = active[0][0][None, :]
    else:
        p, hp, _ = active[0]
        q, hq, _ = active[-1]
        w = (hq-c)/(hq-hp)
        assert 0 <= w <= 1
        joint = np.vstack([w*p, (1-w)*q])
    return c, upper, joint


def unconditioned(d):
    lo, hi = 0.0, 0.5
    for _ in range(80):
        r = (lo+hi)/2
        v = math.log((d-1)*(1-r)/r)
        if (1-2*r)*v > 2:
            lo = r
        else:
            hi = r
    return 2*math.sqrt(r*(1-r))*v


def entropy(joint):
    p = joint/joint.sum(axis=1, keepdims=True)
    return float(np.sum(joint*(-np.log(p))))


def main():
    rng = np.random.default_rng(281206)
    residuals = []
    derivative_errors = []
    count = 0
    print("d    one_label     sharp         labels")
    for d in (2, 3, 4, 8, 16, 32, 64, 128, 256):
        c, cap, joint = optimal(d)
        sharp = 2*math.sqrt(cap)
        p = joint/joint.sum(axis=1, keepdims=True)
        z = -np.log(p)
        h = entropy(joint)
        residuals.extend([abs(h-c), abs(np.sum(joint*(z-h)**2)-cap)])
        x = np.sqrt(joint)
        tangent = x*(z-h)/math.sqrt(cap)
        step = 1e-5
        x1 = x*math.cos(step)+tangent*math.sin(step)
        x2 = x*math.cos(step)-tangent*math.sin(step)
        slope = (entropy(x1**2)-entropy(x2**2))/(2*step)
        derivative_errors.append(abs(slope-sharp))
        assert abs(np.linalg.norm(tangent)-1) < 1e-10
        for _ in range(45):
            block = rng.dirichlet(np.full(d, 0.7), size=3)
            weights = rng.dirichlet(np.ones(3))
            random_joint = weights[:, None]*block
            values = -np.log(block)
            mu = (random_joint*values).sum()
            assert (random_joint*(values-mu)**2).sum() <= cap+1e-12
            count += 1
        # Independently scan the one-spike family at the dual center.
        for r in np.linspace(0.00001, (d-1)/d, 1001):
            value = (1-r)*(-math.log1p(-r)-c)**2+r*(math.log((d-1)/r)-c)**2
            assert value <= cap+1e-10
        print(f"{d:<4} {unconditioned(d):.8f}    {sharp:.8f}    {len(joint)}")
    assert max(residuals) < 1e-9 and max(derivative_errors) < 1e-7
    print(f"Primal-dual and mean residual: {max(residuals):.3e}.")
    print(f"Maximum central-difference slope error: {max(derivative_errors):.3e}.")
    print(f"{count} random three-label laws and 9,009 one-spike spectra checked.")


if __name__ == "__main__":
    main()
