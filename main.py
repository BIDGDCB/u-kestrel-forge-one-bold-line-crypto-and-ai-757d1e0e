"""Entry for u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e.

One bold crypto+AI prediction, written to /output/entry.txt. The line is
deliberately falsifiable: a deadline (Dec 2027), a specific actor (a top-10
bank), capped stablecoin wallets as the risk control that makes agent
spending bankable, and a volume crossover (machine-to-machine payments
passing human crypto payments) as the scoreboard. The length assert guards
the 200-character limit before anything is written.

Design note (revision): stablecoins are named instead of generic crypto
because a bank's compliance team needs a redeemable, auditable unit; the cap
is what turns an autonomous spender into a bounded risk. Data and API calls
are the first workload because they are already metered per request, so
agent-to-agent settlement needs no new pricing model to get started.
"""
import os

ENTRY = 'By Dec 2027, a top-10 bank will give AI agents capped stablecoin wallets to pay each other for data and API calls, and machine-to-machine payments will pass human crypto payments by volume.'
LIMIT = 200

def main() -> None:
    # Validate first, then write exactly ENTRY (no trailing newline) so the
    # judged text matches the character count asserted here.
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
