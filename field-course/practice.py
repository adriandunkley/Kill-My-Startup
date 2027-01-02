"""Can a growing list of bakeries cover acquisition costs?

Author: Adrian Dunkley
Run with Python 3.10 or later. All assumptions belong to the practice case.
"""

# %% [markdown]
# # Can a growing list of bakeries cover acquisition costs?
#
# By Adrian Dunkley · [Bakery case](README.md) · [Python copy](practice.py)
#
# Start with two active bakeries. For this separate planning exercise assume
# every account requires four checking hours and contributes J$4,000 a month.
# One existing bakery leaves at the start of each month. Four new customers
# then join. Each new account costs J$2,000 to acquire. All active customers
# pay for the full month. The team can serve fifteen.
#
# Predict which month first covers the J$38,000 fixed cost and which month
# also covers the acquisition bill. Will the four months combined break even?

# %%
def project(events, acquisition=2000, opening=2):
    """Each event contains actual non-renewals followed by new paying accounts."""
    if any(type(n) is not int or n < 0 for n in (acquisition, opening)):
        raise ValueError("Enter non-negative whole amounts and counts.")
    if opening > 15:
        raise ValueError("Opening demand exceeds checking capacity.")
    active = opening
    cumulative = 0
    rows = []
    for month, (lost, new) in enumerate(events, 1):
        if any(type(n) is not int or n < 0 for n in (lost, new)) or lost > active:
            raise ValueError(f"Impossible movement in month {month}.")
        active = active - lost + new
        if active * 4 > 60:
            raise ValueError(f"Month {month} needs more than 60 checking hours.")
        operating = 4000 * active - 38000
        net = operating - new * acquisition
        cumulative += net
        rows.append((month, active, operating, net, cumulative))
    return rows


# %% [markdown]
# ## Compare growth with renewal
#
# Read each row in Jamaican dollars. The operating balance excludes acquisition.
# The net column deducts it. The cumulative column adds the net balances to date.
# It starts at zero and excludes the proposed software purchase.

# %%
base = [(1, 4)] * 4
steady = [(0, 3)] * 4
for label, sequence in (("One departure per month", base), ("No departures", steady)):
    print(label)
    print("Month    Active    Operating    Net    Cumulative")
    for row in project(sequence):
        print("{:>5} {:>9} {:>12,} {:>8,} {:>11,}".format(*row))

# %% [markdown]
# ## Read the result
#
# Both plans reach five, eight, eleven and fourteen active accounts. Both cover
# fixed costs in month three. The first plan still loses J$2,000 in that month
# after acquisition, then earns J$10,000 in month four. The four-month total
# is negative J$32,000. With no departures, month three breaks even after
# acquisition and the four-month deficit falls to J$24,000.
#
# The J$8,000 difference is the cost of replacing four customers. This example
# assumes that keeping them costs nothing extra. What retention budget would
# use up that difference? Try a fifth unchanged month and explain the error
# before increasing capacity or taking more orders.

# %%
assert project(base)[-1] == (4, 14, 18000, 10000, -32000)
assert project(steady)[-1] == (4, 14, 18000, 12000, -24000)
assert project(steady)[2][3] == 0
assert project(base, acquisition=0)[-1][-1] == 0
assert project([(0, 13)])[0][1] == 15
for invalid in (base + [(1, 4)], [(3, 1)], [(1, -1)]):
    try:
        project(invalid)
    except ValueError as problem:
        print(problem)
    else:
        raise AssertionError("An impossible plan passed.")
