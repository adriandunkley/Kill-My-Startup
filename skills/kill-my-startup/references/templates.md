# Kill My Startup templates

By Adrian Dunkley.

## Decision brief

**Decision and deadline:**

**Commitment at stake:** State the amount, currency, hours and reversibility.

**Recommendation:** Continue / Change / Stop this commitment / Insufficient evidence.

**Best case for proceeding:**

**Main concern and evidence:**

**What could make this recommendation wrong:**

**Next test, owner and review date:**

**Budget or external action still needing authority:** Record only genuinely unapproved actions.

## Assumption register

| ID | Claim | Evidence ID and grade | Consequence if false | Competing explanation | Disconfirming observation | Next test |
|---|---|---|---|---|---|---|
| A1 | | | | | | |

Keep unknown claims visibly unknown. Use the source's date and relevant population. Report evidence independence: three summaries of the same study are one underlying study.

## Experiment card

**Claim:**

**Decision the result changes:**

**Eligible participants and recruitment route:**

**Offer or intervention:**

**Observation and denominator:**

**Budget ceiling, timebox and owner:**

**Continue if:**

**Change if:**

**Stop this commitment if:**

**Inconclusive if:**

**Possible confounds and how to record them:**

**Customer consent, privacy and refund terms:** Apply where the actual test requires them.

**Result:** Leave empty until the test is performed.

**Decision after result:** Apply the predeclared rules. Explain any prospectively changed rule.

## Customer interview prompts

Ask about the last occurrence of the problem, what happened, what the person did, how they obtained approval, what it cost, and what remains unresolved. Avoid pitching before collecting that account. Ask permission before recording. Do not treat politeness or a request for a free trial as willingness to pay.

## Unit-economics input

```json
{
  "currency": "USD",
  "price": 80,
  "variable_costs": {"delivery": 15, "review": 10, "support": 5},
  "revenue_fee_rate": 0.05,
  "fixed_costs": 920
}
```

These are practice inputs. Run `python3 scripts/unit_economics.py input.json`. The calculator returns contribution 46 and break-even volume 20. It does not estimate demand, conversion, lifetime value or tax treatment.
