import shutil
import subprocess
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def main():
    allure = shutil.which("allure")
    results = PROJECT_ROOT / "allure-results"

    if allure is None:
        raise SystemExit("Allure CLI is not installed or not in PATH.")

    if not results.is_dir():
        raise SystemExit("Run tests before opening the report.")

    subprocess.run(
        [allure, "serve", str(results)],
        cwd=PROJECT_ROOT,
        check=True,
    )


if __name__ == "__main__":
    main()
