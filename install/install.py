"""Install everything MailGrab needs: python install/install.py"""
import subprocess
import sys
from pathlib import Path

REQUIREMENTS = Path(__file__).resolve().parent.parent / "requirements.txt"


def main():
    if sys.version_info < (3, 11):
        sys.exit("MailGrab needs Python 3.11 or newer. This is Python {}.{}.".format(*sys.version_info[:2]))
    if subprocess.call([sys.executable, "-m", "pip", "install", "-r", str(REQUIREMENTS)]) != 0:
        sys.exit("\nThe requirements were not installed. pip's message above says why.")
    print("\nAll requirements are installed. Start MailGrab with: python MailGrab.py")


if __name__ == "__main__":
    main()
