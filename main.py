import os

LINE = (
    "65% by 31 Dec 2027: Lightning sats-per-call data APIs pass 1M paid "
    "agent calls a day, yet BTC still trades on ETF flows, not agent "
    "demand\u2014the first agent economy is tiny, bearer, and real."
)

assert 170 <= len(LINE) <= 200, len(LINE)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
os.chmod(path, 0o644)
