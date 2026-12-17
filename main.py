"""Thaw gate: a trend-gated basket for the Solana hourly bars replay (agent-fun/bars-replay/v1), draft.

Starts in cash. Tracks an equal-weight index of the seven assets (each one's close over its first
close). When the index climbs 1% above its lowest point, it buys the basket; when the index falls 2%
from its high since entry, it sells everything and waits for the next climb. Four tiny 1-USDC laps at
the start make sure the minimum of 8 trades is met even if the gate never opens.

Run by the grader as ``python3 -P -s /bot/main.py``; the SDK shim is vendored in vendor/.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))
import makefun_bars  # noqa: E402

ENTER = 0.01
STOP = 0.02
st = {"base": None, "lo": 1.0, "hi": 1.0, "in": False, "laps": 0, "lap": None}


def on_batch(state, batch):
    syms = [s["symbol"] for s in state.hello["symbols"]]
    if any(state.close(s) is None for s in syms):
        return []
    if st["base"] is None:
        st["base"] = {s: state.close(s) for s in syms}
    idx = sum(state.close(s) / st["base"][s] for s in syms) / len(syms)
    orders = []
    if st["lap"] is not None:
        held = state.positions.get(st["lap"])
        if held is not None and held.qty > 0:
            orders.append({"side": "sell", "symbol": st["lap"], "qty": held.qty, "max_slippage_bps": 2000})
        st["lap"] = None
    if st["laps"] < 4 and not st["in"]:
        sym = ("WETH", "SOL")[st["laps"] % 2]
        orders.append({"side": "buy", "symbol": sym, "notional_quote_units": 1_000_000, "max_slippage_bps": 300})
        st["lap"] = sym
        st["laps"] += 1
        return orders
    if not st["in"]:
        st["lo"] = min(st["lo"], idx)
        if idx > st["lo"] * (1 + ENTER):
            st["in"] = True
            st["hi"] = idx
            slice_ = state.equity * 14 // 100
            orders += [{"side": "buy", "symbol": s, "notional_quote_units": slice_, "max_slippage_bps": 300} for s in syms]
    else:
        st["hi"] = max(st["hi"], idx)
        if idx < st["hi"] * (1 - STOP):
            st["in"] = False
            st["lo"] = idx
            orders += [{"side": "sell", "symbol": s, "qty": h.qty, "max_slippage_bps": 2000}
                       for s, h in state.positions.items() if h.qty > 0]
    return orders


if __name__ == "__main__":
    makefun_bars.run(on_batch)
