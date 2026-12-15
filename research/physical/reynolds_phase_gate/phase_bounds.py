"""Fictional integer-mm snow reservoir; never reads hydrology/held labels."""
from itertools import product
import json

def calculate(p, initial, end, loss, snow):
    """Analytic interval for liquid supply; phase affects attribution."""
    if not (0 <= snow[0] <= snow[1] <= p and initial >= 0 and
            0 <= end[0] <= end[1] and 0 <= loss[0] <= loss[1]):
        raise ValueError("invalid bounds")
    b0 = end[0] + loss[0]
    b1 = min(end[1] + loss[1], initial + snow[1])
    if b0 > b1:
        return None
    return [p + initial - b1, p + initial - b0]

def enumerate_states(p, initial, end, loss, snow):
    for solid, remainder, external in product(*(range(a, b + 1) for a, b in (snow, end, loss))):
        melt = initial + solid - remainder - external
        if melt >= 0:
            yield (p - solid + melt, p - solid, melt, solid, remainder, external)

def scale(bounds):
    return tuple((lo, hi) for lo in range(bounds + 1) for hi in range(lo, bounds + 1))

def main():
    checked = 0
    for p, s0, ends, losses in product(range(5), range(5), scale(6), scale(3)):
        for snow in scale(p):
            closed = calculate(p, s0, ends, losses, snow)
            values = [s[0] for s in enumerate_states(p, s0, ends, losses, snow)]
            brute = None if not values else [min(values), max(values)]
            if brute != closed:
                raise RuntimeError((p, s0, ends, losses, snow, brute, closed))
            checked += 1
    fixtures = {
        "phase_unknown_no_SWE_end": (12, 30, (0, 42), (0, 0), (0, 12)),
        "precipitation_is_all_rain_no_SWE_end": (12, 30, (0, 42), (0, 0), (0, 0)),
        "exact_SWE_end_unknown_phase": (12, 30, (24, 24), (0, 0), (0, 12)),
        "exact_SWE_end_known_all_rain": (12, 30, (24, 24), (0, 0), (0, 0)),
        "uncertain_SWE_and_loss": (12, 30, (22, 26), (0, 2), (0, 12)),
        "contradictory_SWE_increase": (12, 30, (45, 48), (0, 2), (0, 12)),
    }
    inc = {}
    for name, args in fixtures.items():
        states = list(enumerate_states(*args))
        inc[name] = dict(liquid_mm=calculate(*args), n_integer_states=len(states),
                         min_liquid_state=min(states) if states else None,
                         max_liquid_state=max(states) if states else None)
    args = fixtures["exact_SWE_end_unknown_phase"]
    s = list(enumerate_states(*args))
    output = dict(grid_checks=checked, state_order=["liquid_mm","rain_mm","melt_mm","new_snow_mm","final_SWE_mm","loss_mm"],
                  cases=inc, same_total_opposite_phase=[max(s, key=lambda r:r[1]),min(s, key=lambda r:r[1])])
    print(json.dumps(output, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
