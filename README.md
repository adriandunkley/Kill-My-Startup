<p align="center">
  <img src="assets/kill-my-startup-banner.jpg" alt="A folded-paper startup confronting a deliberate stress test" width="100%" />
</p>

# Kill My Startup

<img src="assets/kill-my-startup-cover.png" alt="Kill My Startup by Adrian Dunkley — book cover" width="360" />

Challenge the assumption carrying your next business commitment. Build the strongest case for the idea, identify what could break it, and choose an affordable test before spending more.

Developed by [Adrian Dunkley](https://adriandunkley.net/).

The skill produces a decision brief, an evidence ledger, material failure modes, a unit-economics scenario and a reversal condition. Its contrarian role concerns the business case; it does not attack the founder.

## Start here

| Your next step | Open |
|---|---|
| Use the Claude version | [Setup and complete package](platforms/claude/) |
| Use the Gemini version | [Setup and complete package](platforms/gemini/) |
| Use the ChatGPT version | [Setup and complete package](platforms/chatgpt/) |
| Inspect the core method | [Canonical skill](skills/kill-my-startup/) |
| Read the backstory and worked example | [Article](https://adriandunkley.net/blog/kill-my-startup-skill.html) · [Preserved article source](articles/kill-my-startup-skill.html) |
| Inspect the evidence and tests | [Evaluation record](evaluation/) |

Clone the repository or choose **Code → Download ZIP**. Keep each platform skill folder intact: its reference files and scripts are part of the method.

```bash
git clone https://github.com/adriandunkley/Kill-My-Startup.git
cd Kill-My-Startup
```

## Try one real task

> Use Kill My Startup on this next commitment: [decision]. The buyer is [buyer], the proposed price is [currency and price], and the evidence I have is [evidence]. Build the strongest case first. Challenge the assumptions, separate missing evidence from contrary evidence, and propose one test that could change the decision.

Supply only material you are authorised to use. Identify the outcome, relevant evidence and decisions that remain yours. Ask the assistant to distinguish what it observed from what it inferred.

## How the method works

A fair challenge starts by stating why the idea could work. The review then separates facts, assumptions and unknowns; ranks objections by consequence and evidence; checks economics in one currency; and identifies a test and reversal condition. Relevant research is explained in the bundled method and article, with its study limits.

![Overview of Kill My Startup](assets/kill-my-startup-overview.svg)

The [review process diagram](assets/kill-my-startup-review-process.svg) shows how findings lead to the next action.

### Reference material

- [method.md](skills/kill-my-startup/references/method.md)
- [templates.md](skills/kill-my-startup/references/templates.md)
- [example.md](skills/kill-my-startup/references/example.md)

## Run the calculator

Python 3.10 or later is sufficient. The calculator uses the standard library and makes no network calls.

```bash
python3 skills/kill-my-startup/scripts/unit_economics.py examples/kill-my-startup/guesthouse-assistant.json
```

The examples are constructed inputs. Replace them with evidence reviewed for your own task; do not treat their ratings as defaults.

## Evidence and limits

The workflow is not a validated predictor of startup survival. A plausible objection is a hypothesis, not evidence of failure. The calculator uses supplied assumptions and cannot verify willingness to pay, market size or delivery costs.

The [evaluation record](evaluation/README.md) separates preserved development observations from the reproducible verification performed for this release. Calculator tests establish defined software behaviour; they do not establish reliable model compliance, equivalent results across hosts or measured human benefits. Claude, Gemini and ChatGPT execution must be checked in the account and workspace where you intend to use the skill.

## Related skills

- [Kill My Startup](https://github.com/adriandunkley/Kill-My-Startup)
- [AI Chief of Staff](https://github.com/adriandunkley/AI-Chief-of-Staff)
- [Survival Guide for the AI Apocalypse](https://github.com/adriandunkley/Survival-Guide-for-the-AI-Apocalypse)
- [Caribbean AI Framework](https://github.com/adriandunkley/Caribbean-AI-Framework)

## Licence

[MIT](LICENSE). Referenced research and third-party quotations retain their original rights and attribution.
