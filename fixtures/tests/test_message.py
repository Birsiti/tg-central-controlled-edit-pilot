from pathlib import Path

assert Path("fixtures/message.txt").read_text().strip() == "Pilot status: reviewed"
