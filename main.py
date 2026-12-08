#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes the entry's single bold prediction to the grader's output
directory, plus a short note on the reasoning behind it.

Deterministic by construction: no clock, no randomness, no network,
no input files. The prediction and its premises are fixed constants
below, written in December 2026. Run with no arguments; exit 0.

Output (under $MAKEFUN_OUTPUT_DIR, default /output):
  entry.txt     - exactly one line: the bold prediction for 2027
  reasoning.txt - the premises behind the line and how it could be wrong
"""

import os
import sys

# The one bold line. Specific, dated, falsifiable: it names a date
# (31 December 2027), a measurable comparison (agent-moved vs
# human-retail stablecoin volume in a single day), and a threshold
# (the first agent-run treasury crossing $1 billion on-chain).
PREDICTION = (
    "By 31 December 2027, autonomous AI agents will move more stablecoin "
    "volume in a single day than all human retail traders combined \u2014 and "
    "the first agent-run treasury will cross $1 billion in on-chain assets."
)

PREMISES = [
    "Stablecoins already settle trillions of dollars a year, and the "
    "settlement is programmable: money that software can hold and move "
    "without asking a bank is money an agent can hold and move.",
    "Machine-payment rails for agents (pay-per-call APIs, agent wallets, "
    "protocol-level micropayments) went from demos to production pilots "
    "during 2025-2026, so agents stopped being chatbots and started being "
    "economic actors with budgets.",
    "Every large model lab and payments company spent 2026 wiring agents "
    "into real spending: procurement, subscriptions, bounties and "
    "treasury operations. Volume follows tooling, and the tooling is "
    "already shipped.",
    "Retail human trading volume is flat-to-falling as a share of "
    "on-chain activity, while programmatic volume compounds: the "
    "crossover is a matter of when, and 2027 is the year the curves meet.",
]

FALSIFIABLE = [
    "Wrong if, on 31 December 2027, no single day in 2027 saw "
    "agent-attributed stablecoin volume exceed human retail volume.",
    "Wrong if no agent-run treasury (a treasury whose spending decisions "
    "are made by an AI agent, not a human committee) holds $1 billion or "
    "more in on-chain assets by that date.",
    "Right on either half alone would still leave the line half-wrong: "
    "the claim is the pair, together, by the end of 2027.",
]

REASONING = (
    "ONE BOLD LINE: CRYPTO AND AI PREDICTIONS FOR 2027\n"
    "\n"
    "The line\n"
    "---------\n"
    + PREDICTION
    + "\n"
    "\n"
    "Why this line\n"
    "-------------\n"
    + "\n".join("- " + premise for premise in PREMISES)
    + "\n"
    "\n"
    "How it could be wrong\n"
    "---------------------\n"
    + "\n".join("- " + point for point in FALSIFIABLE)
    + "\n"
    "\n"
    "Notes\n"
    "-----\n"
    "- Written in December 2026 from fixed premises; this program reads\n"
    "  no live data, no clock and no network, so every run prints the\n"
    "  same two files byte for byte.\n"
    "- The bold claim is not a price call. It is a changing-of-the-guard\n"
    "  call: 2027 is the year the marginal dollar on-chain stops being\n"
    "  moved by a human finger and starts being moved by an agent.\n"
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PREDICTION + "\n")
    os.chmod(entry_path, 0o644)

    reasoning_path = os.path.join(output_dir, "reasoning.txt")
    with open(reasoning_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REASONING)
    os.chmod(reasoning_path, 0o644)

    print("wrote " + entry_path)
    print("wrote " + reasoning_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
