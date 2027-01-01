"""Walk all worksheets at 320 px on a local replica of the course URL, then reload."""
import os
from pathlib import Path
import sys
from urllib.parse import unquote, urlsplit

from playwright.sync_api import sync_playwright


root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[2]
base = "https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/"
errors = []


def local(route):
    # The origin and subdirectory matter for storage, relative URLs and fragments.
    url = route.request.url
    if url.startswith(base):
        relative = unquote(urlsplit(url[len(base):]).path) or "index.html"
        file = (root / relative).resolve()
        if file.is_dir():
            file = (file / "index.html").resolve()
        if file.is_relative_to(root) and file.is_file():
            route.fulfill(path=file)
            return
    errors.append(url)
    route.abort()


def go(page, fragment):
    page.locator(f'a[href="{fragment}"]:visible').first.click()
    page.wait_for_function("value => location.hash === value", arg=fragment)
    if not page.evaluate("document.documentElement.scrollWidth <= innerWidth+1"):
        raise ValueError(f"Horizontal overflow at {fragment}")


def walk(page, meetings, replay=False):
    for i, (title, date) in enumerate(meetings, 1):
        go(page, f"#session/{i}")
        page.wait_for_selector(f'a[href="#workbook/{i}"]')
        visible = page.locator("body").inner_text()
        if title not in visible or date.upper() not in visible.upper():
            raise ValueError(f"Wrong meeting {i}")
        go(page, f"#workbook/{i}")
        answer = page.locator("#self-check input").first
        for j, text in enumerate((f"Estimate {i} α", f"Check {i} π")):
            field = page.locator(f"#work-{j}")
            if replay:
                if field.input_value() != text:
                    raise ValueError(f"Changed response {i}, field {j+1}")
            else:
                field.fill(text)
        if replay:
            if not answer.is_checked():
                raise ValueError(f"Lost choice {i}")
        else:
            answer.check()
            page.locator("#self-check button").click()
            if not page.locator("#reason").inner_text():
                raise ValueError(f"No feedback for choice {i}")
        go(page, f"#session/{i}")
        go(page, "#calendar")


def main():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM"))
        ctx = browser.new_context(viewport={"width": 320, "height": 800}, service_workers="block")
        ctx.route("**/*", local)
        page = ctx.new_page()
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(base + "#calendar")
        page.wait_for_selector('a.meeting[href="#session/1"]')
        meetings = page.evaluate("AMM_MEETINGS.map(x => [x.title, x.date])")
        if len(meetings) != 15:
            raise ValueError("Check the number of meetings")
        walk(page, meetings)
        page.reload()
        walk(page, meetings, replay=True)
        browser.close()
    if errors:
        raise ValueError(errors)
    print("15 meetings, 30 entries and 15 choices survived a reload at 320 px.")


if __name__ == "__main__":
    main()
