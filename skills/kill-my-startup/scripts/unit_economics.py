#!/usr/bin/env python3
"""Exact arithmetic for a single-currency contribution scenario.

Author: Adrian Dunkley. No network calls. Estimates are supplied by the user.
"""
import argparse
import json
import re
from decimal import Decimal, InvalidOperation, ROUND_CEILING
from pathlib import Path


def amount(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float, Decimal, str)):
        raise ValueError(f'{name} must be a finite non-negative number')
    try:
        result = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError(f'{name} is not a decimal number') from exc
    if not result.is_finite() or result < 0 or result > Decimal('1e18'):
        raise ValueError(f'{name} must be finite and between zero and 1e18')
    return result


def calculate(data):
    if not isinstance(data, dict):
        raise ValueError('Input must be a JSON object')
    allowed = {'currency', 'price', 'variable_costs', 'revenue_fee_rate', 'fixed_costs'}
    if set(data) - allowed:
        raise ValueError('Unknown fields: ' + ', '.join(sorted(set(data) - allowed)))
    for field in ('currency', 'price', 'variable_costs'):
        if field not in data:
            raise ValueError(f'Missing {field}; unknown values cannot be treated as zero')
    currency = data['currency']
    if not isinstance(currency, str) or not re.fullmatch('[A-Z]{3}', currency):
        raise ValueError('currency must be one explicit three-letter currency code')
    costs = data['variable_costs']
    if not isinstance(costs, dict) or not costs:
        raise ValueError('variable_costs must be a non-empty object of named amounts')
    if any(not isinstance(k, str) or not k.strip() for k in costs):
        raise ValueError('Each cost must have a non-empty name')
    price = amount(data['price'], 'price')
    direct = sum((amount(v, k) for k, v in costs.items()), Decimal(0))
    fee_rate = amount(data.get('revenue_fee_rate', 0), 'revenue_fee_rate')
    if fee_rate > 1:
        raise ValueError('revenue_fee_rate is a fraction between zero and one')
    fee = price * fee_rate
    contribution = price - direct - fee
    fixed = amount(data['fixed_costs'], 'fixed_costs') if 'fixed_costs' in data else None
    break_even = None
    if contribution <= 0:
        status = 'no_positive_contribution'
    elif fixed is None:
        status = 'fixed_costs_unknown'
    else:
        break_even = int((fixed / contribution).to_integral_value(rounding=ROUND_CEILING))
        status = 'scenario_calculated'
    return {'currency': currency, 'price': str(price), 'variable_costs_total': str(direct),
            'revenue_fee': str(fee), 'contribution_per_unit': str(contribution),
            'fixed_costs': str(fixed) if fixed is not None else None,
            'break_even_units': break_even, 'status': status,
            'scope': 'Arithmetic on supplied assumptions; demand and costs are not verified.'}


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f'Duplicate JSON key: {key}')
        obj[key] = value
    return obj


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding='utf-8'), parse_float=Decimal,
                          object_pairs_hook=unique_object)
        print(json.dumps(calculate(data), indent=2, allow_nan=False))
    except (ValueError, OSError) as exc:
        parser.exit(2, f'Input error: {exc}\n')


if __name__ == '__main__':
    main()
