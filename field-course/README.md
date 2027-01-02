# Kill My Startup | Would ten bakeries pay for this?

By Adrian Dunkley · [Book and downloads](../README.md)

A developer has quoted J$480,000 to build a reorder service for wholesale bakeries. The offer expires on Friday. The founder has a paying customer and a list of people who liked the demo. Should she sign?

Work this Jamaica practice case on paper or use the [scenario script](compare_cases.py). The businesses, interviews, prices and test results are invented. All amounts are Jamaican dollars. Keep a record of what you would do before looking at the answers.

## Contents

1. [Find the buyer and the claim](#1-find-the-buyer-and-the-claim)
2. [Check what a paying account leaves](#2-check-what-a-paying-account-leaves)
3. [Set a rule before taking orders](#3-set-a-rule-before-taking-orders)
4. [Worked answers and decision brief](answers.md)
5. [Interview guide and experiment card](worksheet.md)

## 1. Find the buyer and the claim

Each afternoon, shops send changes to their standing orders for bread and buns. Staff at a bakery reconcile the messages with a paper order book. The proposed service prepares a single list of changes for a bakery supervisor to approve before production. It would charge each bakery J$12,000 a month.

The developer wants an immediate non-refundable commitment. The founder can run the service by hand with a spreadsheet for a limited test. She has no evidence yet that the proposed software will reduce checking time.

| ID | Case record from the previous month |
| --- | --- |
| A | Eight shop managers said they had to repeat an order change at least once. Three of their shops buy from the same bakery. |
| B | Two bakery supervisors showed the founder how they reconcile changes. One used a spreadsheet. The other ticked each message in the order book. |
| C | Five bakery owners attended the demo. Four asked for free access. One paid J$12,000 for a month of manual reconciliation. |
| D | A newsletter said five bakeries showed interest. Its source was the founder’s note about the same demo. |
| E | The paying bakery’s supervisor reported fewer calls. The founder has no call log or second invoice. |

**Open the case for proceeding.** Write the best case in two sentences. Which observation matters most? What would still be uncertain if every record were accurate?

Use the [book’s evidence grades](../skills/kill-my-startup/references/method.md) for each *claim*. U means unknown, A an assumption, R a report, B observed behaviour, T a transaction or meaningful commitment, and X a repeated outcome. A single record can justify different grades for different claims.

**Exercise.** Grade each of these statements and give the record ID.

- Staff already spend time reconciling orders.
- Five independent prospective customers want a paid service.
- One bakery paid full price for manual work.
- The service reduced calls and the customer will renew.

Split the final statement before you grade it. Then ask which person could authorize the next invoice.

> Give the strongest case for accepting the developer’s quote using records A to E. Trace every claim to its source. Identify any repeated evidence and explain which part of the offer the payment tested. Name the cheapest observation that would undermine your recommendation.

Use the answer as a challenge. A convincing argument cannot turn the newsletter into an independent source.

![Ask for a paid trial. Record each refusal. At four hours of work, J$4,000 per account. Can you serve ten paying accounts?](decision.svg)

## 2. Check what a paying account leaves

Use one active bakery for one month as the unit. The initial model assumes the same service cost for each active bakery within the team’s capacity. The figures are working estimates.

| Input | J$ | Basis |
| --- | ---: | --- |
| Monthly price | 12,000 | One full-price manual sale |
| Supervisor checks | 4,800 | Four hours at J$1,200 per hour |
| Messaging and processing | 1,100 | Assumed monthly use per bakery |
| Customer support | 1,500 | Assumed monthly time per bakery |
| Payment fee | 600 | 5% of the amount collected |
| Fixed monthly costs | 38,000 | Shared administration and tools, paid once across all accounts |

Monthly contribution is the amount left from one sale after subtracting costs that vary with it. Divide the fixed costs by a positive contribution and round up to the next whole bakery. Keep the one-time developer quote separate. The [US Small Business Administration’s break-even formula](https://www.sba.gov/counseling/plan-your-business/break-even-point-calculator/) describes this calculation.

**Exercise.** Work out the monthly contribution and the first whole number of paying bakeries that covers fixed costs. Calculate the balance at nine and ten. Now add two hours of checks per bakery, leaving all other inputs unchanged. The team has only 60 hours available each month for checks. Can it reach break-even in each case?

One more test. What happens at eight checking hours per bakery? If contribution is zero or negative, stop before dividing.

### Reproduce the scenarios

From the repository root, use Python 3.10 or later. The script calls the book’s existing [calculator](../skills/kill-my-startup/scripts/unit_economics.py). It uses no external packages or network connection.

```sh
python3 field-course/compare_cases.py
python3 field-course/compare_cases.py --hours 3 5 7
```

The final column estimates the maximum accounts the team could check in 60 hours. Try five hours before reading the answer. In a real trial, measure rework and interruptions. Separate checking time from support time so you can see whether the same person has been booked twice.

## 3. Set a rule before taking orders

The founder can defer the software decision. She proposes a trial with six new, unrelated bakery owners who can authorize payment, excluding the first customer. The six have confirmed they process order changes. Each receives the same written offer with a full month of manual service for J$12,000. The test covers only the received offers and the first renewal decision.

The founder plans to cap direct trial costs at J$72,000 and checking time at 36 hours. Existing administration is already funded for the month. She will review capacity before accepting orders and tell owners what happens if she cannot deliver. The trial permits a supervisor to review a draft. Nobody can send a production order on a bakery’s behalf.

**Before looking at the results**, write one rule for a promising result, one for a change in the offer, one for stopping the proposed build and one for a test that cannot settle the question. Include a deadline, the number offered the same terms, the number who paid, renewal and observed checking time. Account for the cost of serving each customer. See the [experiment card](worksheet.md#experiment-card).

<details>
<summary>Open the practice results after writing your rules</summary>

All six authorized buyers received the offer. Three paid the full amount. Bakery A used four checking hours, B used six and C used eight. Other per-account costs matched the model, including the fee. At the agreed renewal deadline, A and B paid again and C declined. C asked for telephone confirmation of every change. No calls have been timed separately from the eight recorded hours. The founder has no evidence about what software would save.

</details>

**Decide.** Compare the first month with your rules. Calculate the combined contribution and show the renewal denominator. Could the result of one expensive account be hidden by averaging? Write a recommendation for Friday, then give one observation that would change it. Compare it with the [decision brief](answers.md#the-friday-brief).

### What if every departure means paying to find a replacement?

Compare two businesses with identical customer counts and different renewal patterns. Predict when each can pay its monthly bills. Open the [practice notebook](practice.ipynb) or run the [matching script](practice.py) with `python3 field-course/practice.py` from the repository root. The exercise uses Python 3.10 or later and the standard library.

## Research behind the exercise

[Camuffo and colleagues’ replication](https://sms.onlinelibrary.wiley.com/doi/10.1002/smj.3580) examined how entrepreneurs test hypotheses and decide when to stop pursuing ideas. The thresholds here belong to the exercise. A different delivery cost or buying cycle calls for a different test.
