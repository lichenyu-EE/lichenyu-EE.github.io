"""Press Run on this file: rebuild the pages and upload them to GitHub."""
import os, subprocess, sys
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)

def run(*cmd):
    subprocess.run(cmd, check=True)

run(sys.executable, "build.py")
run("git", "add", "-A")
if subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode:
    run("git", "commit", "-m", "Update website")
run("git", "push")
print("Done. https://lichenyu-ee.github.io/ updates in a minute or two (Ctrl+F5 to refresh).")
