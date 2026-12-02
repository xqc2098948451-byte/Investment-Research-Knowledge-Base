"""Small, deterministic financial calculators. Rates are decimals, not percent points."""
import math
import statistics

def _finite(*values):
    if not all(isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) for x in values):
        raise ValueError("inputs must be finite numbers")

def _integer(n, minimum=1):
    if type(n) is not int or n < minimum:
        raise ValueError("invalid integer period")

def real_return(nominal, inflation):
    _finite(nominal, inflation)
    if inflation <= -1 or nominal < -1:
        raise ValueError("invalid return or inflation")
    return (1 + nominal) / (1 + inflation) - 1

def debt_ratio_next(debt_ratio, nominal_interest, nominal_growth, primary_surplus_ratio):
    """Debt/GDP; surplus is positive, ratio measured against ending GDP; no stock-flow adjustment."""
    _finite(debt_ratio, nominal_interest, nominal_growth, primary_surplus_ratio)
    if debt_ratio < 0 or nominal_growth <= -1:
        raise ValueError("invalid debt or GDP growth")
    return debt_ratio * (1 + nominal_interest) / (1 + nominal_growth) - primary_surplus_ratio

def population_share(total, group, total_change=0, group_change=0, years=0):
    """Amounts must use the same units; returned share is a decimal."""
    _finite(total, group, total_change, group_change)
    _integer(years, 0)
    t, g = total + total_change * years, group + group_change * years
    if total <= 0 or not 0 <= group <= total or t <= 0 or not 0 <= g <= t:
        raise ValueError("invalid population scenario")
    return g / t

def _cashflows(face, coupon_rate, years, frequency):
    _finite(face, coupon_rate)
    _integer(frequency)
    _integer(years)
    if face <= 0 or coupon_rate < 0:
        raise ValueError("invalid face or coupon")
    n = years * frequency
    coupon = face * coupon_rate / frequency
    return [coupon] * (n - 1) + [coupon + face]

def bond_metrics(face, coupon_rate, years, ytm, frequency=1):
    """Fixed coupon, whole periods, coupon-date dirty=clean price, nominal annual yield compounded at frequency."""
    _finite(ytm)
    flows = _cashflows(face, coupon_rate, years, frequency)
    base = 1 + ytm / frequency
    if base <= 0:
        raise ValueError("yield per period must exceed -100%")
    pv = [cf / base ** i for i, cf in enumerate(flows, 1)]
    price = math.fsum(pv)
    macaulay = math.fsum(i / frequency * v for i, v in enumerate(pv, 1)) / price
    convexity = math.fsum(i * (i + 1) * v / (frequency ** 2 * base ** 2) for i, v in enumerate(pv, 1)) / price
    return {"price": price, "macaulay_duration": macaulay, "modified_duration": macaulay / base, "convexity": convexity}

def bond_yield(face, coupon_rate, years, price, frequency=1):
    _finite(price)
    if price <= 0:
        raise ValueError("price must be positive")
    flows = _cashflows(face, coupon_rate, years, frequency)
    def pv(y):
        try:
            return math.fsum(cf / (1 + y / frequency) ** i for i, cf in enumerate(flows, 1))
        except (OverflowError, ZeroDivisionError):
            return math.inf if y < 0 else 0.0
    lo, hi = -frequency + frequency * 1e-8, 1.0
    while pv(hi) > price and hi < 1e8:
        hi = hi * 2 + 1
    if not pv(lo) >= price >= pv(hi):
        raise ValueError("yield not bracketed")
    for _ in range(160):
        mid = (lo + hi) / 2
        if pv(mid) > price:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2

def bond_hpr(face, coupon_rate, years, start_yield, end_yield, holding_years=1):
    """Annual coupon, whole years, cash coupon not reinvested; no taxes or fees."""
    _integer(holding_years)
    _integer(years)
    if holding_years > years:
        raise ValueError("holding period exceeds maturity")
    start = bond_metrics(face, coupon_rate, years, start_yield)["price"]
    end = face if holding_years == years else bond_metrics(face, coupon_rate, years-holding_years, end_yield)["price"]
    return (end + face * coupon_rate * holding_years) / start - 1

def reverse_dcf(ev, discount_rate, terminal_growth, years, interim_pv=0, terminal_margin=None):
    """Terminal FCFF at year N (not N+1). Interim cash flows' present value provided separately."""
    _finite(ev, discount_rate, terminal_growth, interim_pv)
    _integer(years)
    if ev <= 0 or discount_rate <= terminal_growth or terminal_growth <= -1:
        raise ValueError("require EV > 0 and discount rate > growth > -1")
    fcff = (ev - interim_pv) * (discount_rate - terminal_growth) * (1 + discount_rate) ** years / (1 + terminal_growth)
    result = {"terminal_year_fcff": fcff}
    if terminal_margin is not None:
        _finite(terminal_margin)
        if not 0 < terminal_margin <= 1:
            raise ValueError("margin must be in (0,1]")
        result["terminal_year_revenue"] = fcff / terminal_margin
    return result

def funding_gap(opening_cash, operating_cash, principal, interest=0, extra_capex=0, other_payments=0,
                minimum_cash=0, new_funding=0, extra_receipts=0, interest_already_deducted=False):
    """All amounts same currency/period, operating_cash may be negative; inputs must not overlap."""
    _finite(opening_cash, operating_cash, principal, interest, extra_capex, other_payments,
            minimum_cash, new_funding, extra_receipts)
    if min(opening_cash, principal, interest, extra_capex, other_payments, minimum_cash, new_funding, extra_receipts) < 0:
        raise ValueError("cash balances, payments and other receipts must be nonnegative")
    if type(interest_already_deducted) is not bool or (interest_already_deducted and interest != 0):
        raise ValueError("interest is already deducted; set interest to zero")
    ending = opening_cash + operating_cash + new_funding + extra_receipts - principal - interest - extra_capex - other_payments
    return {"ending_cash_before_new_actions": ending, "gap": max(0.0, minimum_cash - ending), "surplus_after_buffer": ending - minimum_cash}

def position_risk(entries, exit_price, multiplier=1, side="long", cost=0):
    """Linear payoff only; entries [[price, units], ...], exit may be a stress scenario."""
    _finite(exit_price, multiplier, cost)
    if exit_price < 0 or multiplier <= 0 or cost < 0 or side not in ("long", "short") or not entries:
        raise ValueError("invalid position")
    for price, qty in entries:
        _finite(price, qty)
        if price <= 0 or qty <= 0:
            raise ValueError("entry price and units must be positive")
    units = math.fsum(q for _, q in entries)
    notional = math.fsum(p * q for p, q in entries) * multiplier
    direction = 1 if side == "long" else -1
    pnl = direction * (exit_price * units * multiplier - notional) - cost
    return {"units": units, "entry_notional": notional, "average_entry": notional / (units * multiplier),
            "net_pnl": pnl, "scenario_loss": max(0.0, -pnl)}

def position_size(risk_budget, entry, stop, multiplier=1, cost_per_unit=0, lot_size=1, side="long"):
    """Planned risk under specified stop execution, not maximum loss or liquidation estimate."""
    _finite(risk_budget, entry, stop, multiplier, cost_per_unit, lot_size)
    if risk_budget < 0 or entry <= 0 or stop < 0 or multiplier <= 0 or cost_per_unit < 0 or lot_size <= 0:
        raise ValueError("invalid position sizing inputs")
    if not ((side == "long" and stop < entry) or (side == "short" and stop > entry)):
        raise ValueError("stop must be on loss side")
    per_unit = abs(entry - stop) * multiplier + cost_per_unit
    lots = math.floor(risk_budget / (per_unit * lot_size))
    return {"units": lots * lot_size, "planned_loss": lots * lot_size * per_unit, "loss_per_unit": per_unit}

def summary_stats(values):
    if len(values) < 2:
        raise ValueError("at least two observations")
    _finite(*values)
    return {"count": len(values), "mean": statistics.mean(values), "sample_std": statistics.stdev(values),
            "minimum": min(values), "maximum": max(values)}

def trade_expectancy(net_results):
    return summary_stats(net_results)

def max_drawdown(values):
    if not values:
        raise ValueError("empty value series")
    _finite(*values)
    if values[0] <= 0 or min(values) < 0:
        raise ValueError("require positive initial wealth and nonnegative later wealth")
    peak, dd = values[0], 0.0
    for value in values:
        peak = max(peak, value)
        dd = min(dd, value / peak - 1)
    return dd

def portfolio_periods(weights, asset_returns):
    """Long-only weights sum to one; rows are aligned periods, columns assets. Rebalanced each period, no costs."""
    _finite(*weights)
    if not weights or min(weights) < 0 or not math.isclose(math.fsum(weights), 1, abs_tol=1e-10):
        raise ValueError("weights must be nonnegative and sum to one")
    if len(asset_returns) < 2:
        raise ValueError("at least two aligned periods")
    returns = []
    for row in asset_returns:
        _finite(*row)
        if len(row) != len(weights) or min(row) < -1:
            raise ValueError("invalid return row")
        returns.append(math.fsum(w * r for w, r in zip(weights, row)))
    wealth = [1.0]
    for r in returns:
        wealth.append(wealth[-1] * (1 + r))
    return {"period_returns": returns, "total_return": wealth[-1]-1, "sample_std": statistics.stdev(returns), "max_drawdown": max_drawdown(wealth)}

def rebalance(values, target_weights):
    _finite(*values, *target_weights)
    if not values or len(values) != len(target_weights) or min(values) < 0 or min(target_weights) < 0 or not math.isclose(math.fsum(target_weights), 1, abs_tol=1e-10):
        raise ValueError("invalid long-only portfolio")
    total = math.fsum(values)
    return [total * w - v for w, v in zip(target_weights, values)]

OPERATIONS = {f.__name__: f for f in (real_return, debt_ratio_next, population_share, bond_metrics, bond_yield,
    bond_hpr, reverse_dcf, funding_gap, position_risk, position_size, summary_stats, trade_expectancy,
    max_drawdown, portfolio_periods, rebalance)}
