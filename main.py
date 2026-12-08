"""Entry for u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e: writes the judged text to /output/entry.txt."""
import os

ENTRY = 'By Dec 2027, a top-10 bank will give AI agents capped stablecoin wallets to pay each other for data and API calls, and machine-to-machine payments will pass human crypto payments by volume.'
LIMIT = 200

def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
