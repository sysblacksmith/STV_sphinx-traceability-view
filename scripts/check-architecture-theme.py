"""Check linked architecture exports under light and dark Firefox preferences.

Requires the documented browser environment (Selenium, Firefox, geckodriver).
Run after scripts/export-architecture.ps1. No dependencies are downloaded.
"""
from pathlib import Path
import argparse
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.support.ui import WebDriverWait

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--screenshots', type=Path)
args = parser.parse_args()
if args.screenshots:
    args.screenshots.mkdir(parents=True, exist_ok=True)
for preference, name in ((1, 'dark'), (0, 'light')):
    options = Options()
    options.add_argument('-headless')
    options.set_preference('ui.systemUsesDarkTheme', preference)
    with webdriver.Firefox(options=options) as browser:
        browser.set_window_size(1440, 1100)
        for source in sorted((ROOT / 'docs/architecture/diagrams').glob('*.svg')):
            browser.get(source.as_uri())
            WebDriverWait(browser, 10).until(
                lambda d: d.execute_script('return document.readyState') == 'complete')
            result = browser.execute_script("""
                const root=document.documentElement, s=getComputedStyle(root);
                const colors=Array.from(document.querySelectorAll('text, foreignObject div'))
                  .filter(e=>e.textContent.trim()).map(e=>getComputedStyle(e).color);
                return {dark:matchMedia('(prefers-color-scheme: dark)').matches,
                        scheme:s.colorScheme, background:s.backgroundColor, colors};
            """)
            assert result['dark'] == bool(preference), result
            assert result['scheme'] == 'light', (source.name, result)
            assert result['background'] == 'rgb(255, 255, 255)', (source.name, result)
            assert result['colors'] and all(c != 'rgb(255, 255, 255)' for c in result['colors']), (source.name, result)
            if args.screenshots:
                browser.save_screenshot(str(args.screenshots / f'{source.stem}-{name}.png'))
            print(f'{source.name}: white canvas and nonwhite text under {name} preference')
