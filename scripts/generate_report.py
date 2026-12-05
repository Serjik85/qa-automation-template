import json
import os
import shutil
import subprocess
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DOWNLOADED_RESULTS = PROJECT_ROOT / "downloaded-results"
COMBINED_RESULTS = PROJECT_ROOT / "combined-results"
ALLURE_REPORT = PROJECT_ROOT / "allure-report"

HISTORY_FILES = (
    "history.json",
    "history-trend.json",
    "duration-trend.json",
    "retry-trend.json",
    "categories-trend.json",
)


def get_report_url():
    repository = os.getenv("GITHUB_REPOSITORY", "")

    if not repository:
        return None

    owner, repo = repository.split("/")
    return f"https://{owner.lower()}.github.io/{repo}/"


def merge_results():
    if COMBINED_RESULTS.exists():
        shutil.rmtree(COMBINED_RESULTS)

    COMBINED_RESULTS.mkdir(parents=True)

    for artifact in DOWNLOADED_RESULTS.glob("test-results-*"):
        platform = artifact.name.removeprefix("test-results-")

        print(f"Processing results: {platform}")

        for file in artifact.rglob("*"):
            if not file.is_file():
                continue

            target = COMBINED_RESULTS / file.name

            if file.name.endswith("-result.json"):
                data = json.loads(file.read_text(encoding="utf-8"))

                data["name"] = f"{data['name']} [{platform}]"

                labels = data.setdefault("labels", [])
                labels[:] = [label for label in labels if label.get("name") != "host"]
                labels.append({"name": "host", "value": platform})

                for key in ("historyId", "testCaseId"):
                    if data.get(key):
                        data[key] += f"-{platform}"

                target.write_text(
                    json.dumps(data),
                    encoding="utf-8",
                )
            else:
                shutil.copy2(file, target)

    results = list(COMBINED_RESULTS.glob("*-result.json"))

    if not results:
        raise SystemExit("No Allure test results found.")

    print(f"Combined test results: {len(results)}")


def restore_history():
    report_url = get_report_url()

    if not report_url:
        return

    history_dir = COMBINED_RESULTS / "history"
    history_dir.mkdir(exist_ok=True)

    for filename in HISTORY_FILES:
        url = f"{report_url}history/{filename}"

        try:
            with urlopen(url, timeout=15) as response:
                data = json.loads(response.read())

            (history_dir / filename).write_text(
                json.dumps(data),
                encoding="utf-8",
            )

            print(f"Restored history: {filename}")

        except (URLError, TimeoutError, ValueError) as error:
            print(f"History unavailable: {filename}: {error}")


def create_environment():
    environment = {
        "Python": "3.11",
        "Framework": "Pytest + Selenium",
        "Browser": "Chrome Headless",
        "Platforms": "Windows, macOS, Ubuntu",
        "CI": "GitHub Actions",
        "Branch": os.getenv("GITHUB_REF_NAME", "local"),
        "Commit": os.getenv("GITHUB_SHA", "local"),
    }

    content = "\n".join(f"{key}={value}" for key, value in environment.items())

    (COMBINED_RESULTS / "environment.properties").write_text(
        content + "\n",
        encoding="utf-8",
    )


def create_executor():
    repository = os.getenv("GITHUB_REPOSITORY")

    if not repository:
        return

    run_id = os.environ["GITHUB_RUN_ID"]
    run_number = int(os.environ["GITHUB_RUN_NUMBER"])

    executor = {
        "name": "GitHub Actions",
        "type": "github",
        "url": f"https://github.com/{repository}",
        "buildOrder": run_number,
        "buildName": f"Build #{run_number}",
        "buildUrl": (f"https://github.com/{repository}/actions/runs/{run_id}"),
        "reportName": f"QA Automation Report #{run_number}",
        "reportUrl": get_report_url(),
    }

    (COMBINED_RESULTS / "executor.json").write_text(
        json.dumps(executor, indent=2),
        encoding="utf-8",
    )


def generate_report():
    allure = shutil.which("allure")

    if not allure:
        raise SystemExit("Allure CLI is not installed or not in PATH.")

    subprocess.run(
        [
            allure,
            "generate",
            str(COMBINED_RESULTS),
            "--clean",
            "-o",
            str(ALLURE_REPORT),
        ],
        cwd=PROJECT_ROOT,
        check=True,
    )


def main():
    merge_results()
    restore_history()
    create_environment()
    create_executor()
    generate_report()


if __name__ == "__main__":
    main()
