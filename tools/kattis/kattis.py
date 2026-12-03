#!/usr/bin/env python3
"""Get, open, run, test and submit Kattis problems."""
import argparse
from contextlib import redirect_stdout
from difflib import unified_diff
from decimal import Decimal, DecimalException
from io import BytesIO
import json
import os
from pathlib import Path
import random
import re
import subprocess
import sys
from tempfile import NamedTemporaryFile
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from zipfile import BadZipFile, ZipFile

from lxml.html import fromstring, tostring
from markdownify import MarkdownConverter

CLIENT_URL = "https://raw.githubusercontent.com/Kattis/kattis-cli/master/submit.py"
CLIENT = Path(__file__).resolve().parents[2] / ".build/kattis-submit.py"
SETTINGS = Path.home() / ".kattis-settings.json"
NEXT_MODES = ("easiest", "random")
DEFAULT_SETTINGS = {"next": "easiest", "difficulty": None}


def download(url):
    with urlopen(Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as response:
        return response.read()


def problem_folder(problem):
    if not re.fullmatch(r"[a-z0-9][a-z0-9.]*", problem):
        raise ValueError(f"Invalid problem ID: {problem}")
    return Path(problem)


def natural_key(name):
    return [int(part) if part.isdigit() else part for part in re.split(r"(\d+)", str(name))]



class StatementMarkdown(MarkdownConverter):
    def convert_span(self, el, text, parent_tags):
        if "tex2jax_process" in el.get("class", []):
            return el.get_text()
        return text

    def convert_table(self, el, text, parent_tags):
        if "sample" not in el.get("class", []):
            return super().convert_table(el, text, parent_tags)
        blocks = []
        for heading, sample in zip(el.find_all("th"), el.find_all("pre")):
            label = " ".join(heading.get_text().split())
            code = sample.get_text().strip("\n")
            fence = "`" * max(3, max((len(run) + 1 for run in re.findall(r"`+", code)), default=0))
            blocks.append(f"### {label}\n\n{fence}text\n{code}\n{fence}")
        return "\n\n" + "\n\n".join(blocks) + "\n\n"


def statement_markdown(html):
    body = fromstring(html).find("body")
    return StatementMarkdown(heading_style="ATX").convert(
        tostring(body, encoding="unicode")).strip() + "\n"


def get(problem):
    folder = problem_folder(problem)
    url = f"https://open.kattis.com/problems/{problem}"
    document = fromstring(download(url))
    document.make_links_absolute(url)
    statement = document.find_class("problembody")
    if not statement:
        raise ValueError(f"Problem statement not found: {problem}")
    title = document.find(".//h1")
    for script in document.xpath("//script"):
        if "mathjax" not in script.get("src", "").lower():
            script.drop_tree()
    document.body.clear()
    document.body.set("style", "max-width: 60rem; margin: 2rem auto; padding: 0 1rem")
    if title is not None:
        document.body.append(title)
    document.body.append(statement[0])
    samples = {"statement.html": tostring(document, encoding="utf-8", doctype="<!doctype html>")}
    samples["statement.md"] = statement_markdown(samples["statement.html"]).encode("utf-8")
    original = {}
    try:
        archive = download(url + "/file/statement/samples.zip")
    except HTTPError as error:
        if error.code != 404:
            raise
        # A real problem can have no samples (e.g. Hello World).
    else:
        with ZipFile(BytesIO(archive)) as zipped:
            for item in zipped.infolist():
                name = Path(item.filename).name
                suffix = Path(name).suffix
                if item.is_dir() or suffix not in (".in", ".ans", ".out"):
                    continue
                if suffix == ".out":
                    name = str(Path(name).with_suffix(".ans"))
                data = zipped.read(item)
                if name in original and original[name] != data:
                    raise ValueError(f"Conflicting sample names: {name}")
                original[name] = data
    stems = {str(Path(name).with_suffix("")) for name in original}
    for number, stem in enumerate(sorted(stems, key=natural_key), 1):
        if stem + ".in" not in original or stem + ".ans" not in original:
            raise ValueError(f"Missing input or answer for sample: {stem}")
        samples[f"{number}.in"] = original[stem + ".in"]
        samples[f"{number}.ans"] = original[stem + ".ans"]
    folder.mkdir(exist_ok=True)
    (folder / f"{problem}.py").touch(exist_ok=True)
    for name, data in samples.items():
        try:
            with (folder / name).open("xb") as output:
                output.write(data)
        except FileExistsError:
            pass
    print(f"{problem}: statement + {len(samples) - 2} sample files; existing files kept")


def go(problem):
    folder = problem_folder(problem)
    if (Path.cwd() / f"{Path.cwd().name}.py").is_file():
        os.chdir("..")
    if not folder.is_dir():
        with redirect_stdout(sys.stderr):
            get(problem)
    print(folder.resolve())


def validate_settings(settings):
    if not isinstance(settings, dict) or settings.get("next") not in NEXT_MODES:
        raise ValueError("Choose easiest or random for the next mode.")
    difficulty = settings.get("difficulty")
    if difficulty is not None and (
        not isinstance(difficulty, list) or len(difficulty) != 2
        or any(type(bound) not in (int, float) or not 0 <= bound <= 10
               or bound != round(bound, 1) for bound in difficulty)
        or difficulty[0] > difficulty[1]
    ):
        raise ValueError("Difficulty must satisfy 0 <= MIN <= MAX <= 10, with at most one decimal place.")
    return settings


def read_settings():
    try:
        return validate_settings(json.loads(SETTINGS.read_text(encoding="utf-8")))
    except FileNotFoundError:
        return DEFAULT_SETTINGS.copy()
    except ValueError as error:
        raise ValueError(f"{SETTINGS}: {error} Run kattis config --reset to restore defaults.") from error


def config(arguments):
    parser = argparse.ArgumentParser(prog="kattis config", description="Configure kattis next.")
    parser.add_argument("--next", choices=NEXT_MODES, help="how to pick an unsolved problem")
    difficulty = parser.add_mutually_exclusive_group()
    difficulty.add_argument("--difficulty", type=float, nargs=2, metavar=("MIN", "MAX"),
                            help="inclusive Kattis difficulty range (0 to 10)")
    difficulty.add_argument("--any-difficulty", action="store_true", help="clear the difficulty range")
    parser.add_argument("--reset", action="store_true", help="restore the default settings")
    args = parser.parse_args(arguments)
    settings = DEFAULT_SETTINGS.copy() if args.reset else read_settings()
    if args.next is not None:
        settings["next"] = args.next
    if args.difficulty is not None:
        settings["difficulty"] = args.difficulty
    elif args.any_difficulty:
        settings["difficulty"] = None
    validate_settings(settings)
    if arguments:
        with NamedTemporaryFile("w", dir=SETTINGS.parent, encoding="utf-8", delete=False) as file:
            temporary = Path(file.name)
            try:
                json.dump(settings, file, indent=2)
                file.write("\n")
                file.close()
                temporary.replace(SETTINGS)
            finally:
                temporary.unlink(missing_ok=True)
    print(f"Next: {settings['next']}")
    bounds = settings["difficulty"]
    print(f"Difficulty: {bounds[0]:g}–{bounds[1]:g}" if bounds is not None else "Difficulty: any")


def website_problems(jar, difficulty=None, page=1):
    import requests

    params = {
        "order": "difficulty_data", "f_solved": "off", "f_partial-score": "on",
        "f_tried": "on", "f_untried": "on", "page": page,
    }
    if difficulty is not None:
        params["f_difficulty"] = "-".join(f"{bound + 0.0:.1f}" for bound in difficulty)
    with requests.Session() as session:
        session.headers["User-Agent"] = "Mozilla/5.0"
        session.cookies.update(jar)
        response = session.get("https://open.kattis.com/problems", params=params, timeout=30)
    if response.status_code in (401, 403):
        raise ValueError("Website session was rejected.")
    response.raise_for_status()
    document = fromstring(response.content)
    rows = document.xpath("//table[.//th[@data-name='difficulty_data']]//tr[td]")
    if document.xpath('//button[@name="login_and_return"]') or (
        not rows and not document.xpath('//div[normalize-space(.)="No data found"]')
    ):
        raise ValueError("Website login could not be verified.")
    problems = []
    for row in rows:
        cells = row.findall("td")
        status = cells[1].text_content().lower() if len(cells) > 1 else ""
        if not any(word in status for word in ("attempted", "tried", "partial", "accepted")):
            raise ValueError("Account status is unavailable; the session may have expired.")
        links = row.xpath('.//a[starts-with(@href,"/problems/")]/@href')
        if links and "accepted" not in status:
            problems.append(links[0].rstrip("/").split("/")[-1])
    pages = document.xpath('//*[@data-page-param="page"]/@data-max-page')
    return problems, int(pages[0]) if pages else 1


def random_problem(jar, difficulty, first, page_count):
    if page_count == 1:
        return random.choice(first)

    last, last_count = website_problems(jar, difficulty, page_count)
    if last_count != page_count or not 0 < len(last) <= len(first):
        raise ValueError("Kattis results changed between pages. Run kattis next again.")
    # All but the last page are full. Sample an index over the whole result set.
    page_index, index = divmod(random.randrange((page_count - 1) * len(first) + len(last)), len(first))
    page = page_index + 1
    if page == 1:
        return first[index]
    if page == page_count:
        return last[index]
    problems, count = website_problems(jar, difficulty, page)
    if count != page_count or len(problems) != len(first):
        raise ValueError("Kattis results changed between pages. Run kattis next again.")
    return problems[index]


def login(difficulty=None):
    import getpass
    import http.cookiejar
    from http.cookies import CookieError, SimpleCookie
    import requests

    if not sys.stdin.isatty():
        raise ValueError("Run kattis login in an interactive terminal to set up the website session.")
    print("Website session setup (submission credentials stay unchanged):\n"
          "1. Open https://open.kattis.com/problems and sign in.\n"
          "2. Open browser developer tools (F12), select Network, then reload.\n"
          "3. Select the /problems document request. Under Request Headers,\n"
          "   copy only the Cookie header value.\n"
          "4. Paste it below. Input is hidden; do not paste it into chat.", file=sys.stderr)
    value = getpass.getpass("Cookie header (hidden): ").strip()
    if value.lower().startswith("cookie:"):
        value = value.split(":", 1)[1].strip()
    parsed = SimpleCookie()
    try:
        parsed.load(value)
    except CookieError:
        raise ValueError("Invalid Cookie header. Run kattis login to try again.") from None
    if not parsed:
        raise ValueError("No cookies found. Run kattis login to try again.")
    path = Path.home() / ".kattis-cookies.txt"
    jar = http.cookiejar.MozillaCookieJar(str(path))
    for name, item in parsed.items():
        jar.set_cookie(requests.cookies.create_cookie(
            name, item.value, domain="open.kattis.com", secure=True))
    result = website_problems(jar, difficulty)
    path.touch(mode=0o600, exist_ok=True)
    path.chmod(0o600)
    jar.save(ignore_discard=True)
    print("Website session verified and saved privately. You can close developer tools.", file=sys.stderr)
    return jar, result


def next_problem():
    import http.cookiejar

    path = Path.home() / ".kattis-cookies.txt"
    settings = read_settings()
    difficulty = settings["difficulty"]
    result = None
    if path.is_file():
        jar = http.cookiejar.MozillaCookieJar(str(path))
        try:
            jar.load(ignore_discard=True)
        except (OSError, ValueError):
            pass
        else:
            try:
                result = website_problems(jar, difficulty)
            except ValueError:
                pass
    if result is None:
        if not sys.stdin.isatty():
            raise ValueError("Website session missing or expired. Run kattis login in your terminal.")
        print("This command needs a current website session.", file=sys.stderr)
        if input_on_stderr("Set it up now? [Y/n] ").lower() not in ("", "y", "yes"):
            raise ValueError("Session setup cancelled. Run kattis login when ready.")
        jar, result = login(difficulty)
    problems, page_count = result
    if not problems:
        raise ValueError("No unsolved problems match these settings. Run kattis config to view them.")
    if settings["next"] == "random":
        problem = random_problem(jar, difficulty, problems, page_count)
    else:
        problem = problems[0]
    print(f"Next unsolved: {problem}", file=sys.stderr)
    go(problem)


def input_on_stderr(prompt):
    print(prompt, end="", file=sys.stderr, flush=True)
    return input().strip()


def solution():
    source = Path.cwd() / f"{Path.cwd().name}.py"
    if not source.is_file():
        raise ValueError("Run this command inside a problem folder.")
    return source


def run(input_file=None, capture=False):
    command = [sys.executable, str(solution())]
    if input_file is None:
        return subprocess.run(command)
    path = Path(input_file)
    if not path.is_file():
        path = Path(str(path) + ".in")
    with path.open("rb") as stream:
        return subprocess.run(command, stdin=stream,
                              stdout=subprocess.PIPE if capture else None)



def output_matches(actual, expected):
    actual, expected = actual.split(), expected.split()
    if len(actual) != len(expected):
        return False
    for a, b in zip(actual, expected):
        if a == b:
            continue
        try:
            x, y = Decimal(a.decode("ascii")), Decimal(b.decode("ascii"))
            if not (x.is_finite() and y.is_finite()):
                return False
            if re.fullmatch(rb"[+-]?\d+", a) and re.fullmatch(rb"[+-]?\d+", b):
                if x != y:
                    return False
            elif abs(x - y) > max(Decimal("1e-6"), abs(y) * Decimal("1e-6")):
                return False
        except (DecimalException, UnicodeDecodeError):
            return False
    return True


def test():
    solution()
    cases = sorted(Path.cwd().glob("*.in"), key=natural_key)
    if not cases:
        print("No sample inputs found.")
        return 1
    failed = 0
    for case in cases:
        answer = case.with_suffix(".ans")
        if not answer.is_file():
            print(f"{case.name}: FAIL (missing {answer.name})")
            failed += 1
            continue
        expected = answer.read_bytes()
        result = run(case, capture=True)
        passed = result.returncode == 0 and output_matches(result.stdout, expected)
        print(f"{case.name}: {'PASS' if passed else 'FAIL'}", flush=True)
        if not passed:
            failed += 1
            print("".join(unified_diff(
                expected.decode(errors="replace").splitlines(keepends=True),
                result.stdout.decode(errors="replace").splitlines(keepends=True),
                fromfile=answer.name, tofile="actual")), end="")
    print(f"{len(cases) - failed}/{len(cases)} passed")
    return int(failed > 0)


def submit(arguments):
    files = [] if any(arg in ("-h", "--help") for arg in arguments) else [str(solution())]
    if not CLIENT.exists():
        source = download(CLIENT_URL)
        CLIENT.parent.mkdir(exist_ok=True)
        CLIENT.write_bytes(source)
    return subprocess.call([sys.executable, str(CLIENT), *files, *arguments])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("get", "go", "next", "config", "login", "run", "test", "submit"))
    parser.add_argument("arguments", nargs=argparse.REMAINDER,
                        help="get/go: problem IDs; run: optional input; submit: official options")
    args = parser.parse_args()
    try:
        if args.command == "submit":
            return submit(args.arguments)
        if args.command == "get":
            if not args.arguments:
                parser.error("get requires at least one problem ID")
            for problem in args.arguments:
                get(problem)
        elif args.command == "go":
            if len(args.arguments) != 1:
                parser.error("go requires one problem ID")
            go(args.arguments[0])
        elif args.command == "next":
            if args.arguments:
                parser.error("next takes no arguments")
            next_problem()
        elif args.command == "config":
            config(args.arguments)
        elif args.command == "login":
            if args.arguments:
                parser.error("login takes no arguments")
            login()
        elif args.command == "run":
            if len(args.arguments) > 1:
                parser.error("run accepts at most one input file")
            return run(*args.arguments).returncode
        elif args.command == "test":
            if args.arguments:
                parser.error("test runs from the current problem folder; no ID needed")
            return test()
    except (OSError, URLError, BadZipFile, ValueError, EOFError) as error:
        parser.exit(1, f"{error}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
