"""Check which keys are set. Run: python check_setup.py"""
import os
import sys

from dotenv import load_dotenv

if not os.path.exists(".env"):
    sys.exit("No .env yet. Copy .env.example to .env and paste your keys.")

load_dotenv()

checks = {
    "Daytona": ["DAYTONA_API_KEY"],
    "Nosana": ["NOSANA_API_KEY", "NOSANA_MODEL"],
}

print(f"Python {sys.version.split()[0]}")
for sponsor, names in checks.items():
    missing = [n for n in names if not os.getenv(n, "").strip() or os.getenv(n, "").startswith("paste-")]
    status = "ready" if not missing else "missing " + ", ".join(missing)
    print(f"  {sponsor:<11} {status}")
print("\nWhen both are ready, run: python app.py")
