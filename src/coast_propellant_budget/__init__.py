from __future__ import annotations

import math
def solve(delta_v_m_s, exhaust_velocity_m_s):
    if delta_v_m_s<0 or exhaust_velocity_m_s<=0: raise ValueError("delta-v must be nonnegative and exhaust velocity positive")
    return 1-math.exp(-delta_v_m_s/exhaust_velocity_m_s)
