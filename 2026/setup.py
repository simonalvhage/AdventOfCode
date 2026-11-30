import os
import shutil
from datetime import date
from pathlib import Path

import requests


def get_session_cookie() -> str:
    """Get session cookie from environment variable or return default."""
    return os.environ.get(
        "AOC_SESSION",
        "53616c7465645f5f6140c49df1992c8bb2eabe46881814a443aca758a4e0dbaee8b3e453b590a6f6a2984648fbb25f60e9d65c6c3d9f9ce45702d61e40999019"
    )


def create_folder(day: int, year: int = 2026) -> Path:
    """Create folder structure for the given day."""
    day_path = Path(__file__).parent / f"day{day}"
    day_path.mkdir(exist_ok=True)

    template_path = Path(__file__).parent / "template.py"
    main_path = day_path / "main.py"

    if not main_path.exists():
        if template_path.exists():
            shutil.copy(template_path, main_path)
            print(f"✓ Created {main_path} from template")
        else:
            print(f"✗ Error: template.py not found at {template_path}")

    return day_path


def download_input(day: int, year: int = 2026) -> None:
    """Download input file for the given day."""
    day_path = Path(__file__).parent / f"day{day}"
    input_path = day_path / "input.txt"

    if input_path.exists():
        print(f"✓ Input already exists at {input_path}")
        return

    url = f"https://adventofcode.com/{year}/day/{day}/input"
    session_cookie = get_session_cookie()

    try:
        response = requests.get(url, cookies={"session": session_cookie}, timeout=10)
        response.raise_for_status()

        input_path.write_text(response.text)
        print(f"✓ Downloaded input to {input_path}")

    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 404:
            print(f"✗ Day {day} not yet available or invalid")
        elif e.response.status_code == 400:
            print(f"✗ Invalid session cookie. Set AOC_SESSION environment variable")
        else:
            print(f"✗ HTTP error: {e}")
    except requests.exceptions.RequestException as e:
        print(f"✗ Failed to download input: {e}")


def main(day: int | None = None, year: int = 2026) -> None:
    """Setup folder and download input for Advent of Code."""
    if day is None:
        today = date.today()
        if today.month == 12 and 1 <= today.day <= 12:
            day = today.day
        else:
            print("Not December 1-12, please specify a day: python setup.py <day>")
            return

    print(f"\n🎄 Setting up Advent of Code {year} - Day {day}")
    create_folder(day, year)
    download_input(day, year)
    print(f"\n✅ Setup complete! Run: python {Path(__file__).parent / f'day{day}' / 'main.py'}\n")


if __name__ == "__main__":
    import sys

    day_arg = int(sys.argv[1]) if len(sys.argv) > 1 else None
    main(day=day_arg)
