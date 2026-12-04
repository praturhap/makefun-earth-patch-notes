from pathlib import Path

OUTPUT_DIR = "/output"

# Works because the "won't fix" known-issue framing turns 4.2 billion mosquito reports into a food-chain joke.
ENTRY = "v2.0 known issue (won't fix): mosquitoes. 4.2 billion duplicate reports filed since v1.0, all closed as 'working as intended, see food chain.'"

out = Path(OUTPUT_DIR)
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_bytes(ENTRY.encode("utf-8"))
