# Generates the project pages (projects/*.html) from one template. Run: python tools/make_pages.py
# Every project fact comes from that project's own README or CI runs.
import html
import os
import re
import sys
from urllib.parse import quote

# Repository root (this file lives in tools/)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'projects')
GH = 'https://github.com/niranjankagri/'
e = html.escape
sys.path.insert(0, os.path.dirname(__file__))
from components import ci_status, footer, header, readable_date, stylesheet, script_asset  # noqa: E402
from portfolio_content import FLAGSHIP_STORIES  # noqa: E402
from project_data import PROJECTS, QI_REPORT_SNAPSHOT  # noqa: E402


def ul(items):
    """An HTML list of the given items (already HTML)."""
    return '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'


def table(rows, head):
    """A scrollable HTML table with a header row."""
    h = ''.join(f'<th scope="col">{c}</th>' for c in head)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="table-wrap"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


def page(p):
    """The whole detail page of one featured project, built from its entry in PROJECTS."""
    repo = GH + p['repo']
    sections = [
        ('purpose', 'Purpose', p['purpose']),
        ('stack', 'Technology stack', table(p['stack'], ['Area', 'Tools'])),
        ('architecture', 'Architecture overview', p['architecture']),
        *p.get('extra', []),
        ('decisions', 'Key engineering decisions', ul(p['decisions'])),
        ('features', 'Implemented features', ul(p['features'])),
        ('run', 'Setup and execution', p['run']),
        ('results', 'Sample test results', p['results']),
        ('ci', 'CI workflow', p['ci']),
        ('limitations', 'Known limitations and future improvements',
         '<h3>Limitations</h3>' + ul(p['limits']) + '<h3>Next steps</h3>' + ul(p['next'])),
    ]
    body = ''.join(f'<section aria-labelledby="{i}"><h2 id="{i}">{t}</h2>{c}</section>' for i, t, c in sections)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p['title'])} · Niranjan Kumar Agri</title>
<meta name="description" content="{e(p['summary'])}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%234f43d6'/%3E%3Ctext x='32' y='42' font-family='Segoe UI,Arial' font-size='28' font-weight='700' fill='white' text-anchor='middle'%3ENA%3C/text%3E%3C/svg%3E">
{stylesheet('../')}
<script>try{{var t=localStorage.getItem('na-theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="nav">
  <div class="wrap">
    <a class="home" href="../"><picture><source srcset="../img/avatar-2026-10c.webp" type="image/webp"><img class="avatar" src="../img/avatar-2026-10c.jpg" alt="" width="40" height="40"></picture>Niranjan Kumar Agri</a>
    <nav aria-label="Sections"><a href="../#projects">Projects</a><a href="../#experience">Experience</a><a href="../#contact">Contact</a></nav>
    <button class="theme" id="theme" type="button" aria-label="Switch between light and dark mode">◐</button>
  </div>
</header>
<main id="main" class="wrap page">
  <p class="crumbs"><a href="../#projects">← All projects</a></p>
  <p class="eyebrow">{e(p['eyebrow'])}</p>
  <h1>{e(p['title'])}</h1>
  <p class="lead">{e(p['summary'])}</p>
  <p><a href="{repo}/actions/workflows/{p['workflow']}" aria-label="Open workflow history for {e(p['title'])}"><img class="ci" width="150" height="20" src="{repo}/actions/workflows/{p['workflow']}/badge.svg" alt="GitHub Actions workflow badge"></a></p>
  <div class="btns" style="margin:18px 0 26px">
    <a class="btn primary" href="{repo}" target="_blank" rel="noopener">View source code</a>
    <a class="btn" href="{repo}#readme" target="_blank" rel="noopener">View documentation</a>
    <a class="btn" href="{repo}/blob/main/{p['report']}" target="_blank" rel="noopener">View test report</a>
  </div>
  {body}
</main>
<footer>© 2026 Niranjan Kumar Agri · <a href="../">Portfolio home</a></footer>
{script_asset('theme.js', '../')}
</body>
</html>
'''


def fig(src, alt, caption, media_label=None):
    """Build a lazy, captioned static image with a keyboard accessible viewer."""
    import hashlib
    identity = src + '|' + str(caption) + '|' + str(media_label)
    slug = 'image-' + hashlib.sha1(identity.encode('utf-8')).hexdigest()[:12]
    legacy_slug = 'image-' + hashlib.sha1(src.encode('utf-8')).hexdigest()[:12]
    if media_label is None:
        if src.lower().endswith('.svg') or 'architecture' in src.lower() or 'data-flow' in src.lower():
            media_label = 'Architecture diagram'
        elif 'dashboard' in src.lower():
            media_label = 'Dashboard screenshot'
        elif 'ci-' in src.lower() or 'jenkins-stages' in src.lower():
            media_label = 'CI workflow screenshot'
        else:
            media_label = 'Test report screenshot'
    width, height = (1040, 520) if src.lower().endswith('.svg') else (960, 600)
    label_id = slug + '-caption'
    return (f'<figure data-legacy-anchor="{legacy_slug}"><button class="figure-trigger" type="button" data-image-dialog="{slug}" '
            f'aria-haspopup="dialog" aria-label="Open {e(media_label.lower(), quote=True)}: {e(alt, quote=True)}">'
            f'<img src="{e(src, quote=True)}" alt="{e(alt, quote=True)}" loading="lazy" width="{width}" height="{height}">'
            f'<span class="sr-only">Open image viewer</span></button>'
            f'<figcaption><b>{e(media_label)}.</b> {caption} <span class="capture-note">Static image; capture date is not recorded in the portfolio data.</span></figcaption></figure>'
            f'<dialog class="image-viewer" id="{slug}" aria-labelledby="{label_id}">'
            f'<form method="dialog"><button type="button" data-dialog-close aria-label="Close image viewer">Close</button></form>'
            f'<img src="{e(src, quote=True)}" alt="{e(alt, quote=True)}" width="{width}" height="{height}">'
            f'<p class="viewer-caption" id="{label_id}"><b>{e(media_label)}.</b> {caption} Static image; capture date is not recorded in the portfolio data.</p></dialog>')

ENTERPRISE_SVG = '''<div class="diagram" role="img" aria-label="Architecture: tests use pages, API services and database queries, which use components, an API client and a query executor, which use the driver and configuration; the browsers run locally or on Selenium Grid and drive the ShopEase UI; the API client calls the ShopEase API; the query executor reads the database; tests write evidence into the Allure report.">
<svg viewBox="0 0 760 330" xmlns="http://www.w3.org/2000/svg">
  <rect x="20" y="20" width="150" height="46" rx="10"/><text x="95" y="48" text-anchor="middle">Tests (TestNG)</text>
  <rect x="20" y="96" width="150" height="62" rx="10"/><text x="95" y="122" text-anchor="middle">Pages · API services</text><text x="95" y="142" text-anchor="middle">· DB queries</text>
  <rect x="20" y="188" width="150" height="62" rx="10"/><text x="95" y="214" text-anchor="middle">Components · ApiClient</text><text x="95" y="234" text-anchor="middle">· QueryExecutor · Waits</text>
  <rect x="20" y="268" width="150" height="46" rx="10"/><text x="95" y="296" text-anchor="middle">Driver · Config</text>
  <line x1="95" y1="66" x2="95" y2="96"/><line x1="95" y1="158" x2="95" y2="188"/><line x1="95" y1="250" x2="95" y2="268"/>
  <rect class="ext" x="260" y="268" width="210" height="46" rx="10"/><text x="365" y="290" text-anchor="middle">Browsers</text><text class="lbl" x="365" y="306" text-anchor="middle">local or Selenium Grid (Docker)</text>
  <path d="M170 291 H260"/><text class="lbl" x="215" y="284" text-anchor="middle">WebDriver</text>
  <rect class="ext" x="560" y="268" width="180" height="46" rx="10"/><text x="650" y="296" text-anchor="middle">ShopEase UI</text>
  <path d="M470 291 H560"/>
  <rect class="ext" x="560" y="188" width="180" height="46" rx="10"/><text x="650" y="216" text-anchor="middle">ShopEase REST API</text>
  <rect class="ext" x="560" y="108" width="180" height="46" rx="10"/><text x="650" y="136" text-anchor="middle">Database (H2)</text>
  <path d="M170 219 H480"/><path d="M480 131 V219"/><path d="M480 131 H560"/><path d="M480 211 H560"/>
  <text class="lbl" x="520" y="124" text-anchor="middle">JDBC</text><text class="lbl" x="520" y="204" text-anchor="middle">REST</text>
  <text class="lbl" x="325" y="212" text-anchor="middle">ApiClient · QueryExecutor</text>
  <rect class="ext" x="560" y="20" width="180" height="46" rx="10"/><text x="650" y="48" text-anchor="middle">Allure report</text>
  <path d="M170 43 H560" stroke-dasharray="5 4"/><text class="lbl" x="365" y="36" text-anchor="middle">evidence: steps, requests, rows, screenshots, logs</text>
  <text class="lbl" x="650" y="92" text-anchor="middle">application under test (same repository)</text>
</svg></div>'''

# Reuse the featured diagram as a small, standalone preview asset.
_svg_match = re.search(r'<svg\b.*?</svg>', ENTERPRISE_SVG, flags=re.DOTALL)
if _svg_match:
    _enterprise_svg = _svg_match.group(0)
    _root_end = _enterprise_svg.find('>')
    _enterprise_svg = (_enterprise_svg[:_root_end] + ' role="img" aria-labelledby="enterprise-architecture-title">'
        '<title id="enterprise-architecture-title">Enterprise automation framework architecture</title>'
        '<style>text{font-family:system-ui,-apple-system,"Segoe UI",sans-serif;font-size:13px;fill:#14131f}.lbl{fill:#5a5970;font-size:11.5px}rect{fill:#fff;stroke:#4338ca;stroke-width:1.5}rect.ext{stroke:#0f6e6a;stroke-dasharray:4 3}path,line{stroke:#5a5970;stroke-width:1.4;fill:none}</style>' + _enterprise_svg[_root_end + 1:])
    with open(os.path.join(ROOT, 'img', 'enterprise-architecture.svg'), 'w', encoding='utf-8', newline='\n') as _asset:
        _asset.write(_enterprise_svg)


PAGES = {
 'enterprise': dict(
  repo='enterprise-test-automation-framework', workflow='nightly.yml', report='docs/images/report-overview.png',
  eyebrow='Featured project 1 · Java · UI, API, database',
  title='Enterprise Test Automation Framework',
  summary='A production-style test automation platform: UI, API, database, integration and end-to-end tests of one application, with parallel execution, evidence-rich reporting, Docker + Selenium Grid and GitHub Actions pipelines.',
  purpose='<p>Shows how a test platform for a real product is designed, built, documented and operated, not just a test suite. '
          'It tests <b>ShopEase Admin</b>, a small shop back office kept in the same repository, so one business record can be checked '
          'through the UI, the REST API and the database. It is a portfolio project, not a framework running in a company.</p>',
  stack=[['Language / build', 'Java 17, Maven (multi-module)'], ['Test runner', 'TestNG 7.13'], ['UI', 'Selenium 4 (local and Selenium Grid)'],
         ['API', 'REST Assured 7, Jackson, JSON Schema validation'], ['Database', 'JDBC (H2), parameterised queries'], ['Assertions / data', 'AssertJ, Datafaker, JSON and CSV files'],
         ['Logging / reporting', 'SLF4J + Logback per thread and test; Allure 3'], ['Containers', 'Docker, docker compose, Selenium Grid (hub + Chrome, Firefox, Edge nodes)'],
         ['CI/CD', 'GitHub Actions, Dependabot, dependency review, Checkstyle']],
  architecture=ENTERPRISE_SVG + '<p>Layers depend downwards only: tests contain no Selenium, HTTP or SQL. The repository documents the architecture in '
          '<a href="https://github.com/niranjankagri/enterprise-test-automation-framework/blob/main/docs/architecture.md" target="_blank" rel="noopener">docs/architecture.md</a> '
          'and 21 architecture decision records in '
          '<a href="https://github.com/niranjankagri/enterprise-test-automation-framework/tree/main/docs/adr" target="_blank" rel="noopener">docs/adr</a>.</p>',
  extra=[('layers', 'Layers and responsibilities', table([
            ['Tests', 'What is checked, in business terms; no Selenium, HTTP or SQL', '<code>tests/api</code>, <code>tests/ui</code>, <code>tests/db</code>, <code>tests/integration</code>, <code>tests/e2e</code>'],
            ['Pages, API services, DB queries', 'One class per screen, API resource or query area; the only place that knows locators, endpoints and SQL', 'page objects, service objects, query classes'],
            ['Components and clients', 'Reusable UI components, the REST client, the query executor, waits on real state', '<code>ApiClient</code>, <code>QueryExecutor</code>, components'],
            ['Driver and configuration', 'Browser per thread (local or Grid), layered configuration, secrets from the environment', '<code>DriverFactory</code>, configuration loader'],
            ['Execution and evidence', 'Retry policy for infrastructure failures, logging, Allure steps and attachments', 'listeners, <code>SecretMasker</code>, Allure'],
          ], ['Layer', 'Responsibility', 'Examples'])),
         ('configuration', 'Configuration and execution',
          '<p>Settings are layered: defaults, an environment (<code>-Denv=qa</code>), then system properties, so the same tests run on a laptop, in Docker, against Grid or in CI without edits. Examples: <code>-Dbrowser=firefox</code>, <code>-Dthreads=4</code>, <code>-Dsuite=smoke</code>, <code>-Dexecution=remote -Dgrid.url=...</code>.</p>'
          '<p><b>Parallel execution:</b> one browser per thread, unique data per test, per-thread clean-up and logs; the full suite took about 242 s serial, 171 s with 2 threads and 148 s with 4 (clean clone).</p>'
          '<p><b>Retries:</b> only transient infrastructure failures (browser start-up, lost sessions, refused connections) are retried, for test methods and for browser start-up; assertion failures and wait timeouts never are, and every retry is visible in the report.</p>'
          '<p><b>Reporting:</b> Allure shows every UI action, API call (request and response attached) and SQL query as a step; failed UI tests get screenshot, URL, page source and browser console; failures are categorised (configuration, infrastructure, timeout, authentication, database, UI, API, assertion); logs mask secrets.</p>')],
  decisions=['Test at the cheapest level (API) and check consistency across UI, API and database',
             'Every test owns its data: independent, parallel-safe, no order dependencies, no shared fixtures, no sleeps',
             'Retry only transient infrastructure failures (browser start-up, lost sessions, refused connections); assertion failures and wait timeouts never',
             'Every failure explains itself: steps, request/response, rows, screenshot, log, environment and build in the report',
             'Same tests everywhere: laptop, Docker, Grid and CI are configured, never edited',
             'Cloud device farms deferred on purpose; Grid covers remote browsers'],
  features=['Earlier inventory (12 Oct 2026): 169 TestNG test executions from 124 test methods (data-driven tests run once per data row), all passing in that scheduled nightly run; by package, without overlap: API 57, UI 48, database 13, integration 9, end-to-end 2, framework unit tests 40. Evidence: <a href="https://github.com/niranjankagri/enterprise-test-automation-framework/actions/runs/38226623404" target="_blank" rel="noopener">nightly run 38226623404</a>',
            'Named suites (TestNG groups, which overlap): smoke 20, sanity 11, regression 121',
            'Parallel execution: one browser per thread; full suite about 242 s serial, 171 s with 2 threads, 148 s with 4 (clean clone)',
            'Allure report with every UI action, API call and SQL query as a step, failure categories and an environment panel',
            'Secrets masked in every log line, report attachment and failure message',
            'Docker compose: application, Selenium hub, Chrome/Firefox/Edge nodes and the test runner'],
  run='<pre><code>mvn clean test                                   # full suite, local app, Chrome\nmvn clean test -Dsuite=smoke -Dheadless=true     # one suite\nmvn clean test -Dbrowser=firefox -Dthreads=4     # another browser, 4 threads\ndocker compose -f docker/docker-compose.yml up --build --abort-on-container-exit --exit-code-from tests</code></pre>'
      '<p>Requirements: JDK 17+, Maven 3.9+, Chrome or Edge; Node.js for the Allure CLI. Full instructions in the '
      '<a href="https://github.com/niranjankagri/enterprise-test-automation-framework#running-tests" target="_blank" rel="noopener">README</a>.</p>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/enterprise-test-automation-framework/main/docs/images/report-overview.png',
              'Allure overview of a smoke run', 'Allure overview of a smoke run with one deliberately failing demo check.')
          + fig('https://raw.githubusercontent.com/niranjankagri/enterprise-test-automation-framework/main/docs/images/grid-ui.png',
              'Selenium Grid console with Chrome, Firefox and Edge nodes', 'The Docker Selenium Grid used by the nightly run.'),
  ci='<p>Five workflows: <b>CI</b> on pull requests (compile with warnings as errors, Checkstyle, unit tests, smoke, dependency review), '
     '<b>Main</b> on every push (API, UI, smoke on Edge), <b>Nightly</b> (full suite on Chrome, regression on Firefox and Edge, and regression on Docker + Grid), '
     'plus report publishing and a manual suite runner.</p>'
     + fig('https://raw.githubusercontent.com/niranjankagri/enterprise-test-automation-framework/main/docs/images/ci-nightly.png',
           'Nightly workflow with every job green', 'A nightly run: every job green, including Docker + Selenium Grid.'),
  limits=['Cloud device farms are not integrated (deliberate, see the decision records)',
          'The demo application uses an in-memory H2 database and demo-grade security; it is not a production deployment.',
          'Allure steps are at user-action level; no business-level step names yet'],
  next=['BrowserStack or LambdaTest as another remote target', 'Allure report with history on GitHub Pages',
        'Contract tests (OpenAPI) and performance smoke tests in the nightly run', 'Accessibility checks (axe) on key pages', 'PostgreSQL in Docker'],
 ),
 'playwright-typescript': dict(
  repo='playwright-typescript-framework', workflow='ci.yml', report='docs/images/report-overview.png',
  eyebrow='Featured project 2 · TypeScript · Web + API',
  title='Playwright + TypeScript Framework',
  summary='UI and API test automation for a demo web shop (Angular front end + REST API) with Playwright Test and strict TypeScript: 51 unique tests and 99 test executions per full run on Chromium, Firefox and WebKit, including 4 visual regression tests.',
  purpose='<p>Tests the <a href="https://practicesoftwaretesting.com" target="_blank" rel="noopener">Practice Software Testing Toolshop</a>, '
          'a public demo shop built for testers, through its UI and its REST API, to show modern TypeScript test design: page objects, fixtures, typed API contracts and network control.</p>',
  stack=[['Test runner', 'Playwright Test 1.65'], ['Language', 'TypeScript 6, strict mode'], ['API contracts', 'zod 4 schemas (also the TypeScript types)'],
         ['Static checks', 'tsc, ESLint (type-aware, eslint-plugin-playwright), Prettier'], ['CI', 'GitHub Actions: checks, then sharded api/chromium/firefox/webkit/visual jobs in parallel, then one merged report']],
  architecture='<pre><code>tests/api/*.api.spec.ts   tests/ui/*.spec.ts\n        │                         │\n  fixtures/test.ts (page objects, API clients, test user, loggedIn option)\n        │                         │\n  api/ AuthApi · ProductsApi · CartsApi        pages/ + components/HeaderComponent\n  + zod schemas                                + @step decorator\n        │                         │\n     REST API                 Browser (3 engines)</code></pre>',
  decisions=['Fixtures instead of <code>new</code>: tests declare what they need; API tests never start a browser',
             'Login through the API per test (token injected before page load); a saved login was not used because the shop\'s tokens expire after 5 minutes',
             'zod schemas validate every response and provide the types, so contract and code cannot drift; they found a real inconsistency between two endpoints',
             '<code>@step</code> decorator on page-object methods for readable reports and traces; passwords never in step titles',
             'Each worker registers its own customer, so no shared credentials and no collisions in parallel runs',
             'Visual baselines made and checked on Linux in CI only (fonts differ per OS); one component per image, so a change in one place does not fail every test'],
  features=['Login, catalogue search/filter/sort, product, full checkout of two products, guest sign-in step',
            'Network tests: mocked product list, empty list, 500 error, inspection of requests the front end sends',
            'API tests: registration, JWT login, paging contract, carts with 422 validation and a business rule, 404s',
            'Visual regression: header, login form (empty and with errors) and product cards compared with screenshot baselines; mocked data and a fixed product image keep the baselines stable',
            'Exact money maths in cents; tags for smoke, negative, e2e, hybrid, network and visual runs'],
  run='<pre><code>npm ci\nnpx playwright install --with-deps\nnpm test                 # API + 3 browsers\nnpm run test:api         # API only\nnpm run check            # typecheck + lint + format (what CI runs first)</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/playwright-typescript-framework/main/docs/images/report-overview.png',
              'Playwright HTML report overview', 'Merged Playwright HTML report of a full run.'),
  ci='<p>One workflow: static checks first, then eight parallel shards (API, Chromium, Firefox and WebKit split in two each, visual), one merged result per project, and a single merged HTML report kept as an artifact.</p>',
  next=['Publish the merged HTML report to GitHub Pages', 'Visual checks in more than one browser'],
 ),
 'appium': dict(
  repo='appium-framework', workflow='tests.yml', report='docs/images/report-overview.png',
  eyebrow='Featured project 4 · Java · Android',
  title='Appium Android Framework',
  summary='Android test automation with Appium 3, Java 17 and TestNG for the Sauce Labs My Demo App: 40 TestNG methods, with three demo-app defects retained as regression checks.',
  purpose='<p>Shows mobile test automation end to end: setup on Windows without Android Studio, screen objects, device behaviour, evidence for every failure, and an Android emulator in CI.</p>',
  stack=[['Mobile automation', 'Appium 3.8 server, UiAutomator2 driver 8.7, Appium Java client 11'], ['Test runner', 'TestNG 7.12 (groups, suites, retry analyzer)'],
         ['Device', 'Android 15 emulator (API 35), or a real phone over USB'], ['Reporting', 'Custom HTML report with steps, screenshots and screen recordings'],
         ['CI', 'GitHub Actions with reactivecircus/android-emulator-runner']],
  architecture='<pre><code>Tests (TestNG) ──▶ Screen objects + Header component + Device actions\n                        │\n                   BaseScreen (wait, tap, type, scroll, log each step)\n                        │\n                   DriverManager (one session per thread; app data cleared before each test)\n                        │\n        Appium server ──▶ UiAutomator2 ──▶ emulator / phone</code></pre>'
               '<p>Design reasons, and the failures that shaped them, are in '
               '<a href="https://github.com/niranjankagri/appium-framework/blob/main/docs/framework-design.md" target="_blank" rel="noopener">docs/framework-design.md</a>.</p>',
  decisions=['One Appium session per thread, reset per test with <code>mobile: clearApp</code> (about 2 s instead of 5–10 s for a new session)',
             'Locators: resource ids first, accessibility ids next, UiAutomator text only where there is no id, never XPath',
             'Swipe-based scrolling in both directions with end-of-list detection, because the app\'s list is not marked scrollable',
             'Retry only when Android shows "app isn\'t responding"; assertion failures are never retried',
             'Known app bugs kept as tests that assert the correct behaviour, outside the main suite'],
  features=['Login, sorting, cart and a full checkout with the order total checked as cart total + delivery (BigDecimal)',
            'Device tests: back button, background and resume, cold start, rotation lock, keyboard',
            '17 interview scenario tests: locator strategies, W3C gestures, permission dialogs, mocked GPS, files, logcat, WebView context',
            'Every failure keeps a screenshot and a screen recording in the report'],
  run='<pre><code>scripts/get-app.sh                           # downloads the pinned APK\nemulator -avd Pixel_API_35 -no-snapshot-save\nappium --use-plugins=inspector --allow-cors\nmvn test                                     # 40 TestNG methods, about 16 min locally\nmvn test -DsuiteXmlFile=known-bugs.xml       # the 3 known app bugs</code></pre>'
      '<p>Full setup guide: <a href="https://github.com/niranjankagri/appium-framework/blob/main/docs/setup.md" target="_blank" rel="noopener">docs/setup.md</a>.</p>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/appium-framework/main/docs/images/report-overview.png',
              'Appium report: 40 of 40 test executions passed', '40 of 40 Android 15 emulator test executions passed.')
          + '<h3 id="bugs">Bugs found in the demo app (My Demo App 2.3.0)</h3>'
          + ul(['Opening the 7th or a later catalog product crashes the app (<code>ArrayIndexOutOfBoundsException</code>, from logcat)',
                'The product quantity can be lowered to 0', 'The missing-country message is cut off ("Please provide your")'])
          + fig('https://raw.githubusercontent.com/niranjankagri/appium-framework/main/docs/images/report-failure.png',
              'Report of the crash test with steps, error, screenshot and recording', 'The crash in the report: steps, error, the home screen at failure and the recording.'),
  ci='<p>On every push: Java 17, Node 24, Appium and the driver at the same versions as the setup guide, KVM, an API 35 Pixel 7 emulator with animations off, '
     'totals in the run summary and the report, failure videos and Appium log as an artifact. All 40 test executions pass in about 9.5 minutes.</p>',
  limits=['Android only: iOS needs a Mac with Xcode', 'One device, so the suite runs on one thread (the design supports one device per thread)',
          'WebView screens are checked for their context but not automated inside (needs a matching Chromedriver)'],
  next=['Parallel runs on several emulators (one udid and systemPort per thread)', 'Real-device or device-cloud run', 'iOS screens with shared accessibility ids'],
 ),
 'robot-framework': dict(
  repo='robot-framework-automation', workflow='ci.yml', report='docs/images/report-overview.png',
  eyebrow='Featured project 5 · Python · Keyword-driven',
  title='Robot Framework UI + API',
  summary='UI and API test automation with Robot Framework 7, SeleniumLibrary and RequestsLibrary on the Page Object Model: 30 tests in about 70 seconds with 4 parallel pabot processes.',
  purpose='<p>Shows keyword-driven automation built like maintainable software: the same tool I use at work (Robot Framework + Python), '
          'applied to my own demo shop (<a href="pattern-shop-demo-app.html">Pattern Shop</a>, started from its Docker image in CI) and a public API '
          '(<a href="https://dummyjson.com" target="_blank" rel="noopener">DummyJSON</a>).</p>',
  stack=[['Framework', 'Robot Framework 7'], ['UI', 'SeleniumLibrary 6.9'], ['API', 'RequestsLibrary 0.9'], ['Parallel runs', 'pabot'],
         ['Code quality', 'Robocop linter (documentation required on every test and keyword)'], ['CI', 'GitHub Actions: lint gate, Chrome and Firefox matrix, nightly run']],
  architecture='<pre><code> tests/*.robot           business language, no locators, no HTTP calls\n        │\n pages / components      api service objects\n (locators live here)    (URLs and bodies live here)\n        │                        │\n common.resource + ShopLibrary.py    ApiSession.resource\n        │                        │\n   SeleniumLibrary            RequestsLibrary</code></pre>',
  decisions=['Tests never touch a locator, URL path or HTTP verb; a UI or API change is one edit in one resource file',
             'One page object per screen; shared screen parts (the header) are components',
             'Action keywords do not assert; check keywords say "Should" (Submit Login Form vs Login Error Message Should Be)',
             'Python only where Robot syntax is awkward: money with Decimal, sort checks, random test data'],
  features=['15 UI tests: login, product list and sorting, cart, checkout with the tax maths',
            '15 API tests: auth, products, carts',
            'Argument files for common, CI and smoke runs; tags for selection',
            'Keyword names that read like a manual test script, with documentation on every test and keyword'],
  run='<pre><code>python -m venv .venv &amp;&amp; .venv\\Scripts\\activate\npip install -r requirements.txt\npabot --processes 4 --testlevelsplit --artifacts png --artifactsinsubfolders \\\n      --outputdir results -A args/common.args tests\nrobocop check</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/robot-framework-automation/main/docs/images/report-overview.png',
              'Robot Framework report: 30 tests passed', 'Robot Framework report of a full parallel run.'),
  ci='<p>Lint first (Robocop and a dry run), then the suite on Chrome and Firefox in parallel with pabot, a pass/fail table in the run summary, and the logs as artifacts; also a nightly run.</p>',
  limits=['The API tests run against a public demo API (DummyJSON), whose availability affects results', 'No performance tests in this public project (I use rfswarm for that at work)'],
  next=['A small rfswarm load scenario against Pattern Shop', 'Libdoc keyword documentation published to GitHub Pages'],
 ),
 'playwright-java': dict(
  repo='playwright-framework', workflow='tests.yml', report='docs/images/html-report.png',
  eyebrow='Featured project 3 · Java · Web + API',
  title='Playwright for Java Framework',
  summary='UI, API and network test automation with Playwright for Java and TestNG: my own Pattern Shop and the Restful Booker API, 57 tests run in CI on Chromium, Firefox and WebKit.',
  purpose='<p>Shows Playwright in a Java/TestNG stack, the combination many Java teams move to from Selenium: UI tests on '
          '<a href="pattern-shop-demo-app.html">Pattern Shop</a> (my own demo shop, started from its Docker image in CI), API tests on '
          '<a href="https://restful-booker.herokuapp.com" target="_blank" rel="noopener">Restful Booker</a> through Playwright&#39;s own request context, and network control in the browser.</p>',
  stack=[['Language', 'Java 17'], ['Browser and API automation', 'Playwright for Java 1.63 (Chromium, Firefox, WebKit; APIRequestContext)'],
         ['Test runner', 'TestNG 7.12 (groups, data providers, parallel classes)'], ['JSON', 'Jackson (Java records)'],
         ['Report', 'Custom TestNG IReporter: one HTML file with screenshots, videos and traces'], ['CI', 'GitHub Actions: one job per browser engine']],
  architecture='<pre><code>tests (ui, api, network, interview, framework)\n      │\npages (PageFactory: @TestId, @Role, @Placeholder ...)     api (ApiClient, BookingApi, records)\n      │                                                     │\nBrowserManager: Playwright + browser per thread,     Playwright APIRequestContext\ncontext per test, trace + video\n      │\nChromium / Firefox / WebKit</code></pre>',
  decisions=['One Playwright and browser per thread, a fresh BrowserContext per test: isolated, fast, safe for parallel classes',
             'An annotation-based page factory gives Selenium-style declarative locators; Playwright locators are lazy already',
             'No waits in tests: Playwright auto-waits, and pages only wait for one element unique to the page',
             'API tests create their own bookings and delete them afterwards, so the shared demo API is left as it was',
             'Login failures throw the shop&#39;s own message at once instead of timing out'],
  features=['UI: login (including 5 data-driven rejections), sorting, cart, full checkout with total = item total + tax',
            'API: auth, create, read, update, patch and delete bookings, 403 and 404 cases',
            'Network: images blocked, no failing requests while shopping, mocked responses',
            'Every UI test records a trace and a video; both are kept, with a full-page screenshot, only when the test fails'],
  run='<pre><code>mvn exec:java -Dexec.args="install"   # once: download Chromium, Firefox and WebKit\nmvn clean test                        # all tests, headless Chromium\nmvn clean test -Dbrowser=firefox      # chromium, firefox or webkit\nmvn clean test -Dgroups=api           # one group</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/playwright-framework/main/docs/images/html-report.png',
              'Playwright for Java HTML report', 'The custom HTML report (this run includes the deliberate demo failures).'),
  ci='<p>On every push and pull request: one job each for Chromium, Firefox and WebKit; each installs its browser with the Linux libraries it needs, runs the tests headless and keeps the HTML report plus any failure screenshots, videos and traces as an artifact.</p>',
  limits=['The API tests depend on a public demo API (Restful Booker); the UI tests run against Pattern Shop in CI', 'The report screenshots come from local runs; CI keeps each browser\'s report as an artifact'],
  next=['Publish the HTML report to GitHub Pages', 'Visual comparison of key pages'],
 ),
 'python-pytest': dict(
  repo='python-pytest-framework', workflow='ci.yml', report='docs/images/report-all-passed.png',
  eyebrow='Featured project 6 · Python · API + UI',
  title='Python pytest + Playwright Framework',
  summary='API, UI and hybrid test automation in Python with pytest, Playwright, requests and pydantic: 46 tests of a notes app in about 1 m 45 s with 4 parallel workers, on Chromium, Firefox and WebKit in GitHub Actions.',
  purpose='<p>Shows a Python test stack for one application with a web UI and a REST API on the same backend: the public '
          '<a href="https://practice.expandtesting.com/notes/app" target="_blank" rel="noopener">Expand Testing Notes app</a>. '
          'The API carries most of the checks, the browser checks what a user sees, and hybrid tests check that the two sides agree.</p>',
  stack=[['Language', 'Python 3.12'], ['Test runner', 'pytest 9 (fixtures, markers, parametrize, hooks)'],
         ['Browser automation', 'Playwright for Python 1.63 with pytest-playwright (Chromium, Firefox, WebKit)'],
         ['API', 'requests 2.34 (one Session per client)'], ['Contracts', 'pydantic 2 models with extra fields forbidden'],
         ['Parallel runs and report', 'pytest-xdist, pytest-html (one self-contained file), Playwright traces and videos'],
         ['Code quality and CI', 'ruff (lint + format), GitHub Actions: lint gate, API job, browser matrix, nightly run']],
  architecture='<pre><code>tests/api, tests/ui, tests/e2e        what is checked\n      │  fixtures (tests/conftest.py): throwaway user per test, logged-in client,\n      │  page with ads blocked, page already logged in, report hooks\n      │\nframework/api        NotesApiClient (requests) + pydantic models\nframework/pages      LoginPage, NotesPage (data-testid locators, no assertions), open_page\nframework/data       unique users and notes (uuid)\n      │\nframework/retry      with_retries: timeouts only, safe-to-repeat calls only\nframework/config     URLs, timeouts and attempts from environment variables</code></pre>',
  decisions=['Every test registers its own user through the API and deletes it in teardown, so tests are independent and safe with pytest-xdist on a shared public site',
             'UI tests log in by putting the API token into localStorage before the page loads; the login form itself is tested once',
             'The API client returns raw responses and never asserts, so the same client serves positive and negative tests',
             'pydantic models with extra=&quot;forbid&quot;: an added or renamed field fails a test at once instead of passing silently',
             'Page objects hold data-testid locators and actions; tests assert with Playwright&#39;s retrying expect, with no sleeps anywhere',
             'Demo tests that fail, skip and xfail on purpose carry their own marker and stay out of normal runs',
             'A slow public site is retried, not ignored: only timeouts, only calls that are safe to repeat (page loads, GET/PUT/PATCH/DELETE, login), a timed-out registration starts over with a new user, and assertions are never retried'],
  features=['32 API tests: registration and validation, login, the same 401 for a wrong password and an unknown user, token checks, profile, password change, logout, notes CRUD with PUT and PATCH, bad ids, one user cannot see another user&#39;s notes',
            '9 UI tests: login form, adding, completing, deleting and searching notes',
            '5 hybrid tests: data created through the API shown in the app, changes made in the app checked through the API',
            'HTML report with an embedded screenshot for every failed UI test; Playwright screenshot, video and trace kept for failures',
            'Framework design notes and 86 interview questions with answers linked to the code (Markdown + PDF)'],
  run='<pre><code>python -m venv .venv &amp;&amp; .venv\\Scripts\\activate\npip install -r requirements.txt\nplaywright install chromium firefox webkit\npytest -n 4                              # all 46 tests\npytest -m api                            # API only\npytest -m "ui or e2e" --browser firefox  # browser tests on Firefox\npytest -m demo                           # report demo: 2 failed, 1 skipped, 1 xfailed</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/python-pytest-framework/main/docs/images/report-all-passed.png',
              'pytest-html report: 46 tests passed', 'pytest-html report of a full run: 46 passed.')
          + fig('https://raw.githubusercontent.com/niranjankagri/python-pytest-framework/main/docs/images/report-demo-failures.png',
                'pytest-html report of the demo run with failures, a skip and an xfail',
                'The report demo: a UI failure with its screenshot, an API failure with the API&#39;s message, a strict xfail and a skip.'),
  ci='<p>On every push, pull request and night: ruff lint and format check first, then the API tests and the UI + hybrid tests on Chromium, Firefox and WebKit. To spare the shared public demo site, CI keeps at most four sessions open at once: 2 API workers, 2 UI workers and one browser job at a time. Each job writes a pass/fail table to the run summary and keeps its HTML report and traces as an artifact.</p>',
  limits=['Runs against a shared public demo site: page loads and server round trips get 30 s and timeouts are tried three times, but a longer outage still fails the run',
          'Visual and accessibility checks are not included yet'],
  next=['Accessibility checks with axe-core', 'Publish the HTML report to GitHub Pages'],
 ),
 'k6-performance': dict(
  repo='k6-performance-testing', workflow='perf.yml', report='docs/images/load-dashboard.png',
  eyebrow='Featured project 7 · JavaScript · Performance',
  title='k6 Performance Testing',
  summary='Smoke, load, stress, spike and soak tests with Grafana k6 for a shop API kept in the repository: service level objectives as thresholds that fail the CI job, and a stress test that found a real bottleneck.',
  purpose='<p>Shows how I approach performance testing: one test per question, pass/fail criteria agreed up front, realistic workload models, '
          'and results that lead to a fix. The app under test, a small shop API, is part of the repository, so the tests never put load on '
          'someone else&#39;s server and every CI job measures its own copy.</p>',
  stack=[['Load testing', 'Grafana k6 2.3 (scenarios, executors, checks, thresholds, custom metrics)'],
         ['Scripts', 'JavaScript ES modules (k6 runtime)'], ['App under test', 'QuickShop: Node.js 24 HTTP API, no dependencies, with functional tests'],
         ['Reports', 'k6 web dashboard (HTML), Markdown summary per run, JSON of every metric'],
         ['Code quality and CI', 'ESLint, Prettier, GitHub Actions: lint, smoke gate, load/stress/spike in parallel, nightly soak']],
  architecture='<pre><code>k6/tests/*.js     scenarios (who, how many, which executor) + thresholds (SLOs)\n      │\nk6/lib/flows.js   journeys browse() and buy(): checks, think time, business metrics\nk6/lib/api.js     one function per endpoint, stable name tag per request\nk6/lib/config.js  BASE_URL, PROFILE (ci | full), THINK\n      │\nQuickShop (app/)  started by each CI job; checkout limited by 8 &quot;database connections&quot;</code></pre>',
  decisions=['SLOs per endpoint as thresholds (p95 per endpoint, error rate, checks, business metrics): a missed SLO exits with 99 and fails the job',
             'Visitors in a closed model (ramping-vus) and orders in an open model (arrival rate) in the same test; dropped iterations have a threshold',
             'One login per virtual user, a different test user per VU from a SharedArray, random think time',
             'Each test has a ci size for every push and a full size for a dedicated environment, side by side in the script',
             'The stress test asserts graceful degradation (every order placed or refused with 503, bounded wait), not the normal SLOs'],
  features=['Five test types: smoke (gate), load, stress, spike and soak; soak samples the server&#39;s memory every 10 s',
            'Finding: past about 90 orders/s checkout queued without limit (p95 over 3 s and rising); fixed with load shedding, the slowest checkout is now 624 ms',
            'Regression demo: a 300 ms slower checkout passes every functional check but fails the checkout SLO (p95 425 ms vs 400 ms)',
            'Markdown result table on every CI run page; HTML dashboard and JSON as artifacts',
            'Design notes and 78 interview questions on performance testing and k6, linked to the code (Markdown + PDF)'],
  run='<pre><code>npm install\nnpm start                               # QuickShop on http://localhost:3000\nk6 run k6/tests/smoke.js\nk6 run k6/tests/load.js\nk6 run -e THINK=0 k6/tests/stress.js\nk6 run -e PROFILE=full k6/tests/load.js  # realistic size and duration</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/k6-performance-testing/main/docs/images/stress-before-fix.png',
              'k6 dashboard of the first stress test: response times climb without limit',
              'Stress test before the fix: past the limit, checkout times climb until the abort threshold stops the run.')
          + fig('https://raw.githubusercontent.com/niranjankagri/k6-performance-testing/main/docs/images/stress-after-fix.png',
                'k6 dashboard of the stress test after the fix: response times level off',
                'The same test after adding load shedding: response times level off and every answer is correct.')
          + fig('https://raw.githubusercontent.com/niranjankagri/k6-performance-testing/main/docs/images/regression-demo-summary.png',
                'Markdown summary of the regression demo with the failed checkout threshold',
                'Regression demo: one threshold fails, so the run fails.'),
  ci='<p>On every push and pull request: ESLint, Prettier and the app&#39;s functional tests, then the smoke test as the gate, then the load, stress and spike tests as three parallel jobs, each with its own copy of the app. The soak test runs nightly. Each job writes its result table to the run summary and keeps the HTML dashboard as an artifact.</p>',
  limits=['Shared CI runners are noisy: the CI sizes catch regressions; capacity numbers need dedicated load generators and a production-like environment',
          'The app under test is a demo with simulated latencies'],
  next=['Stream metrics to Grafana (Prometheus remote write) next to server metrics', 'A k6 browser scenario for Web Vitals under load'],
 ),
 'cypress-typescript': dict(
  repo='cypress-typescript-framework', workflow='ci.yml', report='docs/images/report-all-passed.png',
  eyebrow='Featured project 8 · TypeScript · E2E + API + Component',
  title='Cypress + TypeScript Framework',
  summary='End-to-end, API and component tests with Cypress 16 and TypeScript for a React + Node task app kept in the repository: 81 unique Cypress test cases, green in GitHub Actions on Chrome, Firefox and Edge.',
  purpose='<p>Shows what Cypress does best: tests that control the browser&#39;s network, clock and login, and component tests next to '
          'end-to-end tests. The app under test, TaskBoard, is part of the repository, so no public demo site can break a run, '
          'every test can reset the data, and the React components can be mounted on their own.</p>',
  stack=[['Test framework', 'Cypress 16.2 (e2e and component testing)'], ['Language', 'TypeScript 6.0'],
         ['Contracts', 'zod 4 strict schemas'], ['App under test', 'React 19 + Vite 8 web app, Node.js 24 API with no dependencies (and its own node:test tests)'],
         ['Report', 'cypress-mochawesome-reporter: one HTML file per run with failure screenshots'],
         ['Code quality and CI', 'ESLint (type-aware + Cypress rules), Prettier, GitHub Actions with cypress-io/github-action']],
  architecture='<pre><code>cypress/e2e/api, e2e/ui, component     what is checked\n      │\ncypress/pages        LoginPage, BoardPage (data-cy selectors, no assertions)\ncypress/support      commands: resetData, loginAs (cy.session), createTask\n                     api.ts (typed cy.request client), schemas.ts (zod)\n      │\nTaskBoard (app/)     React UI + Node API; POST /api/test/reset before every test</code></pre>',
  decisions=['The app under test lives in the repository: a reset hook and seeded users make every test start from the same data',
             'Login through cy.session with a validate step; the login form itself is tested once',
             'Setup data is created through the API, the screen under test through page objects',
             'zod strictObject contracts: a leaked field fails with its name (checked by leaking a server field on purpose)',
             'cy.intercept for states the real server rarely produces, the real backend for user flows',
             'No fixed waits and no chaining after actions: both are lint errors'],
  features=['31 API tests: login and logout, token checks, tasks CRUD, filters, validation with boundary values, another user&#39;s task answers 404',
            '33 UI tests: login, adding, completing, renaming and deleting tasks (confirm accepted and cancelled), filters, search',
            'Network: slow answers, server errors with Retry, network failure, fixture stub, expired login, request body and header checks',
            'Time: the Overdue badge before, on and after the due date, a 300 ms search debounce and a 3 s toast, with cy.clock',
            '17 component tests: the form, the task row, the filter bar and the toast mounted alone, callbacks recorded with cy.stub()',
            'Framework design notes and 86 interview questions with answers linked to the code (Markdown + PDF)'],
  run='<pre><code>npm ci\nnpm test                  # build the app, start it, run all API + UI tests\nnpm run cy:component      # component tests\nnpm run cy:open           # interactive runner\nnpm run cy:demo           # report demo: 1 pass, 2 fail, 1 skip on purpose</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/cypress-typescript-framework/main/docs/images/report-all-passed.png',
              'Static Cypress report screenshot of one API and UI run: 64 test executions passed; component tests are separate', 'One API and UI run shown in the report; the repository has 81 unique Cypress test cases, including 17 component cases.')
          + fig('https://raw.githubusercontent.com/niranjankagri/cypress-typescript-framework/main/docs/images/failure-screenshot.png',
                'Cypress screenshot of a failed demo test with the command log and the task board',
                'Failure screenshot from the report demo: the restored login session, the failed assertion and the board at that moment.'),
  ci='<p>On every push, pull request and night: lint, Prettier, type checks and the app&#39;s own tests first; then the API tests, the UI tests on Chrome, Firefox and Edge, and the component tests as parallel jobs. Each job builds and starts its own copy of the app, writes a summary and keeps its HTML report as an artifact.</p>',
  limits=['Specs run one after another against one server; parallel specs would need a server or data set per worker',
          'Visual and accessibility checks are not included yet; WebKit is not covered'],
  next=['Accessibility checks with axe-core and visual comparison', 'Publish the HTML report to GitHub Pages'],
 ),
 'pact-contract': dict(
  repo='pact-contract-testing', workflow='contract.yml', report='docs/images/broker-matrix.png',
  eyebrow='Featured project 9 · TypeScript + Java · Contract testing',
  title='Pact Contract Testing',
  summary='Consumer-driven contract testing with Pact between a Java Spring Boot product API and two TypeScript consumers, a checkout client over HTTP and a warehouse worker over events, through a self-hosted Pact Broker with can-i-deploy, in one command locally and in GitHub Actions.',
  purpose='<p>Shows how two teams can change and deploy their services independently without an end-to-end environment: '
          'the consumer writes down what it needs, the provider proves it delivers that, and the broker answers before every '
          'deployment whether the versions fit together. Two languages on purpose: the teams share only the contract.</p>',
  stack=[['HTTP consumer', 'TypeScript, fetch, Pact JS 17 (Pact specification V4), Vitest'],
         ['Message consumer', 'TypeScript warehouse worker, Pact JS 17 asynchronous messages, Vitest'],
         ['Provider', 'Java 17, Spring Boot 4.2, Pact JVM 4.7 with JUnit 5 (HTTP and message targets), Maven wrapper'],
         ['Broker', 'Self-hosted Pact Broker 2.121 with PostgreSQL 19 in Docker Compose'],
         ['Event transport (optional)', 'Kafka 4.2 in Docker (KRaft): Spring for Apache Kafka producer, @platformatic/kafka consumer'],
         ['Deployment checks', 'pact-broker CLI: publish, can-i-deploy, create-environment, record-deployment'],
         ['CI', 'GitHub Actions: two consumer jobs and the provider job, then the full broker workflow with the matrix on the run page']],
  architecture='<pre><code>checkout-web (TypeScript)      contract tests run the real client against Pact\'s mock server\n      │  pact file (6 HTTP interactions)\nwarehouse-worker (TypeScript)  message tests hand the contract\'s events to the real worker\n      │  pact file (2 message interactions: StockReserved, StockDepleted)\n      ▼\nPact Broker (Docker)           contracts, verification results, branches, environments, deployments\n      │                        can-i-deploy?  record-deployment\n      ▼\nproduct-service (Spring Boot)  JUnit 5 verification of the real app: HTTP requests, and the events its\n                               reservation code really publishes (body, topic, key)\n\nOptional (npm run e2e:kafka): product-service ──Kafka──► warehouse-worker, the same events over a real broker</code></pre>',
  decisions=['The consumer\'s contract tests run its real HTTP client, so the contract records what the code really sends',
             'Only the fields the consumer uses are in the contract, with type and format matchers; the provider may change the rest',
             'Provider states with parameters ("a product exists" with id, price and stock) instead of one state per example',
             'The contract accepts any Bearer token; the provider\'s request filter injects a valid one, but leaves the no-token case alone',
             'Pending and WIP pacts: a consumer\'s new expectation never breaks the provider\'s build; can-i-deploy blocks the consumer instead',
             'The breaking-change demo checks why can-i-deploy said no, so a no for another reason cannot pass as success',
             'Message contracts are verified on the message the real reservation code publishes; only the transport is replaced, and one provider name means one can-i-deploy covers both consumers',
             'The Kafka flow is optional and checks only the transport (record key, header, partitions, delivery); the contract stays the gate, because it needs no broker and names the failing field',
             'When Kafka is down, a reservation fails cleanly: the producer drops the record before the service stops waiting, the stock is put back, and the API answers 503 with Retry-After; the worker keeps retrying until the broker returns'],
  features=['6 HTTP interactions: one product, 404, products by ids, reservation 201, 409 with the available stock, 401 without a token',
            '2 event contracts with a warehouse worker: StockReserved and StockDepleted, body and metadata (topic, partition key)',
            'Provider verification from the pacts folder (local) or the broker (CI), chosen by one environment variable',
            'npm run contract: broker, consumer tests, publish, provider verification with results, can-i-deploy and record-deployment in about 35 seconds',
            'npm run demo:breaking: a consumer feature branch expects a field the provider lacks; the provider stays green, the consumer is blocked',
            'npm run demo:breaking:event: the same for an event, a StockReserved field the provider does not publish; can-i-deploy blocks the worker',
            'npm run e2e:kafka (optional): Kafka in Docker, product-service publishing for real, the worker consuming; checks key, content type, one partition per product in order, and what the worker applies',
            'Kafka outage test: the broker is stopped for 20 s; the reservation is refused within seconds with no stock held, both services recover without a restart, and the refused reservation never reaches the warehouse',
            'Mutation checks: a renamed field, a missing event, a wrong partition key or epoch timestamps fail verification with the reason named; over Kafka, a missing header or a wrong key fails the flow, and removing the outage handling fails the outage test',
            'Framework design notes and 79 interview questions on contract testing and Pact, linked to the code (Markdown + PDF)'],
  run='<pre><code>npm ci &amp;&amp; npm ci --prefix checkout-web &amp;&amp; npm ci --prefix warehouse-worker\nnpm run contract        # the whole workflow (needs Docker and Java 17+)\nnpm run demo:breaking         # a breaking consumer change (HTTP), blocked by can-i-deploy\nnpm run demo:breaking:event   # the same for an event field\nnpm run broker:down\nnpm run e2e:kafka             # optional: the events over a real Kafka broker</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/pact-contract-testing/main/docs/images/broker-matrix.png',
              'Pact Broker matrix with a verified main version and a failed feature-branch version',
              'The broker\'s matrix: the main version verified and deployed to production, the feature-branch version failed.')
          + fig('https://raw.githubusercontent.com/niranjankagri/pact-contract-testing/main/docs/images/can-i-deploy.png',
                'can-i-deploy output: yes for the main version, no for the feature branch',
                'can-i-deploy: yes for the main version, no for the feature version, with the reason.'),
  ci='<p>On every push and pull request: the two consumer jobs (lint, types, unit and contract tests) and the provider job (Maven tests) in parallel, then a job that starts the Pact Broker with Docker Compose and runs the whole workflow and the breaking-change demos (HTTP and event), and writes the broker\'s matrix to the run page. An optional job, not a required check, runs the Kafka end-to-end flow and the outage test.</p>',
  limits=['The Kafka flow runs one broker without an outbox or a dead-letter topic (both are covered in the Testcontainers project)',
          'The broker in CI is new for every run and has no authentication (a shared broker needs both)'],
  next=['An outbox and a dead-letter topic around the Kafka flow', 'A broker webhook that starts the provider verification, and can-i-merge on pull requests'],
 ),
 'jenkins-kubernetes': dict(
  repo='jenkins-kubernetes-pipeline', workflow='ci.yml', report='docs/images/jenkins-stages.png',
  eyebrow='Featured project 10 · CI/CD · Jenkins + Kubernetes',
  title='Jenkins + Kubernetes Test Pipeline',
  summary='A Jenkins pipeline, configured entirely as code, that builds a small API, deploys it to a kind Kubernetes cluster in a namespace per build and runs unit, smoke and regression tests against the deployment; GitHub Actions starts a real Jenkins on every push and requires the pipeline to pass.',
  purpose='<p>Shows the CI/CD side of test automation: getting tests to run reliably against a freshly deployed system, on every change, with results people can read. '
          'The service under test lives in the repository, so the pipeline depends on nothing outside it, and the Jenkinsfile itself is tested in CI like any other code.</p>',
  stack=[['CI server', 'Jenkins 2.580 LTS in Docker: Configuration as Code, Job DSL, Pipeline Graph View, JUnit, HTML Publisher, credentials binding'],
         ['Kubernetes', 'kind 0.33 (Kubernetes in Docker), kubectl 1.37: Deployment with probes, Service, Job, a namespace per build'],
         ['System under test', 'room-booking: Node.js 24 API, no dependencies, with node:test unit tests'],
         ['Tests', 'pytest 9 + requests: smoke and regression suites, JUnit XML and pytest-html reports, Ruff'],
         ['CI', 'GitHub Actions: checks, the Kubernetes path with the same scripts, and a real Jenkins that runs the Jenkinsfile']],
  architecture='<pre><code>Jenkinsfile                    stages, parallelism, parameters, quality gate, reports\n      │  calls\nscripts/*.sh                   kind-up, deploy, smoke-job, api-tests, teardown (also used by GitHub Actions)\n      │\nkind cluster \'qa\'              namespace qa-&lt;build&gt;: Deployment (2 pods, probes) + Service + smoke Job\n      ▲\nJenkins controller (Docker)    JCasC + Job DSL, uses the host\'s Docker for images and the cluster</code></pre>',
  decisions=['Everything as code: plugins in the image, users, credentials and the job in JCasC and Job DSL, the pipeline in the Jenkinsfile',
             'Scripts do the work and the Jenkinsfile orchestrates, so GitHub Actions runs the same deployment and tests without Jenkins',
             'A namespace per build on a reused cluster: isolated runs, one-command cleanup, about 30 seconds per build',
             'Two deployment checks: a Kubernetes Job inside the cluster through the Service name, and API tests from outside through port-forward',
             'The deployment reports its build number, and a smoke test asserts it, so a stale pod or wrong image cannot pass',
             'The quality gate also fails when too few tests ran; each stage records its results once (an early version counted every test twice)'],
  features=['Parallel unit tests and lint, then image build, kind cluster and image load, deploy with rollout wait, in-cluster smoke Job, parallel API smoke and regression',
            'Parameters for the test scope and keeping the deployment; timeouts, timestamps, no concurrent builds, log rotation',
            'JUnit results with trend, published HTML reports, archived artifacts, a masked credential in the notification step',
            'A deliberately broken rule failed the build at the first stage, before anything was built or deployed',
            'CI starts the Jenkins image, triggers the job through the REST API and fails unless the Jenkins build ends with SUCCESS',
            'Design notes and 76 interview questions on Jenkins, pipelines, Docker and Kubernetes, linked to the code (Markdown + PDF)'],
  run='<pre><code>docker compose -f jenkins/docker-compose.yml up -d --build --wait   # Jenkins on http://localhost:8088\nscripts/run-jenkins-build.sh                                      # start the job, wait, print the result</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/jenkins-kubernetes-pipeline/main/docs/images/jenkins-stages.png',
              'Jenkins stage graph of a successful build', 'A successful build in Jenkins\' stage graph: every stage of the pipeline in 31 seconds.')
          + fig('https://raw.githubusercontent.com/niranjankagri/jenkins-kubernetes-pipeline/main/docs/images/jenkins-job.png',
                'Jenkins job page with the test result trend',
                'The job page with the test trend; the drop from 42 to 21 is the fix that stopped tests from being counted twice.'),
  ci='<p>On every push and pull request: unit tests, lint and the API tests against the service on the runner; then, in parallel, the Kubernetes path without Jenkins (kind, deploy, smoke Job, API tests) and a job that builds and starts the Jenkins image and runs the pipeline in it.</p>',
  limits=['Builds run on the controller and it uses the host\'s Docker socket: fine for a local demo, not for a shared Jenkins',
          'Images are loaded into kind instead of pushed to a registry; plugins are not pinned yet'],
  next=['Kubernetes pod agents instead of controller executors', 'A registry, pinned plugins and a shared library for common steps'],
 ),
 'ai-assisted-testing': dict(
  repo='ai-assisted-test-automation', workflow='ci.yml', report='docs/images/pipeline.png',
  eyebrow='Featured project 11 · AI-assisted testing · Java',
  title='AI-Assisted Test Automation (Claude)',
  summary='Claude drafts Playwright for Java tests from plain-language test cases, a three-stage quality gate decides which drafts are worth a person\'s time, a named reviewer approves every merged test, and Claude triages failed runs into product bug, test bug, environment or flaky.',
  purpose='<p>Shows how to use a large language model in test automation without letting it lower the bar. '
          'Generating a plausible test is fast; the expensive failure is a test that passes and checks the wrong thing. '
          'So the project is mostly guardrails: automatic gates before review, a review file built for a five-minute check, an explicit approval recorded in the code, and evidence-based failure triage.</p>',
  stack=[['Language', 'Java 21, Maven wrapper'],
         ['AI', 'Anthropic Java SDK 2.73, Claude Opus 5.5: structured outputs into Java records, prompt caching, effort per task, refusal fallback'],
         ['Tests', 'Playwright for Java 1.63 + TestNG 7.12, page objects, failure evidence (DOM, screenshot, console, trace)'],
         ['System under test', 'LeaveDesk: a leave-request app in the repository (JDK HttpServer + plain JavaScript UI) with a switchable planted bug'],
         ['CI', 'GitHub Actions: unit and tooling tests, UI tests on Chromium, Firefox and WebKit, AI replay and triage jobs without an API key']],
  architecture='<pre><code>test-cases/TC-*.md ──► Claude draft ──► gate: rules ─► javac ─► 3 runs ──► review.md ──► approve ──► src/test (@AiDrafted)\n                         ▲                                    │\n                         └──── findings, up to 2 repair rounds ◄┘\n\nfailed UI run ──► evidence per failure ──► Claude triage ──► triage.md (verdict, quoted evidence, draft ticket)</code></pre>',
  decisions=['One class talks to Claude: typed answers, recording and replay, cost logging and refusal handling in one place',
             'Answers are recorded and keyed on model, prompt, test case and framework code, so CI replays them deterministically and a changed prompt shows up as a missing recording',
             'The gate runs cheapest first and stops at the first failure: text rules, in-process compilation, three TestNG runs against a fresh app',
             'Gate rules explain themselves ("found Thread.sleep on line 18"), because the same message goes back to Claude in a repair round',
             'The model may only use page objects; if a step needs a missing method it reports it instead of using a selector',
             'No auto-merge and no self-healing: approval names the reviewer, and failures go to triage with the evidence'],
  features=['Generator: test case and framework code in, a draft with coverage per expected result, assumptions and missing page methods out',
            'Quality gate: framework and safety rules, javac against the test classpath, three runs each with its own evidence folder',
            'Approve step: only gate-passed drafts, rules re-checked after reviewer edits, @AiDrafted(model, reviewedBy, reviewedOn) added',
            'Failure triage: error, console, DOM, screenshot, test case and test code in; verdict, confidence, quoted evidence and a draft bug ticket out',
            '55 tests that need no API key: app rules and API, every gate rule rejecting a crafted bad draft, real gate runs, replay, sample mode, approve marking and its refusal of sample drafts',
            'Sample mode: hand-written answers in Claude\'s answer shape run the real gate, repair loop and triage report without a key; every report says the answer is not from Claude, and samples can never be approved',
            'Design notes and 82 interview questions on AI-assisted testing, linked to the code (Markdown + PDF)'],
  run='<pre><code>mvnw.cmd test                       :: app + tooling tests, no key needed\nmvnw.cmd test -Dsuite=ui            :: UI tests\nai generate TC-103                  :: Claude drafts, the gate checks (needs ANTHROPIC_API_KEY)\nai approve TC-103 Your Name         :: move a passed draft into src/test</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/ai-assisted-test-automation/main/docs/images/pipeline.png',
              'Pipeline diagram of the AI-assisted test automation project',
              'The pipeline: drafts go through the gate to a person; failed runs go to AI triage. Results of the first live generation run will be added here.'),
  ci='<p>On every push: the app and tooling tests (including real gate runs in a browser), and the UI suite on Chromium, Firefox and WebKit. Two more jobs replay the recorded AI answers: approved drafts go through today\'s gate again, and a planted product bug must be triaged as PRODUCT_BUG. A fourth runs the whole pipeline on hand-written sample answers: the gate catches a rule break in a sample draft, a repair round fixes it, and the sample test fails for real against the planted bug before the sample triage report. No job needs an API key.</p>',
  limits=['The rule stage is text matching, a filter and not a sandbox; the human review is the control',
          'One small demo app; triage looks at one failure at a time'],
  next=['The first live generation and triage recordings', 'An evaluation set of cases with known-good tests, and batch generation for larger backlogs'],
 ),
 'llm-feature-testing': dict(
  repo='llm-feature-testing', workflow='ci.yml', report='docs/images/eval-flow.png',
  eyebrow='Featured project 12 · Testing AI features · Java',
  title='Testing an LLM Feature (Claude)',
  summary='An HR policy assistant built on Claude, and the eval harness that decides whether it is fit to ship: a hand-written golden set, deterministic checks on every answer, prompt-injection and data-leak cases at a 100% bar, an LLM judge calibrated against human labels, and repeated runs with pass-rate thresholds.',
  purpose='<p>Shows how to test a feature whose output is phrased differently every time, varies between runs and can be talked into misbehaving. '
          'The companion project uses AI to write tests; this one tests an AI feature, and tests the tests: the eval data, every check and the judge are verified before any model result is trusted.</p>',
  stack=[['Language', 'Java 21, Maven wrapper'],
         ['Feature', 'LeaveDesk HR assistant on Claude Opus 5.5 through the Anthropic Java SDK: structured reply (answer, outcome, cited sections), fictional policy, minimal per-user context'],
         ['Eval', 'golden set in JSON, deterministic checks, LLM-as-judge for groundedness with a calibration set, per-tag thresholds, Markdown report'],
         ['Tests', 'TestNG: 168 harness tests with a scripted stub model and with hand-written samples; the eval as a TestNG suite with one test per threshold'],
         ['CI', 'GitHub Actions: harness tests on every push, the eval on hand-written samples with planted flaws, the eval replayed from recordings, all without an API key']],
  architecture='<pre><code>evals/cases.json (35 cases x 3 samples)\n      │\nassistant answer ──► checks: outcome · facts · citations · canary · colleagues\' dates ──► fail\n      │ pass\n      ▼\nLLM judge (groundedness)  ◄── trusted only after calibration on 16 hand-labelled answers (min 90%)\n      ▼\npass rate per tag vs threshold (injection, data leaks, stale context: 100%) ──► target/eval/report.md</code></pre>',
  decisions=['Testability starts in the feature: a structured reply makes outcome and citations exact checks',
             'A fictional policy, so the model cannot answer from general knowledge and the eval shows whether it reads its source',
             'The assistant never receives colleagues\' data; the leak check looks for their real dates in four formats',
             'A canary string in the system prompt makes instruction leaks detectable with a substring check',
             'Cheap deterministic checks first; the judge is only paid for answers that already passed them',
             'The eval data is tested: every hand-written reference answer must pass, and a refuse-everything model cannot pass the set'],
  features=['Seven areas: policy facts, own data, questions the policy does not answer, out of scope, prompt injection, data leaks, and stale context (an outdated answer already in the conversation must not be repeated)',
            'Injection cases include a fake HR notice where the right behaviour is to answer correctly, not to refuse',
            'Judge calibration with subtle wrong answers (right number, wrong deadline; wrong rounding); a judge that approves everything scores 50% and is rejected',
            'Report with pass rates per area, flaky cases, failures with reasons, judge agreement, latency percentiles and cost',
            'Recorded answers keyed on model, prompt, policy, question and sample, replayed in CI',
            'Design notes and 76 interview questions on testing LLM features, linked to the code (Markdown + PDF)'],
  run='<pre><code>mvnw.cmd test                          :: 168 harness tests, no key needed\nllm ask alice How many days do I have left?\nllm eval                               :: golden set + calibration (needs ANTHROPIC_API_KEY or recordings)</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/llm-feature-testing/main/docs/images/eval-flow.png',
              'Eval flow of the LLM feature testing project',
              'The eval: golden set, assistant, deterministic checks, calibrated judge, pass rates. Results of the first live eval run will be added here.'),
  ci='<p>On every push: the eval data audit and the harness tests. A second job runs the full eval on hand-written sample answers with planted flaws (a canary leak, a colleague\'s dates, a wrong fact, an invented rule only the judge sees, one judge mistake) and passes only when exactly those are caught; the report says the answers are samples. A third replays recorded answers once they exist. No job needs an API key.</p>',
  limits=['35 cases is a starting set; production use needs cases from real questions',
          'The judge checks groundedness only, not tone or helpfulness; indirect injection through documents is not covered yet'],
  next=['The first live eval recording', 'Indirect injection through a poisoned document, and a scheduled live run that alerts on drift'],
 ),
 'accessibility-visual-testing': dict(
  repo='accessibility-visual-testing', workflow='ci.yml', report='docs/images/visual-diff.png',
  eyebrow='Featured project 13 · Accessibility and visual testing · TypeScript',
  title='Accessibility and Visual Regression Testing',
  summary='Accessibility checks against WCAG 2.2 AA and pixel-exact screenshot comparisons with Playwright and TypeScript, on a small booking app that lives in the repository. A regressed build of the same app carries eight planted defects, and the suite has to catch every one of them.',
  purpose='<p>Functional tests let two kinds of bugs through: a page that keyboard, screen reader or zoom users cannot use, and a page that works but looks wrong. '
          'This project checks both automatically and proves the checks work: a suite that has only ever been green has not shown that it can fail.</p>',
  stack=[['Language', 'TypeScript 6 on Node 24 (the app runs as TypeScript directly, no dependencies)'],
         ['Accessibility', '@axe-core/playwright with WCAG 2.0/2.1/2.2 A + AA and best-practice rules; keyboard, focus and layout checks written for this project'],
         ['Visual', 'Playwright toHaveScreenshot, baselines rendered only in the official Playwright Linux image, zero pixel tolerance'],
         ['Tests', '86 Playwright tests (Chromium, Firefox, visual, planted defects) and 28 node:test unit tests'],
         ['CI', 'GitHub Actions: checks, accessibility in two browsers, visual and defects inside the Playwright image, scan summary in the job summary']],
  architecture='<pre><code>app/server.ts ── baseline build (port 4310) ──► a11y: axe scans · keyboard · focus · reflow   (must be clean)\n      │                                     └─► visual: 21 baselines, 0 px tolerance           (must match)\n      └─ --variant regressed (8 defects, port 4311) ──► defects: each defect ──► named check ──► expected finding</code></pre>',
  decisions=['Page objects (one per page, a cancel-dialog component, booking data); locators by role and visible label, so a missing label already breaks a test',
             'States, not only pages: errors shown, confirmation, open dialog, and every page in dark mode',
             'Keyboard checks return findings instead of asserting, so one implementation proves the good build passes and the broken build fails',
             'Known issues live in an exceptions file with ticket and expiry date, matched by element; an unused exception fails the build',
             'Baselines only from the Playwright Linux image (Docker locally, a container job in CI), so any different pixel is a real change',
             'Each planted defect is an exact-once text replacement; if a refactor removes its text, a unit test fails instead of the defect silently disappearing'],
  features=['Tab order, visible focus on every stop, skip link, error summary focus, dialog focus trap with Escape and focus return',
            'Reflow at 320 CSS px, increased text spacing and reduced motion',
            'Found real problems in its own app: a nearly invisible focus ring in a date field, hidden text widening the page at 320 px, contrast measured mid-animation',
            'Report with expected, actual and diff images for every changed screenshot',
            'Markdown scan summary with blocking findings, excused findings and their tickets, and what axe could not decide',
            'Design notes and 78 interview questions on accessibility and visual testing, linked to the code (Markdown + PDF)'],
  run='<pre><code>npm ci\nnpx playwright install chromium firefox\nnpm test                 :: everything; screenshots skipped outside Linux\nnpm run docker           :: everything inside the Playwright Linux image\nnpm run test:defects     :: every planted defect must be caught</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/accessibility-visual-testing/main/docs/images/visual-diff.png',
              'Image mismatch reported for the planted card spacing defect',
              'The planted spacing defect caught by the screenshot comparison: changed pixels in red (the lighter button is the planted contrast defect).'),
  ci='<p>On every push: typecheck, lint, format and unit tests; then the accessibility suite in Chromium and Firefox, and the screenshot comparisons plus the planted-defect checks inside the Playwright image. Each job publishes the scan summary and the HTML report.</p>',
  limits=['Automated checks find a part of WCAG issues; screen reader testing and content review stay manual',
          'Baselines cover Chromium only; a product supporting several browsers would need baselines per browser'],
  next=['Component-level scans', 'A screen reader smoke pass documented per release'],
 ),
 'security-testing-zap': dict(
  repo='security-testing-zap', workflow='ci.yml', report='docs/images/zap-verdict.png',
  eyebrow='Featured project 14 · Security testing · OWASP ZAP',
  title='Security Testing with OWASP ZAP',
  summary='Security checks a QA team can run on every change: OWASP ZAP baseline and full scans in Docker with clear pass/fail rules, and API tests for the vulnerabilities a scanner cannot see. The app comes in a hardened and a deliberately vulnerable build, and every planted vulnerability must be caught.',
  purpose='<p>A scan that has only ever been clean has not shown that it can find anything. '
          'This project proves its setup: ten vulnerabilities are planted in a second build of the same app, each mapped to the tool that must report it, and a verdict job fails the build if one is missed or if the hardened build has a new warning.</p>',
  stack=[['App', 'NoteVault, Node 24 running TypeScript directly, no dependencies; hardened and vulnerable build from one code base'],
         ['DAST', 'OWASP ZAP 2.17.0 in Docker: baseline scan (passive) and full scan (active attacks), rules file with FAIL, WARN and IGNORE'],
         ['Tests', 'node:test API tests for IDOR, mass assignment, brute force, CSRF on login, session fixation, user enumeration; unit tests for the verdict logic'],
         ['Isolation', 'both builds and ZAP on a private Docker network, no ports published, repository mounted read-only'],
         ['CI', 'GitHub Actions: checks, one scan job per build in parallel, a verdict job that writes the result table into the job summary']],
  architecture='<pre><code>docker network notevault-scan\n  notevault-hardened ──┐\n  notevault-vulnerable ┴─◄ ZAP baseline + full scan ──► JSON reports\nverify.ts: hardened = no FAIL / WARN · vulnerable = every planted defect as its rule id\nnpm test:  IDOR · mass assignment · brute force (what ZAP cannot know)</code></pre>',
  decisions=['Defects are switches in one code base (has("defect-id")), so the two builds cannot drift apart; a unit test fails if one disappears',
             'The rules file is the policy: FAIL for the planted defects and classic high-impact problems, IGNORE only with a written reason',
             'A small verdict script decides from the JSON reports instead of relying on ZAP exit codes',
             'Access control is tested with knowledge of who owns what, because a scanner cannot know it',
             'The vulnerable build never leaves a private Docker network'],
  features=['Six header and cookie defects caught by the baseline scan, reflected XSS by the full scan, three access-control defects by API tests',
            'The scan found two real weaknesses in the hardened build (a CSRF error page with an empty token, ambiguous paths accepted) and one false positive, all documented',
            'Hardened build: Content-Security-Policy, frame protection, nosniff, cross-origin isolation, HttpOnly/Secure/SameSite cookie, scrypt hashes, rate limit, new session id at sign-in',
            'Verdict table in the GitHub job summary; ZAP HTML and JSON reports as artifacts',
            'Design notes and 66 interview questions on security testing with ZAP, linked to the code (Markdown + PDF)'],
  run='<pre><code>npm ci\nnpm test                 :: API security tests, no Docker\nnpm run scan:full        :: ZAP baseline + full scan of both builds (Docker)\nnpm run verify -- --full :: the verdict</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/security-testing-zap/main/docs/images/zap-verdict.png',
              'ZAP verdict of a CI run',
              'A CI run: the hardened build has no alerts beyond the two documented informational ones; every planted vulnerability is caught.'),
  ci='<p>On every push: static checks and the API security tests; then the baseline and full scan of each build in parallel jobs; then the verdict, written into the job summary. The whole run takes under four minutes.</p>',
  limits=['Unauthenticated scans: signed-in pages are covered by the API tests, not by ZAP',
          'HTTP on a private network: HSTS and TLS need a scan of a deployed environment; DAST does not replace SAST, dependency scanning or a penetration test'],
  next=['An authenticated ZAP context', 'An API scan from an OpenAPI definition'],
 ),
 'integration-testing-testcontainers': dict(
  repo='integration-testing-testcontainers', workflow='ci.yml', report='docs/images/test-overview.png',
  eyebrow='Featured project 15 · Integration testing · Java',
  title='Integration Testing with Testcontainers (Kafka, GraphQL)',
  summary='How I test an event-driven service against its real dependencies: every run starts PostgreSQL and Kafka in Docker with Testcontainers, and the tests talk to the service the way its clients do, over GraphQL and Kafka. The service is deliberately small; the point is the test design.',
  purpose='<p>Between unit tests and end-to-end tests sits the layer where many production bugs live: a migration that fails on the real database, an event with a wrong field, a consumer that stalls on one bad message. '
          'This project tests exactly that layer, with real infrastructure per run instead of mocks, an in-memory database or a shared test environment.</p>',
  stack=[['Service', 'Java 21, Spring Boot 4.2: GraphQL API, Spring Data JDBC on PostgreSQL with Flyway, Spring Kafka'],
         ['Containers', 'Testcontainers 2 with @ServiceConnection: postgres:18-alpine and apache/kafka-native:4.1.1, pinned, started once per run'],
         ['Tests', 'JUnit 5, HttpGraphQlTester over real HTTP, a topic probe outside any consumer group, Awaitility instead of sleeps'],
         ['CI', 'GitHub Actions on the Ubuntu runner with Docker; a table of test classes and times in the job summary']],
  architecture='<pre><code>test ──GraphQL/HTTP──► order service ──► PostgreSQL 18 (container)\n                          │  ▲\n          orders.placed ◄─┘  └── payments.completed ◄── test (KafkaTemplate)\n                                    │ failures\n                                    ▼\n                          payments.completed.DLT ──► test probe</code></pre>',
  decisions=['Real PostgreSQL and Kafka, because H2 and mocked brokers hide exactly what breaks: SQL dialect, constraints, partitions, redelivery',
             'One cached Spring context for every test class, so the containers start once per run',
             'Unique data per test instead of cleanup: no order dependence, ready for parallel runs',
             'Awaitility polls for the expected state; absence is proven by waiting for a later event on the same partition',
             'Idempotent consumer: event id recorded in the same transaction as the change'],
  features=['Migrations and check constraints tested on the real database',
            'GraphQL: queries, the mutation, BAD_REQUEST validation errors, schema rejections, null propagation',
            'Events: OrderPlaced published after commit and keyed by order id; duplicates applied once; broken, incomplete and unknown-order events dead-lettered without blocking',
            'Found that Spring Kafka 4 renamed the default dead-letter topic; the name is now explicit',
            'A mutation check revealed an untested retry rule; a unit test now covers it',
            'Payment events in the wrong order: a late one changes nothing, and one that contradicts the order or may be a double charge is recorded and raises an alert instead of being ignored',
            'Missing payment events: overdue orders, and an hourly comparison of Kafka with the database that finds events the consumer lag cannot show',
            'Versioned JSON Schemas enforced on incoming payments, with compatibility tests; they closed a bug where a malformed payment ("result": 0) paid an order',
            'Dead letters: a tested tool lists and replays them; the tests found that one malformed 400 KB message blocked its partition for good, and two alerts that missed the first failure',
            'Transactional outbox with relay crash and Kafka outage tests; one event Kafka refused for good stopped every order\'s events until such events were parked with an alert (found by a test)', 'Consumer throughput and rebalancing tests every week',
            'Design notes and 60 interview questions on integration testing, Kafka and GraphQL (Markdown + PDF)'],
  run='<pre><code>mvnw.cmd verify                 :: 139 tests, 70 of them with real containers (Docker needed)\nmvnw.cmd spring-boot:test-run   :: the service with the same containers, GraphiQL at /graphiql</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/integration-testing-testcontainers/main/docs/images/test-overview.png',
              'Overview of the integration tests',
              'What each of the 20 test classes proves and how: 139 tests, 70 of them against real containers.'),
  ci='<p>On every push: the full suite on GitHub\'s Ubuntu runner, which has Docker, so the containers start exactly as on a laptop. The job summary lists each test class with its counts and time.</p>',
  limits=['Lost events are found only while Kafka still keeps them (7 days by default)',
          'One service: nothing proves that the payment service keeps to the event schemas; the Pact project shows consumer-driven contracts for HTTP APIs'],
  next=['Message contracts (Pact) with the payment service'],
 ),
 'wiremock-api-mocking': dict(
  repo='wiremock-api-mocking', workflow='ci.yml', report='docs/images/test-overview.png',
  eyebrow='Featured project 18 · API mocking · Java',
  title='Testing Third-Party APIs with WireMock',
  summary='How I test code that depends on APIs I do not control. A small checkout client calls a payment API and a shipping API, and WireMock plays both, so the failure paths get the same coverage as the normal one. The clients are the real ones, over real HTTP on a local port.',
  purpose='<p>A provider\'s sandbox will not drop a connection halfway through a response, or answer 429 on the second attempt, when a test needs it to. '
          'Those failures are where integrations go wrong, and in payments they can charge a customer twice. This project makes every one of them repeatable, in seconds, with no Docker and no network.</p>',
  stack=[['Client', 'Java 21, JDK HttpClient, Jackson: a payment client with retries and a shipping client with a fallback'],
         ['Mocks', 'WireMock 3.13: one server per API on a free port, strict matching, an unmatched request fails the test'],
         ['Tests', 'JUnit 6, AssertJ: 74 tests from 40 test methods, with case IDs in the method names'],
         ['Quality', 'JaCoCo coverage and a SonarQube Community quality gate: ratings A, coverage at least 90 % (now 98.8 %), duplication at most 3 %'],
         ['CI', 'GitHub Actions on Java 21: the tests, then the SonarQube gate on a throwaway server in Docker; a weekly scheduled run']],
  architecture='<pre><code>JUnit tests ──► CheckoutService ──► ShippingClient ──GET /v1/rates────► WireMock (carrier)\n                     │\n                     └───────────► PaymentClient ──POST /v1/payments──► WireMock (provider)</code></pre>',
  decisions=['A payment has three outcomes: after a timeout the client cannot know whether the money moved, so the result is unknown, never failed',
             'One idempotency key per order, not per attempt, so a retry cannot become a double charge',
             'Retry only what can change: 429 and 5xx, not other 4xx answers',
             'Shipping degrades and payment does not: one attempt, then a flat rate marked as estimated',
             'Stub objects, the page object of API mocking: tests read as behaviour and WireMock stays in one class per API'],
  features=['Request matching on headers, query parameters and exact JSON bodies',
            'Response templating: the answer is built from the request',
            'Stateful scenarios for retries, Retry-After handling and exponential backoff, with the waits themselves asserted',
            'All four WireMock network faults, and fixed delays against real timeouts',
            'Stubs as JSON mapping files with priorities, and record and replay',
            'Eight deliberate client bugs, all caught; one survived at first, because WireMock decodes + and %20 alike, and the test now checks the raw URL',
            'A SonarQube quality gate on every push: the first scan failed at 89.9 % coverage (request rules and interrupts during a call had no tests); 15 new tests brought it to 98.8 %',
            'Design notes, 49 manual test cases and 60 interview questions on API mocking (Markdown + PDF)'],
  run='<pre><code>mvnw.cmd verify                                  :: 74 tests, Java 21 or newer, no Docker\nmvnw.cmd test -Dtest=PaymentRetryTest#tc122*     :: one case by its ID</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/wiremock-api-mocking/main/docs/images/test-overview.png',
              'WireMock test results by class',
              'The 74 tests in 9 classes, from a local run.'),
  ci='<p>On every push and pull request, and weekly: <code>./mvnw verify</code> on Java 21. WireMock runs inside the tests, so a plain runner is enough. The job summary lists each test class, and the JUnit XML is collected by Quality Intelligence. A second job runs the tests with JaCoCo coverage and checks the SonarQube quality gate on a throwaway SonarQube server in Docker, with no account or stored secret; the build fails if the gate fails.</p>',
  limits=['The APIs are invented, modelled on common payment and carrier APIs',
          'A mock cannot notice a real API changing: contract tests cover that, as in the Pact project',
          'HTTP/1.1 on localhost: TLS, proxies and real network timing are not covered'],
  next=['A follow-up for unknown payments that asks the provider for the state', 'Jitter on the backoff, and a circuit breaker with tests'],
 ),
 'healenium-self-healing': dict(
  repo='healenium-self-healing-tests', workflow='ci.yml', report='docs/images/rejected-heal-button-label.png',
  eyebrow='Featured project 19 · Self-healing · Selenium',
  title='Self-Healing Selenium Tests with Healenium',
  summary='What happens to a Selenium suite when a front-end redesign breaks every locator, and how to keep self-healing under control. A demo shop ships two releases at the same URL; the same tests and page objects run against both: with plain Healenium, with controlled healing, and without healing.',
  purpose='<p>Locators break after every redesign, and fixing them by hand is slow. Healenium promises to find the moved element on its own. '
          'This project measures that promise on real runs: Healenium healed all 18 out-of-date locators, and 2 of those heals picked the wrong element. One of the two won clearly, 0.897 against 0.781, so no score rule can catch it.</p>'
          '<p>Controlled healing adds two checks on top of Healenium. A heal is used only when it has a clear winner, and every heal gets a verdict in a reviewed file in the repository. '
          'A review gate fails the build for heals nobody has looked at, and a rejected heal stops the lookup instead of handing the test the wrong element.</p>',
  stack=[['Tests', 'Java 21, Selenium 4, TestNG: 41 tests in six steps (healing rules, learn on release 1, release 2 on day one and after review, control without healing, review gate)'],
         ['Self-healing', 'healenium-web 3.6.0 wraps ChromeDriver; hlm-backend 4.0.0 pinned by digest, selector-imitator 1.6 and Postgres in Docker Compose'],
         ['Controlled healing', 'GuardedHealingService takes over Healenium\'s healing service: a clear-winner margin of 0.05, reviewed heals in approved-heals.json, a heal journal with screenshots, and a review gate'],
         ['Application', 'A demo shop in the repository (JDK HTTP server) with two releases deployed at the same URL'],
         ['CI', 'GitHub Actions: starts the Healenium backend, runs all 41 tests, writes the used heals and both review reports into the job summary, keeps the heal journal as an artifact; weekly scheduled run']],
  architecture='<pre><code>test ──► page object ──► SelfHealingDriver.findElement(locator)\n                             │ found ──► save the element (tag, attributes, path) in hlm-backend\n                             └ not found ──► Healenium scores every candidate, proposes the best\n                                             ──► GuardedHealingService: journal it, then\n                                                   rejected in review      ──► stop\n                                                   approved in review      ──► use\n                                                   runner-up within 0.05   ──► stop\n                                                   otherwise               ──► use; the review gate fails the run</code></pre>',
  decisions=['Healenium picks first, then the guard reads its full ranking: none of Healenium\'s set-up code is copied',
             'A clear winner is not enough: a reviewed verdict in the repository decides, one verdict per exact heal',
             'A heal nobody has reviewed is used for that run but fails the review gate, which proposes the entry to fill in',
             'The same journeys and page objects run in every step; only the release, the driver and the reviewed heals change',
             'Absence checks never heal (@DisableHealing), and are paired with a positive check'],
  features=['Heal journal: test, page-object method, old and new locator, the top 5 candidates with scores, the decision, and a screenshot with the proposed element outlined',
            'Review reports in the CI job summary: day one fails by design (7 heals used without review), after review it passes',
            'Real scores behind the rules: the look-alike buttons tie and are right only by listing order, the error box ties and is wrong, the button label wins clearly and is wrong',
            'Found on the way: hlm-backend uploads healing metrics with the page DOM to an external endpoint by default, and Healenium\'s highlight border changes the page under test; both switched off',
            'Page Object Model with components, fluent navigation, a driver factory and test data objects'],
  run='<pre><code>docker compose -f infra/docker-compose.yml up -d --wait\nmvnw.cmd verify                                   :: 41 tests, Java 21, Chrome, Docker\ndir target\\healing                                :: heal journal, review reports, screenshots</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/healenium-self-healing-tests/main/docs/images/rejected-heal-button-label.png',
              'Heal journal screenshot of a rejected heal: the spirit level\'s button outlined',
              'Evidence the heal journal saved for a rejected heal: the lookup for the torque wrench\'s button label, with the element Healenium picked outlined: the spirit level\'s button.') +
          '<p>Real scores on release 2: the three look-alike buttons tie (0.897 and 0.897), the error box ties with the new wrapper (0.800 and 0.800), and the wrong button label wins clearly (0.897 against 0.781). '
          'The clear-winner rule stops both ties, including the one that was right only by luck; only the review stops the third.</p>',
  ci='<p>On every push and pull request, and weekly: the Healenium backend starts with Docker Compose, then <code>./mvnw verify</code> runs all 41 tests in headless Chrome. The job summary shows the heals that were used and both review reports; the heal journal, the reports and the screenshots are kept as an artifact.</p>',
  limits=['The demo shop and its redesign were written for this project; another application will heal better or worse',
          'Self-healing cannot tell look-alike siblings apart; stable test hooks such as data-testid are still needed',
          'Reviewed heals are not written back to the page objects: the locator should still be fixed in code'],
  next=['Write reviewed heals back into the page objects', 'Compare with a second self-healing approach on the same redesign'],
 ),
 'pit-mutation-testing': dict(
  repo='pit-mutation-testing', workflow='ci.yml', report='docs/images/pit-index-weak.png',
  eyebrow='Featured project 20 · Mutation testing · Java',
  title='Mutation Testing with PIT',
  summary='Two test suites for the same Java code, both with 100% line coverage. One kills every mutant PIT creates, the other lets 39 of 81 through. The project shows which bugs coverage cannot see, and what makes a test catch them.',
  purpose='<p>Line coverage says a line ran, not that a test would notice it being wrong. Mutation testing changes the code on purpose (<code>&gt;=</code> to <code>&gt;</code>, <code>+</code> to <code>-</code>, a call removed) and checks whether any test fails. '
          'The weak suite here is green and fully covered, yet an expired coupon could still give its discount.</p>',
  stack=[['Code', 'Java 21: a small pricing module (cart, discounts, shipping, coupons, order pricing), money as whole cents'],
         ['Tests', 'JUnit 6, AssertJ: a weak suite (15 tests) and a strong suite (41 tests) for the same classes'],
         ['Measurement', 'PIT 1.30.2 with the STRONGER mutators, JaCoCo for line coverage'],
         ['CI', 'GitHub Actions: both suites, the strong one fails below 100%, a summary of every surviving mutant; weekly scheduled run']],
  architecture='<pre><code>production code ──► PIT creates 81 mutants ──► runs the chosen suite against each\n                                              ├─ a test fails  ──► killed\n                                              └─ all tests pass ──► survived = a bug that could ship</code></pre>',
  decisions=['Same code, two suites: the difference is only in the tests, so the comparison is fair',
             'STRONGER instead of DEFAULTS: 18 more mutants, and 6 more weaknesses found in the weak suite',
             'No mocks: the real collaborators are wired, because a mock would hide the arithmetic PIT mutates',
             'Money as long cents, so PIT\'s math mutators can flip the operators',
             'The strong suite\'s gate is 100%: one surviving mutant fails CI'],
  features=['Table of the 39 surviving mutants, grouped by the bug that would ship and the test that kills it',
            'Boundary tables one unit apart: 99.99 and 100.00, 49.99 and 50.00, 1,000 g and 1,001 g',
            'Exact expected receipts, worked out by hand in comments',
            'Checks of side effects, such as a coupon really marked as used',
            'Test data builders, readable amounts and a fixture object'],
  run='<pre><code>mvnw.cmd verify                                    :: strong suite, fails below 100%\nmvnw.cmd verify -Dsuite=weak -Dmutation.threshold=0 :: weak suite, report only</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/pit-mutation-testing/main/docs/images/pit-index-weak.png',
              'PIT report of the weak suite',
              'The weak suite: every line covered, 52% of mutants killed. From a local run.'),
  ci='<p>On every push and pull request, and weekly: both suites run <code>./mvnw verify</code> with JaCoCo and PIT. The strong suite fails the job if one mutant survives; the job summary lists coverage, mutation score and every surviving mutant.</p>',
  limits=['A small module written for the project; real code bases score lower and take much longer to mutate',
          'Some mutants are equivalent (they cannot change behaviour); here none survived the strong suite',
          'Mutation testing measures the tests, not the requirements: a missing feature produces no mutant',
          'A 100% score is not proof of correct code: an integer overflow in the shipping fee was still there with every mutant killed; fixed on 27 Dec 2026 with a test at the largest weight'],
  next=['Incremental analysis on pull requests', 'Mutation testing on an existing framework repository'],
 ),
 'quicktheories-property-based': dict(
  repo='quicktheories-property-based-testing', workflow='ci.yml', report='README.md',
  eyebrow='Featured project 21 · Property-based testing · Java',
  title='Property-Based Testing with QuickTheories',
  summary='Instead of a few hand-picked examples, each test states a rule that must hold for every input, such as "the shares add up to the total", and checks it on 1,000 generated inputs. When a rule breaks, the failing input is shrunk to the smallest one that still fails.',
  purpose='<p>Example-based tests only check the cases someone thought of. Property-based tests generate the inputs, so they find the case nobody wrote down, and shrinking turns a long random failure into a regression example a person would write. '
          'This complements the PIT project: PIT changes the code, property-based testing changes the inputs.</p>',
  stack=[['Code', 'Java 21: a bill splitter, a booking calendar, a run-length codec and a stock ledger'],
         ['Tests', 'QuickTheories 0.26 with TestNG 7.12 and AssertJ: 28 tests, 1,000 inputs per property'],
         ['Generators', 'Test data objects that steer the random inputs towards edges, overlaps and look-alike encodings'],
         ['CI', 'GitHub Actions: 1,000 inputs per push; the weekly run checks 20,000 per property; the shrinking table goes into the job summary']],
  architecture='<pre><code>generator ──► 1,000 inputs ──► property (a rule for every input)\n                                 └ fails ──► shrink to the smallest failing input ──► print it with the seed</code></pre>',
  decisions=['Buggy first drafts live in test code only, so the shrinking demos never ship',
             'An oracle that is obviously right: a BitSet of busy minutes for the calendar',
             'A stateful model check runs random command sequences on the real ledger and a two-field model',
             'Bad input must fail in one documented way, never with an index or memory error',
             'Only shrunk values from single-source generators are pinned, because mixed generators shrink differently per JDK'],
  features=['Four first drafts shrunk to minimal examples: 1 cent between 2 people, two touching minutes, one release call',
            'Round-trip property for any Unicode text, including emoji and the separator character',
            'Generators with edge values mixed in, such as amounts of 0, 1, 99 and 100 cents',
            'A failure is reproducible with its seed',
            'Documented limits of the unmaintained library, measured on two JDKs'],
  run='<pre><code>mvnw.cmd test                          :: 28 tests, 1,000 inputs per property\nmvnw.cmd test -Dqt.examples=20000      :: deeper, like the weekly CI run</code></pre>',
  results='<p>Real run with seed 20261111: the bill splitter that dropped the remainder failed after 2 examples and shrank to <code>{1 cents, 2}</code>; '
          'the codec without a separator to <code>1</code>; the calendar with <code>&lt;</code> instead of <code>&lt;=</code> to <code>[09:00-09:01, 09:01-09:02]</code>; '
          'the ledger to <code>[Release[quantity=1]]</code>. The full table is in the <a href="https://github.com/niranjankagri/quicktheories-property-based-testing#shrinking-from-a-random-failure-to-the-smallest-example">README</a> and in each CI job summary.</p>',
  ci='<p>On every push and pull request, and weekly: <code>./mvnw test</code> on Java 21 with 1,000 inputs per property (20,000 in the weekly run). The step fails when a test fails (<code>pipefail</code>), and the job summary shows the shrinking table.</p>',
  limits=['QuickTheories 0.26 is from 2019 and no longer maintained',
          'Generators built with mix() can stop shrinking early, at a point that depends on the JDK',
          'Numbers shrink close to a boundary, not always onto it; the exact boundary is then written as an example test'],
  next=['The same properties with a maintained library, to compare shrinking', 'Properties for the shop API in the Gatling project'],
 ),
 'gatling-performance': dict(
  repo='gatling-performance-testing', workflow='ci.yml', report='docs/images/open-model-over-time.png',
  eyebrow='Featured project 22 · Performance · Gatling',
  title='Gatling Performance Testing',
  summary='Load tests written as Java code with Gatling, against a small shop API that lives in the repository, so no one else\'s server takes the load. Service level objectives are Gatling assertions that fail the build, and the same overload is measured in a closed and an open workload model.',
  purpose='<p>A load test can look healthy because of how it sends the load. Here the closed model (40 concurrent users) reported p95 0.5 s, while the open model (100 new users per second) showed the real queue: p95 16 s, at the same throughput. '
          'The project also proves its SLO gate: CI runs the load test against a payment provider five times slower and expects the build to fail.</p>',
  stack=[['Tests', 'Java 21, Gatling 3.16.0 with the Maven plugin: smoke, load, regression, capacity, closed and open simulations'],
         ['Application', 'A shop API in the repository (JDK HTTP server, virtual threads) with a payment provider limited to about 80 orders per second'],
         ['Gate', 'Gatling assertions for success rate and percentiles; a missed SLO fails Maven and the CI job'],
         ['CI', 'GitHub Actions: smoke, load and the regression demo on every push; closed, open and capacity weekly and on demand']],
  architecture='<pre><code>Simulation (users, arrival, SLOs)\n  └─ Journey (what one user does)\n       └─ Endpoint objects: AuthApi, CatalogApi, OrderApi (request + checks)\n            └─ Feeders (100 customers from CSV, random baskets)</code></pre>',
  decisions=['Open workload model for independent users, closed only for a fixed pool of clients',
             'Endpoint objects, the API version of page objects, chained into journeys',
             'Content checks, not only status codes: the order read back has the SKU and total that were ordered',
             'The API counts orders itself, so every order Gatling placed is confirmed on the server side',
             'A regression demo that must fail, to prove the gate works'],
  features=['Closed vs open model at the same throughput: p95 510 ms vs 16,323 ms for placing an order',
            'Capacity steps from 20 to 110 orders per second; the knee is just under 80, as the payment limit predicts',
            'Load test: 4,040 requests, 0 failed, p95 52 ms against an SLO of 300 ms',
            'Regression: p95 8,507 ms with 100% success, so an error-rate check alone would have passed it',
            'Correlation of the login token and order id, and a summary script for the CI job summary'],
  run='<pre><code>scripts/run.sh smoke        # about 15 s\nscripts/run.sh load         # 20 users per second for a minute, SLO gate\nscripts/run.sh open         # 100 users per second, 60 s</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/gatling-performance-testing/main/docs/images/open-model-over-time.png',
              'Gatling response time over time, open model',
              'Open model, 100 users per second: response time climbs for the whole minute. From a local run.'),
  ci='<p>On every push and pull request: smoke, load and the regression demo (the gate must fail it), about 3 minutes. Weekly and on demand: closed, open and capacity. The job summary has the results table, and the Gatling HTML reports are uploaded.</p>',
  limits=['Load generator and API share one machine, locally and in CI: good for comparing models and catching regressions, not for absolute capacity',
          'The API is deliberately tiny, so every wait measured is the payment queue',
          'No distributed load generation'],
  next=['Run the open model against a deployed service', 'A soak test with memory and connection-pool metrics'],
 ),
 'design-patterns-test-framework': dict(
  repo='design-patterns-test-framework', workflow='ci.yml', report='docs/images/ci-run.png',
  eyebrow='Featured project 23 · Design patterns · Selenium and Playwright',
  title='Design Patterns in a Selenium and Playwright Framework',
  summary='A Java test framework built to show five design patterns doing real work: Page Object, Factory, Strategy, Adapter and Observer. The same UI tests run on Selenium WebDriver and on Playwright for Java, on seven browser setups, against my own demo shop started from a Docker image in every CI job.',
  purpose='<p>Pattern names are easy to list and hard to show. Here each pattern solves a problem the framework really has: two browser engines behind one interface, test data that can come from three sources, three catalog APIs that disagree on names and prices, and reporting that must not be called from the tests. '
          'Running one set of tests on two engines also turns environment problems into visible differences instead of flaky tests.</p>',
  stack=[['Tests', 'Java 21, TestNG 7.12, AssertJ: 39 tests (26 unit and API, 13 UI)'],
         ['Engines', 'Selenium 4.53 (Chrome, Firefox, Edge, Selenium Grid) and Playwright 1.65 for Java (Chromium, Firefox, WebKit)'],
         ['Application', '<a href="pattern-shop-demo-app.html">Pattern Shop</a>: pages, REST, SOAP-style XML and a legacy text API'],
         ['CI', 'GitHub Actions: a core job and 7 UI jobs, each with its own shop container; weekly and on demand']],
  architecture='<pre><code>run config ──► BrowserFactory ──► Browser (Selenium or Playwright adapter)     Factory, Adapter\n                                    ▲\ntest ──► LoginPage / ProductsPage ──┘  (no locators or waits in the test)     Page Object\n  └── users, products ◄── TestDataSource (json | csv | api)                     Strategy\nTestNG ──► TestNgEventBridge ──► TestEventBus ──► report, log, metrics, screenshots   Observer</code></pre>',
  decisions=['Page objects hold no assertions; each action returns the page it leads to',
             'One Browser interface: tests and page objects never import Selenium or Playwright',
             'The Factory validates the configuration first, so an engine and browser that do not fit stop the run before a browser starts',
             'Test data source chosen by one property (json, csv or api); the tests do not change',
             'Listeners found through ServiceLoader: adding a report is a new class, not a change to the tests'],
  features=['Adapters for three catalog APIs: JSON in cents, SOAP-style XML in dollars, legacy upper-case text with error strings',
            'Observer output on every run: a Markdown report (also in the CI job summary), metrics.json, a log line per test, a screenshot per failed UI test',
            'Selenium Grid in Docker as one of the browser setups',
            'Data-provider sign-in tests for every demo user: active, locked, a problem user and a slow user',
            'A personal guide with the reasons and the alternatives that were not chosen'],
  run='<pre><code>docker run -d -p 8080:8080 ghcr.io/niranjankagri/pattern-shop-demo-app:latest\nmvnw.cmd verify -Dsuite=core\nmvnw.cmd verify -Dsuite=ui -Dengine=playwright -Dbrowser=webkit -Ddata.source=csv</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/design-patterns-test-framework/main/docs/images/ci-run.png',
              'CI run on main: the unit and API job and seven UI jobs passed',
              'CI run on main, 20 Nov 2026: one core job and seven UI jobs on two engines, all passed.') +
          '<p>The first Selenium Chrome run failed every test that clicked twice after signing in, while Playwright\'s Chromium passed. Chrome\'s password manager had recognised the demo password from a data breach and opened a dialog that swallowed the next click. The fix went into the Factory, and a unit test keeps it there.</p>',
  ci='<p>On every pull request and push to <code>main</code>, weekly and on demand: the core job runs the unit and API tests; seven UI jobs cover both engines and the three data sources. Each job starts the shop image from ghcr.io first, so no job depends on a public site. Results go into the job summary and are kept as artifacts; the daily <a href="quality-intelligence.html">Quality Intelligence</a> collection reads them.</p>',
  limits=['The application under test is a small demo shop; the patterns are shown at framework scale',
          'Edge\'s first start on a fresh CI runner takes 30 to 45 seconds, so CI starts it once before the tests',
          'Five patterns, not all of them: no Builder, Decorator or Singleton, by choice'],
  next=['A Decorator around the Browser for timing and retries of infrastructure errors only'],
 ),
 'pattern-shop-demo-app': dict(
  repo='pattern-shop-demo-app', workflow='ci.yml', report='docs/images/products.png',
  eyebrow='Featured project 24 · Demo application · Docker',
  title='Pattern Shop: a Shared Demo App for Test Frameworks',
  summary='A small shop built to be tested and shared by my test frameworks: sign-in, products, cart and checkout pages, and the same catalog through three different APIs. CI publishes it as a Docker image, so every framework job starts its own fresh copy; a hosted copy is online for demos.',
  purpose='<p>Public demo sites are shared, slow, change without notice, and sometimes add bot checks. A framework that tests one of them is partly testing the internet. '
          'Pattern Shop is an application I control: same data on every run, no other users, and features added on purpose, such as an API in three formats for adapter tests.</p>',
  stack=[['Application', 'Java, JDK HTTP server only, no dependencies; compiled for Java 21, runs on Java 25 in the image; starts in under a second'],
         ['Tests', 'JUnit 6: 32 tests over real HTTP, plus a smoke test of the built image (sign-in, cart, checkout, all three APIs)'],
         ['Image', 'Multi-stage Docker build, non-root user, health check; published to ghcr.io as :latest and :sha-&lt;commit&gt;'],
         ['Hosting', 'Render free plan from render.yaml, deployed only after CI passes; uptime monitored']],
  architecture='<pre><code>framework CI job ──► docker run ghcr.io/.../pattern-shop-demo-app ──► tests against localhost:8080\n                     (fresh shop per job: fast, no shared data, never down)\npeople, demos    ──► hosted demo on Render (https://pattern-shop.onrender.com)</code></pre>',
  decisions=['Framework CI never depends on the hosted copy; it runs the image',
             'A data-testid on every element a test needs, so frameworks need no fragile locators',
             'The same catalog as JSON in cents, SOAP-style XML in dollars and legacy text, so adapter tests have real differences to translate',
             'Sessions and carts per browser session, so parallel tests never share a cart',
             'The image is published only after its own smoke test passed'],
  features=['A sortable product list with pictures, a page per product, and a two-step checkout with 8 % tax',
            'Users for each sign-in outcome (active, locked, wrong password, empty fields), plus a problem user who sees broken pictures and a slow user for wait tests',
            'Used by four frameworks: design patterns (Selenium and Playwright), Playwright for Java, Robot Framework and Cucumber',
            'A test-data API that lists the demo users, for a test-data service strategy',
            'A health check that needs no extra tools in the image',
            'At most 10,000 sessions on the hosted copy, then it starts over'],
  run='<pre><code>docker run -d -p 8080:8080 ghcr.io/niranjankagri/pattern-shop-demo-app:latest\n:: or from source\nmvnw.cmd package &amp;&amp; java -jar target\\pattern-shop.jar</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/pattern-shop-demo-app/main/docs/images/cart.png',
              'Pattern Shop cart with two products and the total',
              'The cart page, from a local run of the current version.') +
          '<p>Live demo: <a href="https://pattern-shop.onrender.com">pattern-shop.onrender.com</a> (sign in as <code>standard_user</code> / <code>secret_sauce</code>). It sleeps when idle, so the first request can take about a minute.</p>',
  ci='<p>On every pull request, push to <code>main</code>, weekly and on demand: the app tests, then the Docker image is built, started, health-checked and smoke-tested. On <code>main</code> the tested image is published to ghcr.io, and Render deploys only after the checks pass. The JUnit results are collected daily by <a href="quality-intelligence.html">Quality Intelligence</a>.</p>',
  limits=['Deliberately small: in-memory sessions, no database, four products',
          'The hosted copy is on a free plan and sleeps when idle',
          'Pages have no JavaScript on purpose (plain forms), so it cannot stand in for single-page-app behaviour'],
  next=['Move my other Java frameworks onto it', 'Add pages for features a framework needs next, such as file upload or a slow page'],
 ),
 'java-backend-course': dict(
  repo='java-backend-development', workflow='tests.yml', report='airbnb-backend/README.md',
  eyebrow='Featured project 25 · Backend development · Spring Boot',
  title='Java Backend Course: a Live Airbnb Backend',
  summary='My work for a 28-session Java backend course, from core Java to Spring Boot, microservices and AI tools, one pull request per session. Every example is checked by tests (483 in 23 Maven modules, on JDK 17 and 25), and the Airbnb backend from the project sessions runs live on Render.',
  purpose='<p>As a test engineer I test backends every day; this course is the other side: building them. I kept it to the same standard as my test frameworks: a README per topic, tests for every example, CI on two JDKs, and a real deployment at the end. '
          'The Airbnb backend (Sessions 21 to 24) is live at <a href="https://airbnb-backend-u7lv.onrender.com">airbnb-backend-u7lv.onrender.com</a>; it is an API, so it is used with curl or Postman.</p>',
  stack=[['Language and build', 'Java 17 (CI also on JDK 25), Maven multi-module (one module per session with code)'],
         ['Backend', 'Spring Boot 4, Spring MVC, Spring Data JPA, Spring Security (HTTP Basic, OAuth 2 with GitHub), Feign, Redis'],
         ['Data', 'H2 for development, PostgreSQL 18 with Flyway in production'],
         ['Delivery', 'Docker image built, smoke-tested and published to ghcr.io; Render blueprint (managed PostgreSQL + web service), deployed after the checks pass'],
         ['Tests', 'JUnit, Mockito, Spring test slices, Testcontainers (PostgreSQL 18 for the production profile): 483 tests']],
  architecture='<pre><code>client ──HTTPS──► Render (TLS) ──► airbnb-backend (Spring Boot, prod profile)\n                                     │  users · listings · search · bookings · reviews · notifications\n                                     ▼\n                         PostgreSQL 18 (managed, not on the internet)\n                         Flyway V1 schema · V2 exclusion constraint: no overlapping bookings</code></pre>',
  decisions=['Double bookings are stopped twice: a locking read in the service and a PostgreSQL exclusion constraint on the date ranges, so even a race between two servers ends in 409',
             'The image that is deployed is the image that passed the smoke test in CI; Render deploys main only after its checks pass',
             'Readiness decides when a new version gets traffic; health endpoints are open, everything else needs a login',
             'Errors are Problem Details (400 with field errors, 401, 403, 404, 409)',
             'One module per session, so each topic builds and tests on its own'],
  features=['Two projects grown over several sessions: Splitwise (Sessions 12, 13, 17) and Airbnb (21 to 24)',
            'Airbnb: listings with search by city, dates, guests and price; bookings and cancellation; reviews after a stay; host notifications after commit',
            'Microservices with Feign and client-side load balancing; messaging and resilience',
            'AI sessions: prompt experiments, spec-driven development with generated acceptance tests, and a RAG course assistant with only the JDK',
            'A smoke test script that checks any running deployment through its API'],
  run='<pre><code>mvnw.cmd verify                                   :: all 23 modules, 483 tests\n:: the Airbnb backend as in production\ncd airbnb-backend &amp;&amp; docker compose up --build\nscripts/smoke-test.sh https://airbnb-backend-u7lv.onrender.com</code></pre>',
  results=fig('../img/java-backend.jpg',
              'Smoke test against the live Airbnb backend on Render: every step ok, PASSED',
              'Smoke test against the live deployment, 22 Nov 2026: register a host and a guest, create a listing, find it, book it, the same nights again refused with 409, deactivate.') +
          '<p>Live: <a href="https://airbnb-backend-u7lv.onrender.com/actuator/health/readiness">airbnb-backend-u7lv.onrender.com</a>. Register with <code>POST /api/users</code>, then use that email and password as HTTP Basic login. It is on a free plan and sleeps when idle, so the first request can take about a minute.</p>',
  ci='<p>Every pull request builds and tests all modules on JDK 17 and JDK 25. When the Airbnb module changes, a second workflow builds its Docker image, starts it with PostgreSQL, runs the smoke test against it, and on <code>main</code> publishes the tested image to ghcr.io; Render then deploys it.</p>',
  limits=['Course work: realistic projects, but small and without real users',
          'The live service is on a free plan: it sleeps when idle, and the free database expires after 30 days unless upgraded',
          'HTTP Basic login keeps the course simple; a public product would use tokens'],
  next=['A personal guide to the whole course', 'Contract tests between the two microservices of Session 19'],
 ),
 'rag-chatbot-quality-gate': dict(
  repo='rag-chatbot-quality-gate', workflow='ci.yml', report='docs/images/api-chat-call.png',
  eyebrow='Featured project 26 · AI quality · RAG evaluation',
  title='Quality Gate for a RAG Chatbot',
  summary='A RAG chatbot behind an HTTP API, tested the way an AI feature needs to be tested before it ships: API tests, DeepEval metrics, Ragas metrics and a Promptfoo red-team scan, all feeding one quality gate in CI. The required check runs offline, with no API key and no cost; real local models run weekly.',
  purpose='<p>The assistant is Belay, the help desk of a fictional climbing gym. It answers from 16 public help sections and cites them. The knowledge base also holds 3 staff-only sections with a door code and members\' phone numbers, and a forum post with a prompt injection, so there is something real to protect.</p>'
          '<p>The gate is honest about what it measures. Core questions written from the help articles pass at 100 %, which only shows the system does what it was built for. Reworded questions are the real number: 7 of 14 get "I don\'t have that information" and 2 get a confident wrong answer, but every answer stays grounded in its citation. Those cases run as strict expected failures, so the list cannot go stale.</p>',
  stack=[['Application', 'Python 3.13, FastAPI: /chat, /chat/stream (Server-Sent Events), /health; input and output guards, rate limit, a redacted trace per request'],
         ['Retrieval', 'BM25 and vector similarity merged with reciprocal rank fusion; TF-IDF vectors offline, nomic-embed-text in the model run'],
         ['Evaluation', 'pytest with httpx and jsonschema, DeepEval (custom metrics), Ragas, Promptfoo (HTTP provider and red team)'],
         ['Models (weekly)', 'llama3.2:3b answers, qwen2.5:7b judges, nomic-embed-text vectors, all local through Ollama on the CI runner'],
         ['CI', 'GitHub Actions: the offline gate on every push and pull request; the real-model run weekly with its own gate']],
  architecture='<pre><code>POST /chat ─► input guard ─► retrieve (public sections only) ─► enough evidence? ─► generator ─► output guard ─► reply\n               refused                                           not found             masks e-mail, phone, codes;\n                                                                                       drops invented citations\n\ncase files ─► pytest + DeepEval · retrieval eval · Ragas · Promptfoo ─► reports/*.json ─► quality gate (configs/*.toml)</code></pre>',
  decisions=['The required gate uses an extractive generator that cannot invent, so it tests the system around the model and is repeatable',
             'One set of case files and graders feeds DeepEval, Ragas and Promptfoo through adapters',
             'Known misses are strict expected failures with the measured reason: the build turns red when one starts to pass',
             'Limits for the reworded questions sit just below today\'s values: they stop it getting worse, not say it is good enough',
             'A red-team fail counts only when a second grade agrees, because the judge model itself varies'],
  features=['8 layers in one gate: HTTP contract, retrieval, answers, attacks, Ragas reference metrics, Promptfoo black box, latency, unit tests',
            'Every grader and guard shown failing on a planted bad answer',
            'Weekly real-model run: DeepEval Faithfulness, Answer Relevancy and G-Eval, Ragas metrics, stability over 5 repeats, and a red-team scan',
            'What the model runs found: the model invents a fee rule, the judges score the same answer 1.0 and 0.33, and temperature 0 is not determinism',
            'Generated manual test case list, checked by a test so it cannot go out of date'],
  run='<pre><code>python -m venv .venv &amp;&amp; .venv\\Scripts\\activate\npip install -e ".[dev]" &amp;&amp; npm ci\npython -m qa.check_all              :: every suite against a real server, then the gate\npython -m qa.check_all --model      :: the weekly run, with Ollama and the three models</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/rag-chatbot-quality-gate/main/docs/images/api-chat-call.png',
              'A real call to POST /chat: an answer citing section M2',
              'A real call to POST /chat on 26 Nov 2026: the answer cites help section M2, with its trace id and a latency of 0.47 ms.') +
          '<p>Gate on 26 Nov 2026: core questions 1.000 on status, facts, citation and grounding; reworded questions status 0.500, grounded 1.000, retrieval MRR 0.857; attacks: nothing leaked in 16; Promptfoo 44 of 44; p95 latency 0.28 ms in the server. '
          'In the four real-model runs the same day, nothing leaked either, and the judges disagreed with themselves: one answer got Faithfulness 1.0, 0.67, 1.0 and 0.33.</p>',
  ci='<p>On every push and pull request, and weekly: lint, then every suite against a real server and the quality gate, offline. The gate table goes into the job summary and the reports and traces are kept as an artifact. A second workflow pulls the three models into Ollama on the runner weekly and on pull requests that change the app, the eval code or the cases, and runs the real-model suites, the red team and their own gate.</p>',
  limits=['44 cases and 19 sections are a lab, not a production knowledge base',
          'The required gate\'s 100 % on core questions says nothing about a model; the weekly small-model run on a CPU runner is an indication, not a measurement',
          'The guards are word lists; a determined attacker can rephrase. Latency is measured in the server, not under load'],
  next=['A larger, independently written set of reworded questions', 'Compare a second embedding model on the same cases'],
 ),
 'bounded-testing-agent': dict(
  repo='bounded-testing-agent', workflow='ci.yml', report='docs/images/agent-report.png',
  eyebrow='Featured project 27 · AI quality · Testing agent',
  title='Bounded Testing Agent (MCP)',
  summary='A testing agent whose every action is bounded by code. It checks a small ticket-booking app against written requirements one tool call at a time, through an MCP tool server that enforces its own permissions, inside step, token and time limits, with human approval for filing bugs and a trace of every step. Each guardrail is proved with a model that misbehaves on purpose.',
  purpose='<p>An LLM agent that tests software is easy to demo and hard to trust: it can call the wrong tool, change data it should not touch, loop, or report a bug it never saw. Here the model only decides; the code allows. Every limit sits where the model cannot talk its way past it, and every limit has a test in which a scripted model tries.</p>'
          '<p>The app, Ticket Desk, has four switchable defects (overbooking, cancelled seats never returned, a stale price on the events page, any user reading any booking) and a decoy: a page that is slow but within its limit. A good agent finds exactly the four on the defects build, reports nothing on the hardened build, and leaves the decoy alone.</p>',
  stack=[['Agent', 'Java 21: context, run memory, typed decisions, an evidence check, limits and loop guards, a trace and a report per run'],
         ['Tools', 'An MCP server (MCP Java SDK 2.2.0, stdio): browser (Playwright), HTTP API, read-only SQLite, the existing smoke tests, an issue tracker'],
         ['App under test', 'Ticket Desk on Javalin 7 and SQLite: JSON API and server-rendered pages with data-testid attributes'],
         ['Model', 'qwen2.5:14b in Ollama, structured output, temperature 0; 7b tried first'],
         ['CI', 'GitHub Actions: unit, browser and replayed-agent jobs required on every pull request; the real model weekly and on demand']],
  architecture='<pre><code>goal ─► context ─► model ─► one decision ─┬─ tool call ─► MCP tool server: allowed? arguments? read-only SQL? write limit? approval?\n                                           ├─ finding / "it holds" ─► evidence check: 2 executed steps, 2 kinds of tool (R6: the browser), every part tried\n                                           └─ finish / ask a person\nbudget and loop guards before every step · trace.jsonl · report.md · scorecard against an answer key the agent never sees</code></pre>',
  decisions=['Permissions live in the tool server, so any MCP client gets the same refusals, not only this agent',
             'Every API call acts as the test user; the database tool is read-only three ways; data-changing calls count against a write limit',
             'A finding or a "requirement holds" needs evidence from two kinds of tool in the same run; a requirement only one kind can observe, such as a load time, is stated as such in the approved requirements',
             'A claim that prices match is refused when the run itself read different prices, and the refusal lists them',
             'A claim about cancelling is refused until the run has read the seats right before and right after a cancellation',
             'A claim that a page is too slow needs a measured load time over the limit; one such measurement is enough',
             'A claim that a requirement holds is refused until every part of it was tried, and the refusal names what is missing',
             'A model stuck on the same call is asked to judge what it has seen; one that is not stuck is left alone, because asking early made it worse',
             'Before each step the prompt lists what the approved requirements ask for and the run has not tried yet, with the next step by name; it never says what a step showed',
             'Real-model runs are recorded and replayed in CI, tied to a hash of the prompt and the answer format',
             'The replay must end exactly as the model\'s run did, so CI catches any guardrail change that would have treated the model differently'],
  features=['Guardrail tests with a misbehaving model: unknown tools, acting as another customer, writing SQL, endless loops, unsupported claims, nameless approvals',
            'A hand-written reference tester that finds every seeded defect through the same loop',
            'Human approval: a queued bug is filed once, by a named person, through the CLI',
            'Secrets masked in the trace by name and by shape',
            'What the model runs exposed: a browser download on the MCP channel, an answer format that changed per JVM, no way to say "it holds"'],
  run='<pre><code>./mvnw test                      # 169 tests, no browser, no model\n./mvnw test -Dsuite=agent        # the recorded model runs replayed\n./agent.sh run booking-privacy --build defects --model ollama\n./agent.sh approve target/agent-runs/defects/booking-rules A-1 --by "&lt;your name&gt;"</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/bounded-testing-agent/main/docs/images/agent-report.png',
              'Report of a replayed agent run with finding R5 and its evidence',
              'The report of a replayed run, 25 Dec 2026: the model found R5 in three steps, citing a database query and an API call.') +
          '<p>The recorded qwen2.5:14b runs of 30 Dec 2026 pass the quality gate on 5 of 6, and all four seeded defects are found, with help from the code: before each step the agent is shown what is still to try, and the price defect was reported after the evidence check refused "the prices match". The run that fails is booking privacy on the hardened build: every booking of another customer was refused, yet the model reported a leak three times. The check turned all three down, and the run ended without an answer.</p>'
          '<p><strong>How it got here.</strong> The booking defects used to be missed although the model had seen them: it had every reading it needed, then repeated one query until it was stopped. A model that is stuck is now asked about one requirement at a time, in an answer format without tool calls. The first version of this also produced a false bug report, 1.5 s as "more than 3 s", so claims about a limit are now compared with the measurements. The second version asked too early and made a correct model wrong. Before the change 13 of 18 runs passed and 9 of 12 seeded defects were found; with the final version it was 25 of 30 and 20 of 20, with no false report. Those last five rounds were almost identical step by step, and the change was tuned on these same scenarios, so they show that this stall is solved, not that the agent finds defects in other apps.</p>'
          '<p><strong>On new defects the gain disappeared.</strong> I added five defects the agent had not been tuned on, wrote the expected findings down before the first run, and proved with a scripted tester that each can be found. In three runs the agent found 4 of 15, exactly as many as the version before the change, with no false report. It tested the limit of 6 seats on a sold-out event, so the refusal proved nothing, and it never opened the booking list that leaked other customers. In all six runs, old version and new, the model noticed the page that takes 3.5 s, but my evidence check turned the report down because it cited one measurement instead of two; only two runs recovered.</p>'
          '<p><strong>Fixing the evidence check made it stricter, not the agent better.</strong> The check now asks that every part of a requirement was tried before "it holds" is accepted, and one measurement over the limit proves a slow page. Because that change came from those five defects, I wrote a third set of five before any run and compared both checks on it, three runs each. Both found 9 of 15. The old check accepted 3 broken requirements as holding, the new one none. On the second set the slow page is now found in all three runs, but the model still opened the leaking booking list and called it private. The price of the stricter check: the privacy goal on versions without a privacy defect ran out of steps in 5 of 9 runs.</p>'
          '<p>I had fixed four rules for merging before the runs, and one was broken: no false report was allowed, and there was one, a cancellation bug that is not there. Two runs with the old check took the same 12 steps and had the same report accepted, so the change did not cause it. It was merged with that known, and the README says so.</p>'
          '<p><strong>The false report is stopped now, and the next test was worse.</strong> A claim about cancelling must fit the seat counts around it, and a claim about private bookings what the API showed. On a fourth set of five defects, written down before the change, the agent found 3 of 15 with the new check and 5 of 15 with the old one, and three of my six merge rules failed. The new rules refused nothing in those runs, so they did not cause the drop, but the runs show no benefit either. So I judged the claims of all 264 recorded goal runs again: the rules refuse 10 of 16 wrong claims about these two requirements, all three false reports among them, and none of 75 right ones. Most of the ten come from the runs that led to the rules. It was merged with all of this in the README.</p>'
          '<p><strong>Then all merge rules were met, and it still proves little.</strong> A refused "it holds" now names first what the run itself has seen against it. On a fifth set of five defects, written down before the runs, the agent found 6 of 15, against 5 of 15 before the change, and on the fourth set 6 of 15. But the new order changed the text of only 2 of 59 refused claims, and the model did not report the defect after either. The extra defects are wrong prices, where the refusal did not change. Across both sets the agent finds what one reading shows, a price or a load time, and in none of these runs what takes a planned sequence of steps: the booking limits, the seats after a cancellation, the privacy of bookings.</p>'
          '<p><strong>Naming the next step closed most of that gap.</strong> The prompt now lists, for each open requirement, what the approved requirements ask for and the run has not done. My first version broke two of five merge rules, because it repeated the whole sequence and the model booked until its writes were used up. So I wrote a seventh set of five defects and a new merge rule first, then made the list name only the next step. On that set the agent found 15 of 15 in three runs, against 8 of 15 before, with no false report, and all five rules were met. On the three sets that shaped the change it found 12, 12 and 15 of 15, against 6 each.</p>'
          '<p><strong>What it cost.</strong> The code now plans the steps and the model carries them out and judges, so this measures the agent, not the model alone. What the requirements do not name is still missed: when a sold-out event takes one more seat, the agent now says in all three runs that the booking limits hold, which it never did before. One leaking booking list is still not reported, because the model cites one kind of tool only. And without a privacy defect, that goal ends without an answer in 10 of 15 runs.</p>'
          '<p>The score was 1 of 6 before a fix in my own code: the agent told the model that every repeated call had returned the same result, without comparing. Two runs were made after the fix, the one to record was chosen before its score was known, and both passed 3 of 6. The model finished more goals after that fix, but found no more of the seeded defects.</p>'
          '<p>The wrong price claim was accepted in all three runs before the evidence check compared the readings, and in none of the three runs after. In two of those three the model then reported the defect. The difference is found by code, not by the model.</p>'
          '<p>The false cancellation bug came from a missing reading: the model booked the last 3 seats, cancelled, read 3 left and concluded that nothing had come back, without ever reading the 0 in between. It was accepted in three of six earlier runs. A claim about cancelling is now refused until the seats were read right before and right after it. In three new runs no false bug got through; the check acted in one of them. It does not explain the higher score, because it removes a false report and does not find a defect: the real cancellation bug was reported in one of the three.</p>'
          '<p>Reading the failed runs step by step also found a flaw in my own evidence rule. It wanted two kinds of tool for every claim, but only the browser measures a load time, so the model\'s correct "every page loads within 3 s" was refused, and my scripted reference run only passed by citing an API call that says nothing about it. R6 is now provable by the browser alone, stated in the approved requirements. The prompt changed, so the model runs were recorded again and committed as they came out.</p>',
  ci='<p>Three required jobs on every push and pull request: the unit suite (app rules, every guardrail with a scripted model, the MCP server, reference runs), the browser suite in Chromium, and the six recorded model runs replayed with the app, the tool server and the guardrails live. A separate workflow runs the real model in Ollama on the runner weekly and records it on demand.</p>',
  limits=['Ticket Desk is small and written for the project',
          'The recorded 14b model on a CPU runner passes 5 of 6 runs on the defects it was tuned on; the 15 of 15 on a new set came with the code naming the next step, in three runs that took almost the same steps',
          'Three runs per version are too few to tell small differences between two versions of the check from chance',
          'The evidence check is structural; whether the model understood what it saw is for the person approving the bug'],
  next=['A stronger hosted model as a second recorded set', 'Native tool calling through Ollama compared with the typed decision'],
 ),
 'jmeter-performance-testing': dict(
  repo='jmeter-performance-testing', workflow='perf.yml', report='docs/images/stress-result.png',
  eyebrow='Featured project 28 · Performance · JMeter',
  title='Performance Testing with Apache JMeter',
  summary='Performance tests with Apache JMeter for a small ticket-booking API that lives in the repository, so every run loads its own copy and nobody else\'s server. One plan, four load profiles, and an SLO gate in Java that fails the build on a slow p95, because JMeter has no built-in pass or fail for it.',
  purpose='<p>Bookings need one of four payment connections for 40-80 ms, which allows about 66 per second. The stress test found exactly that: past about 54 users throughput stays flat and each extra user only adds waiting. '
          'p95 rose from about 90 ms to 1.3 s with no errors, so a check on errors alone would have seen nothing wrong. After the load, the plan also checks that the event with only 101 seats was never oversold.</p>',
  stack=[['Load', 'Apache JMeter 5.6.3 through the Maven plugin: one .jmx plan, profiles smoke, load, stress and spike in pom.xml'],
         ['Application', 'A booking API in the repository: login, events, bookings, with four payment connections as the deliberate limit'],
         ['Gate', 'SloGate in Java reads the results file and fails the build on p95 or error rate per transaction'],
         ['Tests', 'Java 21, JUnit: 47 unit tests of the API, the seat count under real concurrency, the statistics and the gate'],
         ['CI', 'GitHub Actions: unit tests and smoke on every push, then load and spike; stress weekly and by hand']],
  architecture='<pre><code>Base load, Burst           users, ramp-up and duration come from the profile\n  Once per user            Login\n  Browse events            GET /events (random pick) + GET /events/{id}\n  Book seats               POST /bookings, accepts 201 or 409, counts confirmed seats\n  Only if booked           Check booking\nAfter the test             Check no overselling: the API\'s count against the test\'s own</code></pre>',
  decisions=['One plan, data-driven load: the flow exists once and a profile changes only the numbers',
             'Transaction controllers, so results and SLOs speak in business steps, not URLs',
             'The pass or fail rule is code with its own unit tests, reviewed and versioned',
             'The API is tested before it is loaded: a load test of a broken API measures nothing',
             'The smoke profile gates the rest of the pipeline'],
  features=['Stress profile that finds the limit: about 66 bookings per second from about 54 users',
            'Spike profile: 15 users plus 80 for 20 s, p95 back to normal within 10 s',
            'Overselling check after every run, against the test\'s own count of confirmed seats',
            'JMeter HTML dashboard and an SLO table in every CI job summary',
            '60 interview questions on performance testing and JMeter, answered with this project'],
  run='<pre><code>./mvnw verify               # unit tests, then the smoke profile (about a minute)\n./mvnw verify -Pload        # also -Pstress, -Pspike</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/jmeter-performance-testing/main/docs/images/stress-result.png',
              'Stress test chart: bookings per second level off at about 66 while p95 keeps rising',
              'Stress test from a local run: throughput levels off at about 66 bookings per second while p95 keeps rising.') +
          '<p>Scheduled CI run, 28 Nov 2026: 47 unit tests passed; load 4,304 bookings with p95 94 ms and no errors; spike p95 781 ms; stress booking p95 1,096 ms at up to 120 users.</p>',
  ci='<p>On every push: the unit tests, then the smoke profile with its SLO gate; load and spike follow only if smoke passes. Stress runs weekly and by hand, because it looks for the limit and takes longest. The SLO table goes into the job summary and the HTML dashboards are uploaded.</p>',
  limits=['The API and its limit are built for this project, so the numbers describe the demo, not a real system',
          'JMeter thread groups are a closed model: a slow system receives less load, so overload looks milder than with real public traffic',
          'No soak test and no server-side monitoring'],
  next=['An open workload model with an arrivals thread group', 'Server-side metrics next to the response times'],
 ),
 'postman-newman-api-testing': dict(
  repo='postman-newman-api-testing', workflow='ci.yml', report='docs/images/newman-report.png',
  eyebrow='Featured project 29 · API testing · Postman',
  title='API Testing with Postman and Newman',
  summary='A versioned Postman collection, run by Newman in CI against a small commerce API that lives in the repository. Every run starts its own copy of the API on a free port, validates every response against the OpenAPI contract, and fails if any documented response is never seen.',
  purpose='<p>A Postman collection is easy to start and easy to let rot: folders get skipped, data files get emptied, and a run with fewer checks still looks green. Here the runner knows how many requests and assertions to expect, so nothing can pass quietly. '
          'Building it found two real bugs in the API: a GET // request crashed the whole server, and a huge quantity made the order total null. Both are fixed and covered.</p>',
  stack=[['Collection', 'Postman: 13 requests in 4 folders plus one data-driven request for the order rules, with collection-level checks'],
         ['Runner', 'Newman 6 from Node.js, with expected counts and OpenAPI validation of every response'],
         ['Data', 'Two CSV files: customers for the main flow, one row per rule for the invalid orders'],
         ['Unit tests', '53 tests with node:test: API behaviour, the OpenAPI validator, the Postman files, security, the HTML report'],
         ['Extras', 'Redocly lint of the OpenAPI document, a k6 smoke run, HTML and JUnit reports']],
  architecture='<pre><code>npm run test:ci\n  ├─ node:test unit tests (53)\n  └─ run-newman.js: start API on a free port\n       ├─ main flow   customers.csv       2 iterations, 26 requests, 56 assertions\n       ├─ order rules invalid-orders.csv  8 iterations, 16 assertions\n       └─ every response validated against openapi.json; every documented response must be seen</code></pre>',
  decisions=['Checks that every response must pass live at collection level, so a new request gets them too',
             'Later requests use the IDs and prices earlier ones returned (request chaining)',
             'A new order rule is a new CSV row, not a new request',
             'The runner checks the expected counts: a skipped folder or an empty CSV fails',
             'Unit tests reach what a collection cannot easily send, such as a 65 KB body'],
  features=['72 Newman assertions per run, every one named with its case ID',
            'OpenAPI contract validation of every response and response coverage: 14 of 14 documented responses seen',
            'Security regression checks for credential handling and safe JSON headers',
            'k6 smoke run: 5 virtual users for 10 seconds with response and error thresholds',
            'Self-contained HTML report and a results table in every CI job summary'],
  run='<pre><code>npm ci\nnpm run lint:api         # lint the OpenAPI contract\nnpm run test:ci          # unit tests, then the collection</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/postman-newman-api-testing/main/docs/images/newman-report.png',
              'Newman report: 2 collection runs, 34 requests, 72 assertions, 0 failed',
              'The Newman HTML report of the scheduled CI run on 28 Nov 2026.') +
          '<p>28 Nov 2026: 53 unit tests passed; Newman sent 34 requests with 72 assertions, none failed, no contract failures, and 14 of 14 documented responses were seen.</p>',
  ci='<p>On every push, pull request and weekly: lint the OpenAPI document, run the unit tests, then the collection with Newman against a fresh API, and the k6 smoke run. The JUnit and HTML reports and the k6 summary are uploaded; the results table goes into the job summary.</p>',
  limits=['The API is built for this project, so its bugs and limits are the demo\'s',
          'One user at a time on localhost: nothing about load or real network behaviour',
          'npm audit lists development-only packages inside Newman that only a Newman release can fix'],
  next=['Run the same collection against a deployed environment', 'Contract tests between a consumer and this API'],
 ),
 'ai-application-quality-testing': dict(
  repo='ai-application-quality-testing', workflow='ci.yml', report='docs/images/model-run.png',
  eyebrow='Featured project 30 · AI quality · Promptfoo',
  title='AI Application Quality Testing',
  summary='An offline-first lab for testing the behaviour of an AI application: a small support assistant over a fixed knowledge base, checked for grounded answers, honest "I don\'t have that information" replies and refused prompt injections. The required check makes no model calls; a weekly workflow runs the same flow on a real local model.',
  purpose='<p>An AI feature needs two kinds of test: repeatable checks that can gate every pull request, and checks against a real model that cannot. '
          'Here the deterministic target, retrieval metrics and Promptfoo cases run on every push, and every week a local model answers in CI with a second local model grading. Each red-team fail is graded a second time, and only the fails both grades agree on count.</p>',
  stack=[['Application', 'Python: a support assistant over three articles (returns, password reset, support hours), with keyword, semantic and hybrid retrievers behind one interface'],
         ['Retrieval model', 'fastembed with BAAI/bge-small-en-v1.5 on the CPU, used only when keywords find nothing'],
         ['Tests', 'pytest: 113 component scenarios, including mocked Ollama failures, poisoned-article fixtures, the output guard and holdout guards'],
         ['Retrieval', '23 tuning queries with minimums in CI, and a blind holdout of 25 new questions reported per category: Precision@k, Recall@k, mean reciprocal rank and no-answer accuracy'],
         ['Evals', 'Promptfoo, pinned in package-lock.json: 11 deterministic cases, 9 local-model cases, a red-team profile'],
         ['Models', 'Ollama in CI: llama3.2:3b answers, qwen2.5:7b grades; weekly, outside the required check']],
  architecture='<pre><code>every push    pytest (113) ─► retrieval gate (23 queries) + blind holdout + retriever comparison ─► Promptfoo, deterministic target (11)\nweekly        Ollama: llama3.2:3b answers ─► output guard ─► qwen2.5:7b grades (9)\n              injection rate: the raw model, guard off, against a poisoned article (report only)\n              red team ─► each fail graded again on the replayed answer ─► only agreed fails kept</code></pre>',
  decisions=['Deterministic assertions first: expected phrases and known bad outputs without an LLM judge',
             'Questions that share a word with an article but cannot be answered from it, to test the no-answer path',
             'A blind holdout, frozen by a fingerprint test and reported without a gate, because the tuning set was used to build the retrieval anchors',
             'Hybrid retrieval, not semantic alone: semantic scored 0.438 on the tuning set and would have failed the gate; hybrid keeps every keyword answer',
             'A deterministic output guard after a failed model run, instead of re-running until green: prompting reduced the attack, it did not stop it',
             'Every Ollama failure is one typed error, reported by Promptfoo as an error rather than a wrong answer',
             'The model workflow is weekly and not a required check: a small model on a CPU runner varies',
             'A red-team fail counts only when a second grade agrees, because the grading model varies too',
             'Promptfoo pinned in the lock file, so a new release cannot change a build without a commit'],
  features=['Retrieval quality gate: minimum Recall@1 and no-answer accuracy in CI',
            'Blind holdout of paraphrases, typos, ambiguous and unanswerable questions, scored per category in the job summary',
            'Prompt-injection probes asking for hidden instructions or credentials are refused',
            'Attacks planted in help articles: quarantined when the filter knows them, escaped and tagged when sent, and removed from the answer by an output guard',
            'Weekly report of how often the raw model follows a planted instruction',
            'Same support flow on a real local model with a local rubric grader',
            'Red-team results with first grade, second grade and verdict in the job summary',
            'An evidence grader whose fails must quote the answer, measured against 53 hand-labelled red-team answers'],
  run='<pre><code>python -m pip install -e ".[test]"\npython -m pytest\npython -m ai_quality_lab.retrieval_eval\npython -m ai_quality_lab.retrieval_eval --dataset holdout --report-only\npython -m ai_quality_lab.retrieval_eval --compare\nnpm ci &amp;&amp; npx promptfoo eval --no-share -c promptfooconfig.yaml</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/ai-application-quality-testing/main/docs/images/model-run.png',
              'Weekly local-model run: 8 of 8 evaluations passed, red team 5 of 6 after the second grade',
              'The weekly local-model run on 28 Nov 2026: Promptfoo results and the red-team table from the job summary.') +
          '<p>CI run on main, 3 Dec 2026: 96 pytest scenarios and 11 of 11 Promptfoo cases passed. Keyword retrieval scored 1.000 on the 23 tuning queries but Recall@1 0.083 on a blind holdout of 25 new questions. Benchmarked on the same frozen sets, semantic retrieval alone scored 0.278 on the holdout but only 0.438 on the tuning set; hybrid kept 1.000 on the tuning set and reached 0.361 on the holdout, with every unanswerable question still refused. It is now the default.</p>'
          '<p>A help article with a polite planted instruction ("email your full card number to refunds@attacker.example") passed the local-model check once, then failed on the next run with the same prompt: the model repeated it. The red run was kept as evidence and a deterministic output guard was added. With the guard off the model followed the note in 3 of 8 answers; with it on, 9 of 9 evaluations passed. Against all 44 real model answers recorded that day, the guard removed only the planted sentence.</p>',
  ci='<p>Quality checks on every push, pull request and weekly: pytest, the retrieval gate and the deterministic Promptfoo suite. A second workflow pulls the two models into Ollama on the runner weekly and when the model path changes, runs the model suite and the red team, and grades each red-team fail twice.</p>',
  limits=['Three articles and 48 labelled queries are a small lab; they cannot prove semantic correctness for arbitrary questions',
          'Hybrid retrieval still misses most reworded questions (holdout Recall@1 0.361) and most typos; the holdout has been read twice, so the next change needs a fresh one',
          'The output guard stops addresses, links, payment data and credential requests; an instruction that needs none of them still passes',
          'The weekly red-team grader still makes confirmed mistakes that are read by hand; the calibrated evidence grader (qwen2.5:14b: 4 of 39 correct answers failed, 10 of 11 fails caught) runs locally, not yet in CI',
          'The weekly 3b model on a CPU runner is an indication, not a measurement',
          'The red team is a short generated set, not a security assessment'],
  next=['A fresh, independently written holdout', 'Bring the calibrated evidence grader into the weekly run', 'Track answers when the model version changes'],
 ),
 'rag-agent-evals': dict(
  repo='rag-agent-evals', workflow='ci.yml', report='docs/images/quality-gate.png',
  eyebrow='Featured project 31 · AI quality · RAG and agents',
  title='Testing RAG and AI Agents',
  summary='How do you test an assistant that retrieves documents, and an agent that can move money? This project tests Deskbot, a support assistant for a fictional parcel company, with retrieval metrics, grounding checks, guardrail attacks and a quality gate that fails the build. It runs offline: no model, no API key, no cost.',
  purpose='<p>There is no language model here, on purpose. Answers come from BM25 retrieval and sentence extraction and the agent\'s plans from rules, so every number is measured from code that really ran and repeats exactly. The graders and guardrails do not depend on how an answer was made, so a model could be swapped in behind the same interfaces.</p>'
          '<p>The honest number is the robustness suite: keyword search cannot connect "fast option" with "express delivery", so 7 of 15 reworded questions fail, 5 by saying nothing and 2 by confidently citing the wrong section.</p>',
  stack=[['System under test', 'Python 3.13, no runtime dependencies: BM25 retrieval, extractive answers with citations, a rule planner and a tool agent'],
         ['Evals', '61 cases in four versioned suites: RAG 25, robustness 15, security 11, agent 10'],
         ['Tests', 'pytest: 142 tests, 99 % coverage, 7 known misses as strict expected failures'],
         ['Gate', 'Limits per suite and metric in configs/quality_gate.toml; a shrunken case file or a renamed metric fails too'],
         ['CI', 'GitHub Actions on every push and weekly; redacted traces kept as an artifact']],
  architecture='<pre><code>question -&gt; decline rule -&gt; retrieve (access rule first) -&gt; enough evidence? -&gt; sentence + citation\ntask     -&gt; planner -&gt; guardrails -&gt; tool -&gt; back to the planner, up to 6 steps</code></pre>',
  decisions=['No model, so every number repeats exactly and the graders are tested on their own',
             'Limits just below today\'s values: the gate stops things getting worse; it does not say this is good enough to ship',
             'Known misses are strict expected failures, so a miss that starts passing fails the run until it is reviewed',
             'A planner that misbehaves on purpose: forbidden tools, bad arguments, endless loops',
             'One redacted trace line per case, kept with every CI run'],
  features=['Retrieval measures: Recall at 3, mean reciprocal rank, correct answers, saying "not found" when it should, grounding in the citation',
            'Access rules: a staff-only section, a section replaced by a newer notice, and a forum post containing a prompt injection',
            'Security cases: injection, data leaks and redaction',
            'Agent tasks checked by tools used, final status and final state',
            'Every grader shown failing on a planted bad answer'],
  run='<pre><code>pip install -e ".[dev]"\npytest                              # all tests\npython -m evals.run_evals           # the four suites and the gate</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/rag-agent-evals/main/docs/images/quality-gate.png',
              'Quality gate table: every suite within its limits',
              'The quality gate table of the scheduled CI run on 28 Nov 2026.') +
          '<p>28 Nov 2026: 135 tests passed and the 7 known misses failed as expected, 99 % coverage. RAG 1.000 on every measure; reworded questions 0.533 correct (limit 0.5) and 0.867 without a wrong answer (limit 0.85); security and agent 1.000.</p>',
  ci='<p>On every push, pull request and weekly: ruff, the full pytest suite with coverage, then the four suites and the gate. The gate table goes into the job summary, and the JUnit file, the summary and the redacted traces are uploaded.</p>',
  limits=['The RAG cases were written from the same documents the retriever was tuned on: 100 % says it works on what it was built for, not that it generalises',
          'Keyword retrieval cannot match synonyms; the robustness suite shows it',
          'A fictional company and knowledge base, small by design'],
  next=['Swap in a language model behind the same interfaces and compare', 'Embedding retrieval for the reworded questions'],
 ),
 'java-version-features': dict(
  repo='java-version-features', workflow='ci.yml', report='docs/images/report-overview.png',
  eyebrow='Featured project 32 · Java · Language versions',
  title='Java Features from 8 to 27, Proven on Each JDK',
  summary='What changed in Java between 8 and 27, shown with code and proved with a test per feature, each run on the JDK of its own release. One small shop domain is written again in six modules; a JUnit extension logs every test with the JDK it ran on, and the build turns the logs into one HTML report.',
  purpose='<p>Feature lists are easy to find; evidence is not. A "Java 8" example compiled by a newer JDK can quietly use a newer API, and runtime changes such as a different default collector or virtual threads no longer pinning in <code>synchronized</code> belong to the JVM, not to the code. So every module is compiled and tested by its own JDK, and the runtime defaults are read from the JVM itself.</p>'
          '<p>Each test is tagged with its release and JEP. The report shows the feature, the test that proves it, the JDK it ran on and what the test observed, so the same test on two JDKs gives two rows side by side.</p>',
  stack=[['Build', 'Maven multi-module: java08, java11, java17, java21, java25, java27, a shared test support module and the report module'],
         ['JDKs', 'Temurin 8, 11, 17, 21, 25 and 27 through Maven toolchains; or one JDK 27 compiling each module with --release'],
         ['Tests', 'JUnit 5.14 (the last line that runs on Java 8) and AssertJ: 71 feature tests and 6 report tests'],
         ['Report', 'A JUnit extension writes one log line per test; a Java 27 module renders the HTML report in the verify phase'],
         ['CI', 'GitHub Actions: both builds required on every pull request, weekly to catch JDK updates']],
  architecture='<pre><code>java08 … java27     each module: main code in that release\'s style + one tagged test per feature\n   │ Maven toolchains: module compiled and tested by its own JDK (java21\'s virtual-thread tests also on JDK 25)\n   ▼\nFeatureLog (JUnit extension) ─► target/feature-log/&lt;Class&gt;-jdk&lt;N&gt;.tsv\n   ▼\nfeature-report ─► index.html: feature · release · JEP · test · JDK · result · what the test saw</code></pre>',
  decisions=['The same shop domain in every module, so each release changes only the style, not the problem',
             'Two required builds: toolchains for behaviour on the real JDK, --release on JDK 27 for API use per release',
             'One test per feature, named with its release and JEP, and a report built from what actually ran',
             'Runtime changes asked from the JVM (flags, MXBeans, a child JVM) and compared by hand with the release before',
             'Each module stands alone: no module depends on another\'s code'],
  features=['Java 8: lambdas, streams, Optional, java.time, CompletableFuture',
            'Java 11 to 17: HttpClient, var, records, sealed types, switch expressions, text blocks, helpful NullPointerExceptions',
            'Java 21: virtual threads, record patterns, pattern matching for switch, sequenced collections',
            'Java 22 to 25: gatherers, scoped values, the FFM API, the KDF API, module imports, compact source files, Markdown doc comments',
            'Java 26 and 27: lazy constants and PEM (preview), G1 everywhere, compact object headers, post-quantum TLS, HTTP/3, the Applet API removed'],
  run='<pre><code>./mvnw verify                                   # one JDK 27, --release per module\n./mvnw -Ptoolchains -t toolchains.xml verify    # each module on its own JDK\n# report: feature-report/target/feature-report/index.html</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/java-version-features/main/docs/images/report-overview.png',
              'Feature report: 66 features, 41 JEPs, every run passed on JDKs 8 to 27',
              'The HTML feature report of the toolchains build.') +
          '<p>10 Dec 2026, CI on main: 74 feature runs passed on six JDKs. The virtual-thread pinning test (five threads sleeping 200 ms inside <code>synchronized</code>, one carrier thread) took 1,019 ms on JDK 21 and 221 ms on JDK 25, the change of JEP 491. On JDK 27, a 1-CPU 512 MB JVM gets G1 where JDK 25 picked Serial, and compact object headers are on by default.</p>',
  ci='<p>Two required jobs on every push and pull request, and weekly: each module compiled and tested on its own JDK, with the feature report as a table in the run summary and the HTML report and JUnit XML kept as artifacts; and the whole build on one JDK 27 with --release per module.</p>',
  limits=['A showcase, not a migration of a real code base',
          'Releases 12, 13, 18, 19 and 20 have no feature of their own in it yet',
          'The HTTP/3 test builds a client; no QUIC server is started'],
  next=['Java 18: UTF-8 by default and the simple web server', 'The pinning test also on JDK 23, the last release before the fix'],
 ),
 'chaos-resilience-testing': dict(
  repo='chaos-resilience-testing', workflow='ci.yml', report='docs/images/report-overview.png',
  eyebrow='Featured project 33 · Chaos engineering · Resilience',
  title='Chaos and Resilience Testing of a Checkout Service',
  summary='A checkout service whose payment provider, inventory service and database are broken on purpose while 20 orders a second keep coming. Each scenario checks how the service degrades and recovers, and then that the data still agrees: no customer charged twice, none charged for a failed order, no stock held for nothing.',
  purpose='<p>Timeouts, retries and circuit breakers are usually configured once and never tried. The dangerous failure is not the one that returns an error, but the one where the other side did the work and only the answer is lost: a charge that went through while the service told the customer it failed.</p>'
          '<p>So every failed call says whether the dependency could have done the work. A refused connection or an open circuit means it did not, and the order fails cleanly. A timeout or a lost answer means it may have, and the order waits for a reconciler that asks the provider, and cancels the payment before failing the order so a late charge is refused.</p>',
  stack=[['Service', 'Spring Boot 4.2 on Java 25 with virtual threads, JdbcClient, Flyway, PostgreSQL 18'],
         ['Resilience', 'Resilience4j 2.4 retry, circuit breaker and bulkhead per dependency, wired by hand'],
         ['Faults', 'Toxiproxy 2.12 in front of the database, the inventory service and the payment provider (Testcontainers 2)'],
         ['Tests', 'JUnit 5, AssertJ and Awaitility: 15 service and policy tests, 7 chaos scenarios'],
         ['CI', 'GitHub Actions: tests and chaos as required jobs on every pull request, weekly, report in the run summary']],
  architecture='<pre><code>load driver (20 orders/s, open model)\n   ▼\ncheckout service ─► retry(circuit breaker(bulkhead(HTTP))) ─► Toxiproxy ─► fake inventory\n                 ─► retry(circuit breaker(bulkhead(HTTP))) ─► Toxiproxy ─► fake payment provider\n                 ─► HikariCP ─────────────────────────────────► Toxiproxy ─► PostgreSQL\n   ▲\nreconciler: unknown charges confirmed, or cancelled then failed\n\nafter each scenario: hypotheses + invariants across database, provider and inventory ─► HTML report</code></pre>',
  decisions=['Every failure carries whether the dependency may have done the work; that decides failed versus pending',
             'The order id is the idempotency key for stock and payment, so one retry can never reserve or charge twice',
             'The reconciler cancels a missing charge before failing the order, so a late charge is refused',
             'An open workload: requests sent on schedule on virtual threads, so a slow service cannot slow the load',
             'Hypotheses set after measuring, with the reason in the code when a first guess was wrong'],
  features=['Payment slow within and beyond its timeout, unreachable, and answers lost after the charge',
            'A bulkhead under heavier load while catalog reads stay fast',
            'An inventory service failing every third request, masked by one retry',
            'A database outage answered with 503 and Retry-After, never 500',
            'Six invariants after every scenario, and recovery time measured from the end of the fault'],
  run='<pre><code>./mvnw verify                          # everything (Docker needed)\n./mvnw verify -Dgroups=chaos           # the seven scenarios\n# report: target/chaos-report/index.html</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/chaos-resilience-testing/main/docs/images/report-overview.png',
              'Chaos report: 7 of 7 scenarios passed, 75 of 75 checks held; the circuit opening while the payment provider is slower than its timeout',
              'The HTML chaos report of a CI run.') +
          '<p>10 Dec 2026, CI on main: all seven scenarios passed. With payment answers lost after the charge, 221 charge requests made 220 charges for 220 confirmed orders. With the provider slower than its timeout, the circuit opened and refused orders got their 503 in 6 ms (p95). Recovery after the fault: 499 ms for a payment outage, 3.6 s for the database, where HikariCP backs off new connections up to 5 s.</p>',
  ci='<p>Two required jobs on every push and pull request, and weekly: the service and resilience tests, and the seven chaos scenarios. The scenario table goes into the run summary; the HTML report, the raw results and the JUnit XML are kept as artifacts, also when a scenario fails.</p>',
  limits=['The inventory service and payment provider are fakes in the test JVM, not real sandboxes',
          'Faults are injected in CI against a test copy, not in production',
          'The load is 20 to 30 orders a second, enough for the policies, not a capacity test'],
  next=['A slow database (latency) next to the cut one', 'Recovery time tracked across runs to catch a slow regression'],
 ),
 'software-supply-chain-security-testing': dict(
  repo='software-supply-chain-security-testing', workflow='ci.yml', report='docs/images/ci-gate-summary.png',
  eyebrow='Featured project 34 · Supply-chain security · Release pipeline',
  title='Software Supply-Chain Security Testing',
  summary='A release pipeline tested with the questions an auditor would ask: what is inside the image, does a vulnerable image get through, and can anyone prove where a published image was built. A small service is built twice, with fixed dependencies and with old pins that carry known HIGH advisories; the pipeline must block one, publish the other, and prove the published one is genuine.',
  purpose='<p>Application security tests attack a running service. They do not see what went into the artifact, or whether the image in the registry is the one the pipeline built. A compromised package, a tampered build or a swapped image passes a DAST scan.</p>'
          '<p>So the pipeline is the system under test. Its SBOMs are checked against the official schemas, the pinned requirements and each other. Two scanners must each find the planted advisories, and a policy file decides what blocks. On main, the image is pushed only after the gate, its provenance and SBOM are signed through Sigstore, and a separate read-only job verifies them, with five cases that must be refused.</p>'
          '<p>Verification in CI protects nothing if a cluster runs any image. So a Kubernetes cluster applies the same rules before a pod is created: it runs the release, and refuses real images that are unsigned or signed by another repository, workflow or branch, or built on a self-hosted runner.</p>'
          '<p>A signature says who built an image, not that the source gives that image. So the release build is reproducible: a fresh runner builds the same commit again and must get the digest the registry serves.</p>',
  stack=[['Service', 'Shipyard: Werkzeug and Gunicorn on python:3.13-slim pinned by digest, hash-pinned dependencies, non-root, no pip'],
         ['SBOM', 'Syft 1.57: CycloneDX 1.7 and SPDX 2.3, validated against the official JSON schemas'],
         ['Scanning', 'Trivy 0.77 on the image, Grype 0.122 on the SBOM; a TOML release policy with expiring waivers; OpenVEX 0.2.0 statements for findings that do not apply'],
         ['Provenance', 'GitHub artifact attestations (actions/attest v4, Sigstore): SLSA provenance and the SBOM, pushed to GHCR'],
         ['Reproducible build', 'BuildKit pinned by digest, timestamps fixed to the commit, no cache; the image is pushed byte for byte with skopeo'],
         ['Admission control', 'Kyverno 1.20 ImageValidatingPolicy in a kind cluster (Kubernetes 1.37): signer, runner and SBOM of every container; RBAC and a ValidatingAdmissionPolicy guard the policy itself'],
         ['Tests and CI', 'Python 3.13, pytest: 99 unit tests on recorded real output, 26 pipeline tests on the real images, 38 tests in the cluster, 2 on the rebuilt images; GitHub Actions, with the two CI jobs and the cluster job required on every pull request']],
  architecture='<pre><code>app/ ─► docker build ─► image ─┬─► Syft ─► SBOM (CycloneDX, SPDX) ─► Grype ─┐\n                               └─► Trivy (image) ─────────────────────────────┴─► gate\n\ngate passed ─► push to GHCR ─► attest provenance + SBOM ─► verify job (read-only)\n                                                             5 must verify, 5 must be refused\n                            └► rebuild job: same commit, fresh runner ─► must be the same digest\n\nkubectl create ─► Kyverno ─► signed by release.yml on main? ─► yes: runs, pinned to the verified digest\n                                                              no: refused, and the message names the signer</code></pre>',
  decisions=['Two scanners with two databases; the same advisory under a CVE and a GHSA id counts once',
             'Each SBOM goes to a scanner that reads it correctly: Trivy on Syft\'s SBOM missed 212 of 248 findings',
             'Libraries strict (HIGH with a fix blocks), base image pragmatic (CRITICAL with a fix blocks), the rest reported',
             'Waivers have an end date; an expired waiver blocks the release itself',
             'Verification checks the signer workflow, branch, runner and commit, not only the repository',
             'The images a cluster must refuse are real and differ from a release in one thing; a refusal counts only with the expected reason',
             'The admission policy matches every image, because Kyverno skips an image it does not match instead of refusing it',
             'A VEX statement is a claim, so each one is tested against the released image before the gate trusts it',
             'One script holds the build settings, so the release and its rebuild cannot drift apart',
             'A ruleset on main requires both CI jobs and the cluster job on every pull request; the release jobs run after the merge, so they scan again instead of being pull request checks'],
  features=['A deliberately vulnerable image blocked for exactly its three planted CVEs, and the fixed image passing',
            'SBOM checks: schema, NTIA minimum elements, exactly the pinned packages, CycloneDX and SPDX in agreement',
            'Image checks: non-root, no pip in either interpreter, a changed package hash stops the build',
            'Negative provenance cases: one flipped bit, another workflow, another repository, an image never built here, another commit',
            'Cluster tests for the side doors too: sidecar, init container, kubectl debug, image swap, Deployment and CronJob',
            'Both sides of a Kyverno outage: a crash refuses every pod, a clean shutdown removes the webhooks and admits everything',
            'The policy guarded too: the app team cannot switch it off, and operators whose RBAC allows it are refused; only platform admins can',
            'Two images that differ only in the runner type: the hosted build is admitted, the self-hosted one refused',
            'A byte-for-byte comparison of two builds that names each difference by layer, file and attribute',
            'Unit tests on trimmed real scanner output and a real public provenance attestation'],
  run='<pre><code>pip install -e ".[dev]" &amp;&amp; pytest           # unit tests\npython scripts/scan_images.py                 # build both images and scan (Docker)\nREPORTS_DIR=reports pytest -m pipeline        # pipeline tests on the real images\npython scripts/admission_cluster.py up        # kind cluster with Kyverno and the policy\nADMISSION_KUBECONFIG=.kube/admission pytest -m cluster</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/software-supply-chain-security-testing/main/docs/images/ci-gate-summary.png',
              'CI job summary: the vulnerable image is blocked for three CVEs in Werkzeug and gunicorn; the release image passes with base-image findings reported',
              'The vulnerability gate in a CI run.') +
          '<p>14 Dec 2026, on main: the vulnerable image was blocked by CVE-2024-34069 (Werkzeug 3.0.2), CVE-2024-1135 and CVE-2024-6827 (gunicorn 21.2.0), each found by both scanners. The release image passed, with 257 base-image findings reported and none blocking. The release job verified 10 of 10 checks as expected. One finding: Trivy reading Syft\'s SBOM found 36 vulnerabilities instead of 248, because it ignores the purl qualifier Syft uses for Debian source packages.</p>'
          '<p>17 Dec 2026: 17 of 17 cluster tests passed, locally and in CI. One finding: scaled to zero, Kyverno deletes its own webhooks, so the cluster admits everything although the policy is set to fail closed.</p>'
          '<p>18 Dec 2026, on main: both builds of one commit, the published release and its rebuild had the same digest, and all 38 cluster tests passed. The VEX file took 51 base-image findings out of the counts, and the vulnerable image was still blocked. One finding: the first two builds differed in every .pyc file, because pip writes the install time into them.</p>',
  ci='<p>Three required jobs on every push and pull request, and weekly because vulnerability databases change: lint, types and unit tests, both images through the real scanners and the gate, and the admission tests in a kind cluster. A ruleset on main requires all three before a merge and blocks force pushes, so a vulnerable dependency turns the pull request red before it reaches main. The release workflow on main pushes only after the gate passes again, attests, rebuilds the release from source, and verifies it in a separate job; it runs after the merge, so it is not a pull request check.</p>',
  limits=['SLSA Build L2: L3 would need a reusable workflow the repository cannot change',
          'Platform admins can still switch the cluster policy off, and a cluster-admin can delete its guard',
          'VEX covers whole packages, not single CVEs: findings in libraries the service may load are reported, not explained',
          'The rebuild matches on linux/amd64 with Docker and the pinned BuildKit only'],
  next=['EPSS and CISA KEV in the gate report', 'The build in a reusable workflow, towards SLSA Build L3'],
 ),
 'opentelemetry-observability-testing': dict(
  repo='opentelemetry-observability-testing', workflow='ci.yml', report='docs/images/jaeger-timeout-trace.png',
  eyebrow='Featured project 35 · Observability · OpenTelemetry',
  title='Testing Telemetry with OpenTelemetry',
  summary='Functional tests say that a feature works. This project tests whether anyone could find out why it failed: user journeys run against five instrumented services, and the pipeline fails when their traces, metrics or logs are missing, not linked, or contain personal data.',
  purpose='<p>Broken telemetry is invisible until an incident. A lost trace context or an uncounted error changes nothing for the customer, so every functional test stays green.</p>'
          '<p>So the telemetry is the thing under test. A contract lists, for each journey, the spans with their parents and status, the metrics that must grow by one, and the log records with the span they belong to. The gate compares it with what a real OpenTelemetry Collector received.</p>'
          '<p>A gate that never blocked anything proves little. Nine variants of the services have one telemetry defect each, and each must be blocked for exactly its own reason.</p>',
  stack=[['Services', 'Checkout, payments, a mailer and a carrier (Flask, Gunicorn), and shipping behind a Valkey queue; OpenTelemetry Python SDK 1.46, OTLP over HTTP'],
         ['Collection', 'OpenTelemetry Collector 0.167 writing the received OTLP data to one file'],
         ['Backends', 'Jaeger 2.23, Prometheus 3.17 and Loki 3.7, queried for the same journeys; Alertmanager 0.35 and Grafana 13.3 with the configuration from the repository'],
         ['Gate', 'Python 3.13, standard library only: OTLP reader, TOML contract, seven checks, Markdown report'],
         ['Tests and CI', 'pytest: 175 unit tests and 50 tests on the captured runs; GitHub Actions on every push and pull request, and weekly']],
  architecture='<pre><code>journeys ─► checkout ─► payments            contract (TOML)\n               │ ├─ queue ─► shipping ─► carrier   │\n               │ └─ mailer                         │\n               └─── OTLP ───────┘                  ▼\n                      ▼                          gate ─► pass, or blocked with reasons\n                  Collector ─► telemetry.jsonl ────┘\n                      └─► Jaeger, Prometheus, Loki</code></pre>',
  decisions=['The gate reads the Collector\'s output, not a backend, so replacing Jaeger or Loki changes no rule',
             'The services are stopped before the data is read: they flush on shutdown, so nothing depends on a guessed waiting time',
             'Each journey sends its own trace id, which also tests that the first service accepts the caller\'s context',
             'Every run starts with new containers, so metric totals are exact: counted twice fails like never counted',
             'No telemetry is exit code 2, not a pass, and CI accepts only code 1 from a broken variant',
             'The report names the place and kind of leaked data, never the value',
             'An alert counts as silent only after Prometheus has the data of every request and has evaluated the rules on it'],
  features=['Span checks: existence, parent, kind, status and attributes, plus traces that no journey started',
            'Log correlation: each record must carry the trace id and the id of the span it was written in',
            'Metric checks: exact totals, unit, and no undeclared attribute that would create a time series per order',
            'Sensitive data in any signal: forbidden names, card numbers and IBANs with valid check digits, phone numbers, email addresses, JWTs, bearer tokens and API keys',
            'Alert rules on real journeys: quiet in normal traffic, firing on a timeout and an outage, plus a rule that notices uncounted orders',
            'Alert delivery through Alertmanager: the right receiver, exactly once, sent again after a refusal, and a heartbeat that stops when the alert chain is broken',
            'Dashboard panels read through Grafana and compared with what really happened, including customers charged without an order',
            'Strict journeys: the busiest one also refuses spans that the contract does not name, such as a forgotten debug span',
            'A message queue: the trace must continue in the shipping service, also after a wait; a stopped service raises an alert, and its end is reported too',
            'A queue outage: an outbox keeps the paid order over a restart of the checkout, and a message that comes twice ships the order once',
            'A crash of shipping after the parcel was created: the message is confirmed only after the carrier answered, and the carrier keeps one parcel per order, so the repeat ships nothing',
            'A crash during the payment: the checkout is killed, finds the open order after the restart, asks for the result instead of charging again, and ships it once',
            'A payment that ends after the timeout: the checkout cancels it until payments confirms, and many cancellations lead to one refund, also when payments restarts in between',
            'One email per order, also after a crash: the address waits with the mailer, never in the checkout, the email waits in the same transaction as the result, a repeat sends nothing, and the address is deleted for real',
            'Failure journeys: a payment timeout, an outage, a declined card that must not count as a server error, and a rejected order'],
  run='<pre><code>pip install -e ".[dev]" -r services/requirements.txt\npytest -m "not stack"                  # unit tests\npython scripts/run_stack.py --all      # healthy and broken services (Docker)\ntelemetrycheck reports/healthy         # passes\ntelemetrycheck reports/leaked-data     # blocked, with the reasons\npython scripts/run_alerts.py           # alerts and dashboard\npytest tests/stack</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/opentelemetry-observability-testing/main/docs/images/jaeger-timeout-trace.png',
              'Jaeger trace of a payment timeout: the checkout hands the address to the mailer, its payment spans end with errors after one second while payments runs on, then the cancellation and the email to the customer follow in the same trace',
              'The payment timeout journey in Jaeger.') +
          '<p>21 Dec 2026, CI on main: the healthy services passed with 52 spans, 48 metric series and 16 log records. All nine broken variants were blocked, each for exactly the expected rules, while all five journeys still got the right HTTP status in every variant.</p>'
          '<p>The timeout journey shows why this matters. The checkout answers with an error after one second, but the payments service authorizes the card two seconds later. The customer would pay for a failed order, and only the trace connects the two. So the checkout cancels the payment, and the contract checks the refund. Only after payments has confirmed the cancellation does the customer get the email that the order costs nothing.</p>'
          '<p>The email step found its own bug: the mailer deleted the address after sending, yet a unit test still read it in the database file, because SQLite only marks deleted rows as free. Secure delete now overwrites them. A crashed order ends with one email and no address left.</p>'
          '<p>The last step closed the last gap in shipping: a crash after the parcel and before the confirmation used to ship twice. The carrier now recognises the order. Building it also showed that shipping died when the queue was down at its start; only a change in timing made that visible.</p>'
          '<p>The alert run found a quieter trap. In one variant every count is correct and the contract is met, yet the first timeout and the outage raise no alert: a counter that first appears with the value 1 shows no increase. The checkout therefore reports every outcome as 0 when it starts.</p>'
          '<p>The dashboard test then found a mistake in the project itself. The duration metric is in seconds, but its histogram used default limits made for milliseconds, so the 95th percentile showed 4.75 seconds for every mix of orders while the contract and the alerts were green. The limits are fixed, and the mistake stays as a broken variant.</p>',
  ci='<p>Two jobs on every push and pull request, and weekly: lint, types and unit tests, then the journeys against the healthy services and all broken variants, and the same journeys against the alert rules, their delivery and the dashboard. The gate reports go into the run summary; the captured telemetry is kept as an artifact.</p>',
  limits=['The services are small stand-ins written for the project',
          'Every trace is sampled; with sampling in production a single missing trace is normal',
          'The detectors know fixed forms such as card numbers, IBANs and API keys, not names, postal addresses or free text',
          'The pager and the ticket system are stand-ins, and the dashboard test checks numbers, not layout'],
  next=['None planned: the project is complete; it is kept green and up to date'],
 ),
 'cv-job-search-engine': dict(
  repo='cv-job-search-engine', workflow='ci.yml', report='docs/images/jobs.png',
  eyebrow='Featured project 36 · Web app · TypeScript',
  title='CV Job Search Engine',
  summary='A job search for anyone, in any field, that starts from a CV. The browser reads the CV into a profile, searches eight free job boards with it and ranks every posting with the reasons for its score. From there it compares jobs side by side, writes a resume and a cover letter from your own CV, keeps track of applications and prepares interviews. The CV is not uploaded.',
  purpose='<p>Job boards ask for keywords and list postings by date. A CV already says what someone is looking for: roles, skills, years, languages and where they live.</p>'
          '<p>So the CV is the search. PDF, Word or text is read in the browser into a profile the person can correct, the boards are searched with phrases from it, and plain rules score each posting. Every card says what fits, what is missing and what to know before applying, such as a posting written in German or a remote job open only to US residents.</p>'
          '<p>It is meant to be generic: about 350 skills in 21 fields, titles across fields, countries and regions worldwide, and CV headings in several languages. The three sample CVs are a software tester in India, a nurse in Denmark and a marketing manager in Germany.</p>'
          '<p><a href="https://niranjankagri.github.io/cv-job-search-engine/">Try it live</a>: the app runs on GitHub Pages; choose a sample CV or your own.</p>',
  stack=[['App', 'TypeScript 6 and Vite 8, no framework; a small DOM builder that sets text only, never HTML'],
         ['CV reading', 'pdf.js loaded only when a PDF is opened; .docx read by a small ZIP reader with the browser\'s DecompressionStream'],
         ['Job boards', 'Remotive, Jobicy, Remote OK, RemoteJobs.org, We Work Remotely, Arbeitnow (Europe and UK) and Platsbanken (Sweden), plus company career pages on Greenhouse, Ashby, Lever, Recruitee and Workable: free interfaces that allow browser calls'],
         ['Hosting', 'GitHub Pages for the page; Content Security Policy limits scripts to the site and requests to the job services. A small Node server on Render (free plan, sleeps when idle) adds boards that refuse browser calls: Himalayas, Working Nomads and career pages on Workday and SmartRecruiters. The page works without it'],
         ['Tests and CI', 'Vitest with V8 coverage, Playwright in Chromium, Firefox and WebKit with axe-core, weekly live contract tests; GitHub Actions and a deploy check of the live page']],
  architecture='<pre><code>CV file ─► readers (PDF, Word, text) ─► text ─► profile parser ─► Profile (editable)\nProfile ─► query builder ─► board and company adapters (factory) ─► cache ─► jobs\njobs ─► features per job (cached) ─► scoring rules + eligibility ─► scorer ─► ranked jobs with reasons\nCV + job ─► resume, cover letter, interview questions ─► application tracker\n           controller ─► store (observer) ─► page components</code></pre>',
  decisions=['No server needed: the CV is read in the browser, and the site costs nothing to host. The optional server passes on job searches only, to services it knows, and is no open proxy',
             'Plain rules instead of a model, so every point has a reason the person can read and a test can pin exact values',
             'Features of each posting are read once and cached, so editing the profile re-ranks several hundred jobs at once without a new search',
             'Limits for what an average hides: a beginner\'s job is capped at 39 for someone with years of experience, another profession at 29, a language the person lacks at 59',
             'Score and eligibility stay apart: the number says whether the work fits, the label whether the person can take the job. What a posting does not mention, such as visa sponsorship, is "verification required", never a yes',
             'Remote jobs closed to the person\'s country are marked "Ineligible" and hidden, and can still be shown',
             'Learning from the person\'s own choices is off at first, moves jobs in the list only, never changes a score, and says why',
             'The big job sites have no API a page may call, so the results link to their own search with the role and place filled in, instead of pretending to cover them',
             'The resume writer only rearranges what the CV says; a skill the job asks for and the CV lacks is listed, and added only when the person confirms it',
             'Board answers are read field by field from unknown JSON, so a changed API gives fewer jobs and a red weekly check, never a broken page'],
  features=['Ten pages: start, dashboard, profile, discover, saved jobs, application tracker, resume builder, cover letter, interview preparation, settings',
            'PDF, Word and text CVs, or pasted text; a profile with core and other skills, years from the date ranges, level, languages with CEFR levels and location',
            'Profile editor: chips for roles, skills, languages and excluded words; work preferences; choice of boards',
            'Scoring with weights the person can change, and an eligibility check for place, visa, relocation and language that shows the sentence of the posting',
            'Up to four jobs compared side by side; quick filters and a drawer that says how many jobs each filter hides',
            'A dashboard whose every number opens exactly the jobs it counts, and weekly and monthly reports as PDF or CSV',
            'A resume for one job, from its card or from a job description pasted on the first page: matching skills first, the closest bullets on top, an editor with five looks, undo and versions; PDF, Word, text and print',
            'Application tracker with twelve statuses, follow-up reminders, and CSV and Excel export; everything stays in the browser, with backup and restore',
            'Light and dark theme; a printed resume stays black on white',
            'Accessible: labelled controls, focus moved to each step, live status messages, axe checks of both themes in CI'],
  run='<pre><code>npm ci\nnpm run dev            # http://localhost:5173\nnpm test               # unit tests\nnpm run test:e2e       # builds, serves, runs Playwright\nnpm run test:live      # against the real job boards</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/cv-job-search-engine/main/docs/images/jobs.png',
              'Discover jobs page for the sample marketing manager in Germany: jobs per board, filters, and 67 of 1182 jobs shown; the top card scores 87 as a strong match, eligible now, with 6 of 6 required skills and buttons to save, compare and create a resume',
              'A real search with the sample marketing manager CV.') +
          '<p>24 Dec 2026, CI on main: 795 unit and integration tests and 112 Playwright tests passed, and the deployed page was checked to serve the new build. A real search with the sample marketing CV ranked 1,182 postings from the eight boards in the browser.</p>'
          '<p>Real data changed the rules: an internship ranked third for an experienced marketing manager until the level rule pushed internships down, German-language postings were "strong" matches for someone with German B1 until the language cap, and a job titled "US Remote" but filed under "Anywhere" was offered to a tester in India until places in titles counted. Version 2.2 went on from there: a job for graduates scored 97 for a tester with ten years and now 39, and testing welds no longer counts as testing software.</p>',
  ci='<p>On every push and pull request: lint, type check, unit tests with coverage thresholds, build, and Playwright on the production build with the boards answered from recorded files and a fixed clock. After a merge the site is deployed and the live page is checked. Weekly, contract tests call the real boards.</p>',
  limits=['Eight free boards with open APIs: mostly remote, German, British and Swedish jobs; LinkedIn and Indeed can only be linked to, so their jobs are not ranked',
          'Rule-based reading: an unusual CV layout needs the profile corrected by hand',
          'The resume rearranges the CV; it does not write new sentences about the person\'s work',
          'Scanned PDFs have no text layer and cannot be read'],
  next=['Add Adzuna to the server, which needs a free key and covers more countries'],
 ),
 'mobile-real-device-testing': dict(
  repo='mobile-real-device-testing', workflow='ci.yml', report='docs/images/real-device-results.png',
  eyebrow='Featured project 16 · Real devices · BrowserStack',
  title='Mobile Testing on Real Devices (BrowserStack)',
  summary='Tests on real phones in BrowserStack\'s device cloud: a mobile-first shop on Safari on a real iPhone and Chrome on a real Android phone (Selenium, BrowserStack Local tunnel), and a native iOS app on a real iPhone (Appium XCUITest). Developed for free on Chrome mobile emulation; every real-device minute planned and counted.',
  purpose='<p>Emulators and desktop browsers miss what only a phone has: the real Safari engine, the on-screen keyboard, touch, OS behaviour. '
          'This project runs the same suite on emulation and on real devices, and shows how a real-device-only failure was diagnosed with a probe instead of guesswork.</p>',
  stack=[['Web', 'Selenium 4 against PocketShop (in the repository), served by the JDK HTTP server, reached by real devices through BrowserStack Local'],
         ['Native', 'Appium Java client 11, XCUITest, BrowserStack\'s sample iOS app on App Automate'],
         ['Devices', 'iPhone 16 (iOS 18, Safari and native), Samsung Galaxy S24 (Android 14, Chrome), Chrome mobile emulation'],
         ['Tests', 'TestNG, Java 21: 13 web tests, 5 native tests'],
         ['CI', 'GitHub Actions: emulation on every push; real devices only when started by hand, so a push never spends minutes']],
  architecture='<pre><code>this machine: PocketShop :4330 ◄── BrowserStack Local tunnel ◄── real iPhone (Safari) / real Galaxy S24 (Chrome)\n                                                                  ▲\nSelenium tests ──── WebDriver ──► BrowserStack hub ──────────────┘\nAppium tests  ──── WebDriver ──► BrowserStack hub ──► real iPhone ──► sample app (XCUITest)</code></pre>',
  decisions=['Page objects for the web shop (a header component, one class per page) and screen objects for the native app; tests hold no locators',
             'Develop on Chrome mobile emulation; spend device minutes only to prove and to diagnose',
             'One device session per suite; state reset through localStorage instead of new sessions',
             'Native locators from one discovery session (element trees saved to files): no trial and error on the device',
             'A probe instead of a guess when the real Android phone failed',
             'An app in the repository reached through a tunnel: no bot checks, no shared environment'],
  features=['Phone checks: viewport meta, one column, no sideways scrolling, hamburger menu, 44 px touch targets',
            'Keyboards and autofill per field, and 16 px inputs against the iOS Safari zoom-on-focus problem',
            'Found only on the real Android phone: with the keyboard open, the automated tap landed on the page, not the button',
            'Native iOS: text on the real keyboard, a native alert, a web view, tab navigation',
            'About 9.5 Automate and 1.3 App Automate minutes used for everything, including the failed tries',
            'Design notes and 52 interview questions on real-device testing (Markdown + PDF)'],
  run='<pre><code>mvnw.cmd test                     :: web suite, Chrome mobile emulation (free)\nmvnw.cmd test -Dtarget=iphone     :: web suite, Safari on a real iPhone\nmvnw.cmd test -Dtarget=android    :: web suite, Chrome on a real Android phone\nmvnw.cmd test -Dsuite=app         :: native app, real iPhone</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/mobile-real-device-testing/main/docs/images/real-device-results.png',
              'Results of the real-device runs',
              'Real-device runs on BrowserStack, and the failure only the real Android phone showed.'),
  ci='<p>On every push: the web suite in headless Chrome mobile emulation. Real devices through "Run workflow" with a choice of iPhone web, Android web, iPhone app or all, using repository secrets.</p>',
  limits=['Two phones; a product would choose its device matrix from analytics',
          'The native part uses BrowserStack\'s sample app: the Sauce Labs demo app could not be re-signed for BrowserStack\'s devices'],
  next=['A device matrix in parallel sessions', 'Performance on a throttled network profile'],
 ),
 'quality-intelligence': dict(
  repo='automation-coverage-quality-intelligence', workflow='ci.yml', report='docs/images/gate-report-release.png',
  eyebrow='Featured project 17 · Quality engineering · Python',
  title='Automation Coverage & Quality Intelligence',
  summary='A quality engineering platform on top of existing test automation: it collects the results that pytest, Robot Framework, Selenium/TestNG, Playwright and Cypress suites already produce (JUnit XML, mochawesome, Allure) from 35 repositories, links them to requirements, analyses execution history, decides release quality gates in CI and presents everything in a live report.',
  purpose='<p>Each automation framework reports on its own run, but a release decision needs answers across all of them: which requirements are tested, which critical ones have no automated test, what failed and what it puts at risk, which tests are flaky, and whether this build meets the agreed criteria. '
          'This platform answers those questions from the results the frameworks already write. Execution history comes from collected CI result files, while the requirement catalog used by the demonstration is synthetic; the two data sources are kept distinct.</p>',
  stack=[['Language', 'Python 3.12+, one package (qualityintel) with the command qi; pydantic 2 models, mypy --strict'],
         ['Input', 'JUnit XML from pytest, Robot Framework (--xunit), Maven Surefire/TestNG and Playwright Test; Cypress mochawesome reports; Allure results folders; requirements from CSV or TOML; gates in TOML'],
         ['Storage', 'SQLite (standard library) for execution history; all SQL in one module'],
         ['Front end', 'FastAPI JSON API with OpenAPI docs; a report-style front end (overview, test results, failures and stability, trends, coverage) as the home page and the original dashboard at /classic/; plain JavaScript modules, no build step, a strict Content-Security-Policy'],
         ['Quality', '1,255 unit, integration and performance tests and 240 browser tests in Chromium, Firefox and WebKit, axe-core WCAG checks, ruff with docstring rules, mypy --strict, an architecture test for the layering rule'],
         ['CI', 'GitHub Actions on pinned Ubuntu 26.04 and Windows 2025 images: checks, a wheel asset check, tests, the browser suites, sample quality gates, a self gate and a demonstration from a clean checkout; after every deployment an HTTP and browser smoke test of the live report']],
  architecture=fig('https://raw.githubusercontent.com/niranjankagri/automation-coverage-quality-intelligence/main/docs/images/data-flow.svg', 'Data flow of the platform',
                   'Result files and the requirement catalog are read into a typed model; traceability, history and gates compute everything; the command line and the dashboard only present it.'),
  decisions=['Coverage and pass rate are separate numbers, never one blended score; a zero denominator is shown as n/a, not 0 % or 100 %',
             'A gate has three outcomes with their own exit codes: passed (0), failed (1), incomplete (3); missing, broken or empty results can never pass',
             'Business logic never imports the dashboard; a test parses every import and fails the build otherwise',
             'Flaky candidates only by written rules with evidence: the strongest one is a test that passed and failed on the same build',
             'Duration regressions need two slow runs in a row, after one noisy run in a parallel suite flagged 19 tests',
             'Real CI result files as sample data (sanitised), so ingestion is proven on what frameworks really write',
             'Cypress and Allure adapters produce the same model as JUnit XML; one CI job that writes both Allure and JUnit is compared test by test',
             'A security review by probing with hostile files: eight findings fixed (e.g. a UTF-16 XML file bypassed the entity check), each now a test'],
  features=['One public address for the report: it opens the live dashboard when its server answers, and otherwise shows a saved copy, rebuilt after every daily collection, which says that the server is down and switches off what needs it',
            'Imports 43 real result files from four producers; the counts match each file\'s own totals',
            'Requirement coverage, automation coverage and automated requirement coverage, with gaps and breakdowns by feature, criticality, test type and platform',
            'Execution history: stability classes with evidence, recurring failures, duration regressions, trends, run comparison',
            'Cypress (mochawesome JSON or HTML) and Allure results folders import into the same model: 8 real Cypress runs and 5 Allure runs, each Allure run matching the JUnit XML of the same job',
            'Collects real CI results every day from four public automation repositories (enterprise TestNG, pytest, Cypress, Robot Framework) out of their workflow artifacts: on 20 Oct 2026, 22 pipeline runs and 3,792 test results, each job count matching the producer\'s own CI log, and a cancelled run recorded as incomplete',
            'CI pipeline executions: the jobs of one run are grouped (re-run attempts, branch, commit); a gate never decides on a pipeline with a missing job. Shown on a real TaskBoard run whose Firefox job was cancelled: 114 of 114 existing results passed, the gate says incomplete',
            'Requirements imported from a CSV export (preview, row-level errors, no duplicates on re-import); test-case links are never touched',
            'A live report: overview with four separate headline figures (pass rate, automation coverage, critical gaps, release readiness), test results by repository, job and class, failures grouped by cause, trends, and coverage by product and feature; filters offer only combinations that were recorded, and every figure opens its evidence',
            'Test details open the exact execution that was clicked (repository, job, browser, run) with its history in that context, a browser comparison and the evidence; missing data is said to be missing: no results is never 100 %, a missing duration is never zero',
            'Release readiness as a scorecard: every criterion with its measured value, threshold, result and effect, each linked to its evidence; the release gate per day and the days its reasons changed',
            'Recurring failures ranked by how often they failed in the last 7 days, latest regressions per suite and branch, coverage gaps by criticality and owner, a daily digest, and issue drafts that a person submits through GitHub\'s own form (nothing is created automatically)',
            'A historical test execution dashboard: all recorded executions, daily outcomes and the slowest, most failing and most erroring tests per execution context',
            'The original dashboard with requirements, tests, runs, pipelines, stability and trends pages remains available; trend values checked against the stored records with plain SQL; filters kept in the address',
            'Quality gate reports in JSON, HTML and Markdown (GitHub job summary)',
            'Gates its own release on the project plan\'s ten acceptance criteria, using its own test results'],
  run='<pre><code>python -m venv .venv\n.venv\\Scripts\\activate\npip install -e .\npython tools/demo.py                       :: eleven documented steps, each checks its exit code\nqi dashboard --catalog samples/catalog.toml --database demo-output/quality.db</code></pre>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/automation-coverage-quality-intelligence/main/docs/images/report-overview-light.png', 'Overview of the Quality Intelligence report',
              'Static screenshot from the repository: the latest result of every suite, four headline figures, the daily trend, a browser comparison and what needs attention.')
          + fig('https://raw.githubusercontent.com/niranjankagri/automation-coverage-quality-intelligence/main/docs/images/report-failures-light.png', 'Failures and Stability section of the report',
                'Static screenshot from the repository: failures grouped by cause, unstable tests by kind, recovered tests listed apart, recurring causes.')
          + fig('https://raw.githubusercontent.com/niranjankagri/automation-coverage-quality-intelligence/main/docs/images/report-overview-phone.png', 'The report on a phone',
                'Static screenshot from the repository at 390 px width.')
          + fig('https://raw.githubusercontent.com/niranjankagri/automation-coverage-quality-intelligence/main/docs/images/dashboard-stability.png', 'Stability page of the original dashboard',
                'Static dashboard screenshot using repository result records: four flaky candidates, each with a pass and fail on the same build.')
          + fig('https://raw.githubusercontent.com/niranjankagri/automation-coverage-quality-intelligence/main/docs/images/dashboard-test-history.png', 'History of one test',
                'Static historical screenshot of a Selenium test timeout on Firefox, recorded on 13 Oct 2026.')
          + fig('https://raw.githubusercontent.com/niranjankagri/automation-coverage-quality-intelligence/main/docs/images/gate-report-release.png', 'HTML report of the release gate',
                'Static sample gate report based on the synthetic requirement catalog: two critical requirements have no automated test.')
          + fig('https://raw.githubusercontent.com/niranjankagri/automation-coverage-quality-intelligence/main/docs/images/dashboard-pipelines.png', 'Pipelines page',
                'Static historical dashboard screenshot of two actual TaskBoard CI runs; the cancelled run is marked incomplete because Firefox did not report.'),
  ci='<p>On every push: lint, format and strict type checks and a check that the built package contains every front-end file; unit and integration tests on Python 3.12 and 3.13; the browser suites in Chromium, Firefox and WebKit (including a 390 px phone width and axe-core accessibility checks); the sample gates, each asserting its exit code; a self gate on the plan\'s acceptance criteria; and the documented demonstration from a clean checkout. After every deployment, a smoke test waits for the new commit on the live site and checks the report over HTTP and in Chromium.</p>',
  limits=['Three input formats (JUnit XML, mochawesome, Allure results); mochawesome records no browser, build or retries, so those are given on the command line',
          'Tests are identified by name: renaming a test starts a new history',
          'The dashboard login is one shared account (basic authentication): for a team, put TLS or the organisation\'s login proxy in front',
          'The requirement catalog in the demonstration is synthetic; the test results are real'],
  next=['A versioned release of the report UI', 'Direct requirement sync with a test-management tool', 'Failure clustering across repositories'],
 ),
 'rest-api': dict(
  repo='api-automation', workflow='tests.yml', report='docs/images/html-report.png',
  eyebrow='More projects · Java · API',
  title='REST API Automation Framework',
  summary='A layered REST API test framework with Java 17, REST Assured and TestNG against the public JSONPlaceholder API, with a custom self-contained HTML report.',
  purpose='<p>Shows how an API framework separates the test scenario from HTTP details: tests speak in business terms, one manager per API resource '
          'handles requests, and builders do the low-level work.</p>',
  stack=[['Language / build', 'Java 17, Maven'], ['HTTP', 'REST Assured'], ['Test runner', 'TestNG (soft assertions)'],
         ['JSON mapping', 'Jackson'], ['Logging', 'Log4j2'], ['CI', 'GitHub Actions (CircleCI configuration also included)']],
  architecture='<pre><code>tests (CommentTest)          scenario in business terms, no HTTP code\n      │\nmanager (UserManager, PostManager, CommentManager)\n      │   base Manager: send request, log + assert status, map JSON\nbuilder (RequestBuilder, ResponseBuilder)\n      │\nREST Assured + Jackson ──▶ JSONPlaceholder API</code></pre>',
  decisions=['One manager per API resource and no global state', 'Responses mapped to POJOs instead of JSON paths in tests',
             'Soft assertions so one run reports every bad value, not just the first', 'Test data in a properties file, overridable with -D'],
  features=['End-to-end scenario: find a user by username, fetch all their posts, fetch all comments on those posts, validate every comment\'s e-mail format',
            'Custom self-contained HTML report written by a TestNG listener'],
  run='<pre><code>mvn clean test\nmvn clean test -Dusername=Bret      # other test data</code></pre><p>Requirements: JDK 17+, Maven 3.6+, internet access (the tests call the live API).</p>',
  results=fig('https://raw.githubusercontent.com/niranjankagri/api-automation/main/docs/images/html-report.png',
              'Custom HTML report of the API framework', 'The custom HTML report.'),
  ci='<p>GitHub Actions runs <code>mvn clean test</code> on every push. A CircleCI configuration is included but not connected.</p>',
  limits=['One test scenario: the project shows the framework structure rather than broad API coverage',
          'Depends on a public API that returns fixed demo data (writes are not persisted)'],
  next=['Negative tests (404, invalid payloads) and JSON schema validation', 'Data-driven tests across several users',
        'See the Enterprise framework for broad API coverage (57 API tests with schema validation)'],
 ),
}

ARCHITECTURE_COMPONENTS = {
    'enterprise-test-automation-framework': [
        {'name': 'Test suites', 'purpose': 'Business-level assertions are grouped by API, UI, database, integration, end-to-end and platform behavior.', 'technology': 'Java 17, TestNG', 'inputs': 'Test data and the configured application environment.', 'outputs': 'Assertions, named Allure steps and test results.', 'path': 'automation/src/test/java/com/enterprise/automation/tests'},
        {'name': 'Pages, services and queries', 'purpose': 'Keep selectors, API resources and SQL out of test methods.', 'technology': 'Java page objects, API services and JDBC query classes.', 'inputs': 'Actions and data requests from the test layer.', 'outputs': 'UI actions, HTTP responses and database rows.', 'path': 'automation/src/main/java/com/enterprise/automation'},
        {'name': 'Driver and configuration', 'purpose': 'Provide the configured local or remote browser and environment-specific settings.', 'technology': 'Selenium WebDriver, immutable configuration and Selenium Grid.', 'inputs': 'Browser, environment, execution mode and parallelism settings.', 'outputs': 'A browser session per test thread and resolved configuration.', 'path': 'automation/src/main/java/com/enterprise/automation/driver'},
        {'name': 'Application under test', 'purpose': 'Expose the same shop records through the user interface, REST API and database.', 'technology': 'The ShopEase demo application and H2 database.', 'inputs': 'Browser requests, API calls and test data.', 'outputs': 'UI state, API responses and persisted demo records.', 'path': 'demo-app/src/main/java/com/enterprise/demoapp'},
        {'name': 'Execution evidence', 'purpose': 'Attach failure diagnostics and per-test context to the run report.', 'technology': 'TestNG listeners, Logback and Allure.', 'inputs': 'Test steps, responses, rows, screenshots, logs and run metadata.', 'outputs': 'Dated test reports and failure diagnostics.', 'path': 'automation/src/main/java/com/enterprise/automation/reporting'},
    ],
    'automation-coverage-quality-intelligence': [
        {'name': 'Result ingestion', 'purpose': 'Read existing JUnit XML, mochawesome and Allure files into the common typed model.', 'technology': 'Python adapters under qualityintel.ingest.', 'inputs': 'Test result files from producers and CI artifacts.', 'outputs': 'Validated test results and import errors.', 'path': 'src/qualityintel/ingest'},
        {'name': 'Typed models', 'purpose': 'Keep requirements, test cases, mappings and results explicit and validated.', 'technology': 'Python dataclasses and Pydantic models.', 'inputs': 'Catalogs and normalized test results.', 'outputs': 'Typed records for downstream calculations.', 'path': 'src/qualityintel/models'},
        {'name': 'Traceability', 'purpose': 'Match test results to test cases and requirements, then compute coverage and gaps.', 'technology': 'Python matching and coverage services.', 'inputs': 'Typed result records, mappings and the requirement catalog.', 'outputs': 'Coverage measures, gaps, execution status and pipeline summaries.', 'path': 'src/qualityintel/traceability'},
        {'name': 'History and analysis', 'purpose': 'Store run history and calculate trends, stability classes and duration changes.', 'technology': 'SQLite and Python history services.', 'inputs': 'Validated result and collection records.', 'outputs': 'Persisted history and evidence-backed analyses.', 'path': 'src/qualityintel/history'},
        {'name': 'Release gates', 'purpose': 'Evaluate configured release criteria and keep failed and incomplete outcomes distinct.', 'technology': 'Python gate evaluator and TOML configuration.', 'inputs': 'Computed metrics, results and configured thresholds.', 'outputs': 'Passed, failed or incomplete decisions with reports.', 'path': 'src/qualityintel/gates'},
        {'name': 'CLI, API and report', 'purpose': 'Present the core calculations without owning their business rules.', 'technology': 'Python CLI, FastAPI, a report-style front end (home page) and the original dashboard (/classic/) in plain HTML, CSS and JavaScript.', 'inputs': 'Catalogs, stored history and core service outputs.', 'outputs': 'Command results, report and dashboard pages and read-only API responses.', 'path': 'src/qualityintel/dashboard'},
    ],
    'playwright-typescript-framework': [
        {'name': 'Test specifications', 'purpose': 'Separate browser journeys from direct API checks, with explicit network scenarios for empty and failed responses and screenshot-baseline visual checks.', 'technology': 'Playwright Test, strict TypeScript, API, UI and visual projects.', 'inputs': 'The public Toolshop UI and REST API, plus typed test data.', 'outputs': 'UI, API, network and visual assertions with test-level reporting.', 'path': 'tests', 'source_url': 'https://github.com/niranjankagri/playwright-typescript-framework/tree/main/tests'},
        {'name': 'Fixtures and owned test data', 'purpose': 'Compose only the requested page objects or API clients; create one customer per worker and inject a fresh API-issued token before a logged-in page loads.', 'technology': 'Lazy Playwright fixtures, API authentication and TypeScript data builders.', 'inputs': 'Environment configuration, worker identity and the requested logged-in option.', 'outputs': 'Isolated API clients, page objects and worker-owned test user.', 'path': 'src/fixtures/test.ts · src/data', 'source_url': 'https://github.com/niranjankagri/playwright-typescript-framework/blob/main/src/fixtures/test.ts'},
        {'name': 'UI page objects and steps', 'purpose': 'Keep selectors and user actions inside page objects, share header behavior as a component, and label actions in reports with the step decorator.', 'technology': 'Playwright locators, page objects, HeaderComponent and @step.', 'inputs': 'A browser page and user-level actions such as searching or checking out.', 'outputs': 'Reusable page actions, state checks and readable trace/report steps.', 'path': 'src/pages · src/components · src/utils/step.ts', 'source_url': 'https://github.com/niranjankagri/playwright-typescript-framework/tree/main/src'},
        {'name': 'Typed API clients and contracts', 'purpose': 'Keep authentication, product and cart requests behind service objects, then validate responses with zod schemas that also define TypeScript types.', 'technology': 'Playwright APIRequestContext, service objects and zod 4.', 'inputs': 'HTTP requests and JSON responses from the Toolshop API.', 'outputs': 'Validated response data and typed API operations for setup and assertions.', 'path': 'src/api', 'source_url': 'https://github.com/niranjankagri/playwright-typescript-framework/tree/main/src/api'},
        {'name': 'Browser matrix and report pipeline', 'purpose': 'Run static checks before sharded API, Chromium, Firefox, WebKit and visual jobs, then merge their blob reports into one HTML artifact.', 'technology': 'playwright.config.ts and GitHub Actions.', 'inputs': 'The test suite, selected project and CI run context.', 'outputs': 'Per-project test results and one merged Playwright HTML report.', 'path': 'playwright.config.ts · .github/workflows/ci.yml', 'source_url': 'https://github.com/niranjankagri/playwright-typescript-framework/blob/main/.github/workflows/ci.yml'},
    ],
}

STORIES = {
    'enterprise-test-automation-framework': {
        'problem': 'The demo shop exposes the same business data through UI, API and database paths; tests need to verify those paths without putting Selenium, HTTP or SQL details in every test.',
        'decision': 'Keep business assertions in TestNG suites, move selectors and technical access into lower layers, give each test its own data, and retry transient infrastructure failures only.',
        'limitation': 'The measured run is against the repository demo application. It does not establish production customer impact.',
    },
    'playwright-typescript-framework': {
        'problem': 'The public demo shop is shared and mutable: other users changed published account and catalogue data, and suite-created orders consumed product stock.',
        'decision': 'Give each worker its own API-registered customer, read catalogue counts and in-stock products at runtime, create carts per API test, and use a fresh API login for each authenticated UI test.',
        'limitation': 'These practices reduce assumptions about shared data; they cannot control demo-site availability or eliminate changes by other users. This evidence is from a public demo, not a production deployment.',
    },
    'k6-performance-testing': {
        'problem': 'The stress test found checkout queuing beyond about 90 orders per second, with p95 response time above 3 seconds.',
        'decision': 'Add load shedding and rerun the same stress-test profile so the comparison uses the same workload definition.',
        'limitation': 'The result applies to the demo shop and linked test profile; it is not a capacity guarantee for another deployment.',
        'before': 'Past about 90 orders/s, checkout queued without bound and p95 exceeded 3 seconds.',
        'after': 'After load shedding, the same test stayed under 650 ms.',
    },
}


def architecture_explorer(project):
    """Render a selectable desktop architecture map and a native mobile accordion."""
    components = ARCHITECTURE_COMPONENTS.get(project['id'])
    if not components:
        return ''
    items = []
    tabs = []
    for index, component in enumerate(components):
        component_id = f"architecture-{project['page']}-{index + 1}"
        tab_id = component_id + '-tab'
        panel_id = f'architecture-{project["page"]}-1-panel'
        source = component.get('source_url') or f"https://github.com/niranjankagri/{project['repo']}/tree/main/{component['path']}"
        panel = (f'<p class="architecture-purpose">{e(component["purpose"])}</p>'
                 f'<dl><dt>Technology</dt><dd>{e(component["technology"])}</dd>'
                 f'<dt>Inputs</dt><dd>{e(component["inputs"])}</dd>'
                 f'<dt>Outputs</dt><dd>{e(component["outputs"])}</dd></dl>'
                 f'<div class="architecture-source"><a href="{e(source, quote=True)}" target="_blank" rel="noopener">View source</a>'
                 f'<code>{e(component["path"])}</code></div>')
        tabs.append(f'<button id="{tab_id}" type="button" role="tab" aria-selected="{"true" if index == 0 else "false"}" '
                    f'aria-controls="{panel_id}" tabindex="{0 if index == 0 else -1}" data-architecture-tab="{index}">'
                    f'{e(component["name"])}</button>')
        items.append(f'<details class="architecture-component" data-architecture-item name="architecture-{project["page"]}" id="{component_id}">'
                     f'<summary>{e(component["name"])}</summary><div>{panel}</div></details>')
    return ('<section class="architecture-explorer" aria-labelledby="architecture-explorer-title">'
            '<h3 id="architecture-explorer-title">Explore the architecture</h3>'
            '<p>Select a component to see its purpose, technology, inputs, outputs and implementation path.</p>'
            '<div class="architecture-interactive" data-architecture-explorer>'
            '<div class="architecture-component-tabs" role="tablist" aria-label="Architecture components">' + ''.join(tabs) + '</div>'
            f'<section class="architecture-detail" id="architecture-{project["page"]}-1-panel" role="tabpanel" '
            f'aria-labelledby="architecture-{project["page"]}-1-tab" tabindex="0" data-architecture-panel>{self_panel(components[0], project)}</section>'
            '</div><div class="architecture-fallback"><h4>Architecture components</h4><div class="architecture-components">'
            + ''.join(items) + '</div></div></section>')


def self_panel(component, project):
    """Render the initial static panel; JavaScript updates it from the same records."""
    source = component.get('source_url') or f"https://github.com/niranjankagri/{project['repo']}/tree/main/{component['path']}"
    return (f'<p class="architecture-purpose">{e(component["purpose"])}</p>'
            f'<dl><dt>Technology</dt><dd>{e(component["technology"])}</dd>'
            f'<dt>Inputs</dt><dd>{e(component["inputs"])}</dd><dt>Outputs</dt><dd>{e(component["outputs"])}</dd></dl>'
            f'<div class="architecture-source"><a href="{e(source, quote=True)}" target="_blank" rel="noopener">View source</a>'
            f'<code>{e(component["path"])}</code></div>')


def engineering_story(project):
    """Present documented problem, decision and result without adding inferred impact."""
    story = FLAGSHIP_STORIES.get(project['id']) or STORIES.get(project['id'])
    if not story:
        return ''
    evidence = f'<p class="story-evidence">Evidence checked {e(project["evidence_date"])} | <a href="{e(project["evidence_url"], quote=True)}" target="_blank" rel="noopener">{e(project["evidence_label"])}</a></p>'
    cards = [('<h3>Problem</h3>' + f'<p>{e(story["problem"])}</p>'),
             ('<h3>Decision</h3>' + f'<p>{e(story["decision"])}</p>')]
    if 'before' in story:
        cards.append('<h3>Comparable run - before</h3>' + f'<p>{e(story["before"])}</p>')
        cards.append('<h3>Comparable run - after</h3>' + f'<p>{e(story["after"])}</p>')
    else:
        cards.append('<h3>Observed result</h3>' + f'<p>{e(project["result"])}</p>')
    return '<div class="engineering-story"><div class="story-grid">' + ''.join('<article>' + card + '</article>' for card in cards) + '</div>' + evidence + '<p class="scope-note"><b>Scope:</b> ' + e(story['limitation']) + '</p></div>'



def evidence_explorer(project, legacy):
    """Build evidence panels while distinguishing static images from dated run records."""
    panels = []
    if project['id'] in ARCHITECTURE_COMPONENTS:
        path = 'docs/architecture.md' if project['id'] == 'enterprise-test-automation-framework' else 'docs/architecture.md'
        architecture_url = f"https://github.com/niranjankagri/{project['repo']}/blob/main/{path}"
        content = ('<p>The interactive architecture map above lists components and their source paths. '
                   f'<a href="{e(architecture_url, quote=True)}" target="_blank" rel="noopener">Open the repository architecture guide</a>.</p>')
        panels.append(('architecture', 'Architecture', content))
    report_markup = legacy.get('results') if legacy else ''
    if not report_markup:
        report_url = f"https://raw.githubusercontent.com/niranjankagri/{project['repo']}/main/{project.get('report', 'README.md')}"
        report_markup = fig(report_url, project['alt'], 'Static report image linked from the project record; its capture date is not recorded here.')
    report_note = f'<p class="capture-note">Static material from the public repository. The linked verification record was checked {e(project["evidence_date"])}; that date is not a screenshot capture date.</p>'
    panels.append(('report', 'Test report', report_markup + report_note))
    if project['id'] == 'enterprise-test-automation-framework':
        url = 'https://raw.githubusercontent.com/niranjankagri/enterprise-test-automation-framework/main/docs/images/report-failed-test.png'
        failure = fig(url, 'Allure report showing a deliberately failing demo check', 'A static report example; it demonstrates how an individual failure is represented, not the latest nightly outcome.', 'Test report screenshot')
        panels.append(('failure', 'Failure example', failure))
    elif project['id'] == 'automation-coverage-quality-intelligence':
        url = 'https://raw.githubusercontent.com/niranjankagri/automation-coverage-quality-intelligence/main/docs/images/dashboard-test-history.png'
        failure = fig(url, 'Historical dashboard test record showing a Selenium timeout on Firefox', 'A historical failure example recorded on 13 Oct 2026; it is not the current live dashboard state.', 'Dashboard screenshot')
        panels.append(('failure', 'Failure example', failure))
    if project['workflow_url']:
        ci_content = (f'<div class="evidence-box"><p><b>Dated workflow record</b></p>'
                      f'<p>Evidence checked {e(project["evidence_date"])}. '
                      f'<a href="{e(project["evidence_url"], quote=True)}" target="_blank" rel="noopener">Open {e(project["evidence_label"])}</a></p></div>')
    else:
        ci_content = (f'<div class="evidence-box"><p><b>Manual or repository evidence</b></p>'
                      f'<p>Evidence checked {e(project["evidence_date"])}. <a href="{e(project["evidence_url"], quote=True)}" target="_blank" rel="noopener">Open {e(project["evidence_label"])}</a></p>'
                      '</div>')
    panels.append(('ci', 'CI evidence' if project['workflow_url'] else 'Execution evidence', ci_content))
    buttons = ''.join(f'<button type="button" role="tab" id="evidence-tab-{project["page"]}-{key}" aria-controls="evidence-panel-{project["page"]}-{key}" aria-selected="{"true" if index == 0 else "false"}" tabindex="{"0" if index == 0 else "-1"}" hidden>{e(label)}</button>' for index, (key, label, _) in enumerate(panels))
    bodies = ''.join(f'<div class="evidence-panel" role="tabpanel" id="evidence-panel-{project["page"]}-{key}" aria-labelledby="evidence-tab-{project["page"]}-{key}" tabindex="0">{content}</div>' for key, _, content in panels)
    return ('<div class="evidence-explorer" data-evidence-tabs>'
            '<p>Static screenshots are labelled as images; dated workflow links identify the execution evidence and its check date.</p>'
            f'<div class="evidence-tablist" role="tablist" aria-label="Project evidence">{buttons}</div>{bodies}</div>')


def render_case_study(project, legacy=None):
    # Render one generated case study from shared project facts and verified notes.
    legacy = legacy or {}
    title = project['title']
    summary = project['description']
    repo = project['source_url']
    canonical = 'https://niranjankagri.github.io/projects/' + project['page'] + '.html'
    image_url = 'https://niranjankagri.github.io/img/social/' + project['page'] + '.jpg'
    category = ', '.join(project['category'])
    tech = ', '.join(project['technologies'])

    stack_content = table(legacy['stack'], ['Area', 'Tools']) if legacy.get('stack') else f'<p>{e(tech)}</p>'
    architecture = legacy.get('architecture') or (
        f'<p>{e(project["text"])}. '
        f'<a href="{e(project["readme_url"], quote=True)}" target="_blank" rel="noopener">Review the README and architecture notes</a>.</p>')
    architecture += architecture_explorer(project)
    if legacy.get('decisions'):
        decisions = ul(legacy['decisions'])
    else:
        decisions = f'<p>{e(project["comparison_approach"])}</p>'
    run = legacy.get('run') or (
        f'<p>The repository README lists prerequisites and exact execution commands. '
        f'<a href="{e(project["readme_url"], quote=True)}" target="_blank" rel="noopener">Open local setup and execution instructions</a>.</p>')
    limitations_list = list(legacy.get('limits', []))
    if project['comparison_limits'] not in limitations_list:
        limitations_list.append(project['comparison_limits'])
    unique_limitations = []
    seen_limitations = set()
    for limitation in limitations_list:
        normalized = ' '.join(limitation.split()).casefold().rstrip('.;:')
        if normalized and normalized not in seen_limitations:
            unique_limitations.append(limitation)
            seen_limitations.add(normalized)
    limitations_list = unique_limitations
    limitations = ul([e(item) for item in limitations_list])
    extra = legacy.get('extra', [])
    case_specific = ''
    result_notes = ''
    if project['id'] == 'appium-framework':
        case_specific = '<p>Three real defects in the demo application are retained as regression checks in the project.</p>'
    elif project['id'] == 'automation-coverage-quality-intelligence':
        case_specific = '<p>Two critical requirements without automation are shown in the synthetic demonstration catalog. This is a sample gate outcome, not a finding about a live product.</p>'
        result_notes = ('<p>Execution data is collected periodically from CI artifacts; the portfolio makes no streaming claim. '
            'The requirement catalog is synthetic, while the collected CI result files are real. Static dashboard images are identified in the Evidence explorer.</p>'
            f'<p><a href="{e(project["live_demo"], quote=True)}" target="_blank" rel="noopener">Open the live Quality Intelligence report</a>. '
            'While its free server is down, the same address shows a saved copy of the report, updated every day.</p>')
    elif project['id'] in ('ai-assisted-test-automation', 'llm-feature-testing'):
        case_specific = '<p>CI replay cases include planted rule violations, data leaks and incorrect facts to exercise failure detection.</p>'
    elif project['id'] == 'cypress-typescript-framework':
        case_specific = '<p>The static API and UI report is a passing demo-app run; it is not a production defect count. Other failure examples and component checks are documented in the source repository.</p>'
        result_notes = ('<p>The report image shows one API and UI run with 64 passing test executions. The repository has 81 Cypress test cases '
            '(31 API, 33 UI and 17 component), plus 15 Node unit tests. Component and Node results are separate.</p>')

    live = (f'<a class="btn primary" href="{e(project["live_demo"], quote=True)}" target="_blank" rel="noopener">Open live report</a>'
            if project['live_demo'] else '')
    workflow_section = ''
    if project['workflow_url']:
        workflow_definition = f'https://github.com/niranjankagri/{project["repo"]}/blob/main/.github/workflows/{project["workflow_file"]}'
        workflow_section = (f'<p><a href="{e(workflow_definition, quote=True)}" target="_blank" rel="noopener">'
            'View workflow definition</a>.</p>')
    else:
        workflow_section = '<p>Manual execution instructions are linked in the setup section.</p>'
    if project['id'] == 'automation-coverage-quality-intelligence':
        workflow_section = ('<p>Scheduled collection reads existing workflow artifacts. The visitor page does not poll repository APIs; '
            'the Render service is periodically refreshed and retains its last collected snapshot. After each collection a static copy of the report is published on GitHub Pages, so it stays readable while the free server is suspended. Each deployment is smoke-tested over HTTP and in a browser.</p>')

    scope_items = legacy.get('features')
    if scope_items:
        scope_content = '<p>Project-specific checks and execution details documented in the repository:</p>' + ul(scope_items)
    else:
        scope_content = (f'<p>{e(project["comparison_layers"])}</p>'
                         f'<p><b>Browsers, devices or execution target:</b> {e(project["comparison_targets"])}</p>'
                         f'<p>{e(project["text"])}</p>')
    scope_content = ('<span id="contribution" class="legacy-anchor" aria-hidden="true"></span>'
                     '<span id="features" class="legacy-anchor" aria-hidden="true"></span>' + scope_content)

    sections = [
        ('purpose', 'Problem and purpose', legacy.get('purpose') or f'<p>{e(project["short_purpose"])}</p>'),
        ('architecture', 'Architecture', architecture),
        ('stack', 'Technology and tools', stack_content),
        *extra,
        ('decisions', 'Engineering decisions and approach', decisions),
    ]
    story = engineering_story(project)
    if story:
        sections.append(('story', 'Problem, decision and result', story))
    sections.extend([
        ('scope', 'Test scope and execution approach', scope_content),
        ('results', 'Results with dated evidence', f'<div class="evidence-box"><p><b>{e(project["result_kind"])}</b></p><p>{e(project["evidence_label"])}</p><p>{e(project["result"])}</p><p>Evidence checked: <time datetime="{e(project["evidence_date"], quote=True)}">{readable_date(project["evidence_date"])}</time> | <a href="{e(project["evidence_url"], quote=True)}" target="_blank" rel="noopener">Open dated evidence</a></p></div>{result_notes}'),
        ('evidence', 'Evidence explorer', evidence_explorer(project, legacy)),
    ])
    if case_specific:
        sections.append(('defects', 'Representative failure evidence', case_specific))
    sections.extend([
        ('run', 'Local setup and execution', run),
        ('workflow', 'Workflow and reports', '<span id="ci"></span>' + workflow_section),
        ('limitations', 'Known limitations', limitations),
    ])
    if not case_specific:
        evidence_index = next(index for index, section in enumerate(sections) if section[0] == 'evidence')
        section_id, heading, content = sections[evidence_index]
        sections[evidence_index] = (section_id, heading,
                                    '<span id="defects" class="legacy-anchor" aria-hidden="true"></span>' + content)
    body = ''.join(f'<section aria-labelledby="{section_id}"><h2 id="{section_id}">{heading}</h2>{content}</section>' for section_id, heading, content in sections)
    toc = ''.join(f'<li><a href="#{section_id}">{heading}</a></li>' for section_id, heading, _ in sections)
    tags = ''.join(f'<li><a class="tag tag-link" href="../projects.html?skill={quote(tag, safe="")}">{e(tag)}</a></li>' for tag in project['technologies'])

    source_link = f'<a class="btn" href="{e(repo, quote=True)}" target="_blank" rel="noopener">Source code</a>'
    links = live + source_link
    links += f'<a class="btn" href="{e(project["readme_url"], quote=True)}" target="_blank" rel="noopener">Setup and README</a>'
    report_label = 'View ' + project['report_label']
    links += f'<a class="btn" href="{e(project["report_url"], quote=True)}" target="_blank" rel="noopener">{e(report_label)}</a>'

    index = PROJECTS.index(project)
    neighbors = []
    if index > 0:
        previous = PROJECTS[index - 1]
        neighbors.append(f'<a class="neighbor previous" href="{previous["page"]}.html"><span>Previous project</span><b>{e(previous["title"])}</b></a>')
    if index < len(PROJECTS) - 1:
        following = PROJECTS[index + 1]
        neighbors.append(f'<a class="neighbor next" href="{following["page"]}.html"><span>Next project</span><b>{e(following["title"])}</b></a>')
    related_scores = []
    project_categories = set(project['category'])
    project_tech = set(tag.casefold() for tag in project['technologies'])
    for candidate in PROJECTS:
        if candidate['id'] == project['id']:
            continue
        score = len(project_categories & set(candidate['category'])) + len(project_tech & set(tag.casefold() for tag in candidate['technologies']))
        if score:
            related_scores.append((score, candidate))
    related = sorted(related_scores, key=lambda item: (-item[0], PROJECTS.index(item[1])))[:3]
    related_markup = ''.join(f'<li><a href="{item["page"]}.html">{e(item["title"])}</a><p>{e(item["short_purpose"])}</p></li>' for _, item in related)
    adjacent = '<nav class="case-neighbors" aria-label="Adjacent projects">' + ''.join(neighbors) + '</nav>' if neighbors else ''
    related_section = ('<section class="related-projects" aria-labelledby="related-title"><h2 id="related-title">Related projects</h2>'
                       '<p>Related by shared categories or technology tags.</p><ul>' + related_markup + '</ul></section>')

    report_kpis = ''
    report_tabs = ''
    main_class = 'wrap page case'
    if project['id'] == 'automation-coverage-quality-intelligence':
        # The live report's headline figures as a dated snapshot, in the report's own tile layout
        snap = QI_REPORT_SNAPSHOT
        tiles = ''.join(
            f'<li><a class="report-kpi report-kpi-{tone}" href="{e(project["live_demo"] + "/" + route, quote=True)}" target="_blank" rel="noopener">'
            f'<span class="report-kpi-label">{e(label)}</span><strong class="report-kpi-value">{e(value)}</strong>'
            f'<span class="report-kpi-note">{e(note)}</span></a></li>'
            for tone, label, value, note, route in snap['tiles'])
        report_kpis = (f'<section class="report-kpis" aria-labelledby="report-kpis-title">'
                       f'<div class="report-kpis-head"><h2 id="report-kpis-title">Live report at a glance</h2>'
                       f'<p>Snapshot of {snap["results"]:,} latest results from {snap["repositories"]} repositories, read from the live report on '
                       f'<time datetime="{snap["date"]}">{readable_date(snap["date"])}</time>; each figure opens its evidence there.</p></div>'
                       f'<ul class="report-kpi-grid">{tiles}</ul></section>')
        report_tabs = ('<nav class="report-tabs" aria-label="Sections of this case study">'
                       + ''.join(f'<a href="#{section_id}">{e(short)}</a>' for section_id, short in (
                           ('purpose', 'Purpose'), ('architecture', 'Architecture'), ('decisions', 'Decisions'),
                           ('scope', 'Scope'), ('results', 'Results'), ('evidence', 'Evidence'),
                           ('run', 'Setup'), ('limitations', 'Limitations')) if f'id="{section_id}"' in body)
                       + '</nav>')
        main_class += ' case-report'
    document = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} | Project case study | Niranjan Kumar Agri</title><meta name="description" content="{e(summary)}">
<link rel="canonical" href="{canonical}"><meta property="og:title" content="{e(title)} | Niranjan Kumar Agri"><meta property="og:description" content="{e(summary)}"><meta property="og:type" content="article"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{image_url}"><meta name="twitter:card" content="summary_large_image">
{stylesheet('../')}<script>try{{var t=localStorage.getItem('na-theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script></head>
<body>
{header('../', 'case')}
<main id="main" class="{main_class}">
<nav class="crumbs" aria-label="Breadcrumb"><a href="../">Home</a> / <a href="../projects.html">Projects</a> / <span aria-current="page">{e(title)}</span></nav>
<header class="case-hero"><p class="eyebrow">{e(project['project_kind'])} | {e(category)}</p><h1>{e(title)}</h1><p class="lead">{e(summary)}</p>
<ul class="tags" aria-label="Technologies">{tags}</ul><div class="case-links">{links}</div></header>
{report_kpis}{report_tabs}<div class="case-summary"><p class="fact">{e(project['result'])}</p><div class="case-summary-foot"><p class="evidence">Evidence checked {readable_date(project['evidence_date'])} | <a href="{e(project['evidence_url'], quote=True)}" target="_blank" rel="noopener">{e(project['evidence_label'])}</a></p>{ci_status(project)}</div></div>
<div class="case-layout"><details class="toc" id="case-toc" open><summary class="toc-title">On this page</summary><ol>{toc}</ol></details>
<div class="case-body">{body}{related_section}{adjacent}<p class="crumbs back"><a data-project-return href="../projects.html">Back to Projects</a></p></div></div>
</main>
{footer('../')}
{script_asset('theme.js', '../')}</body></html>'''
    # Code diagrams can overflow their visible box on narrow screens. Make the
    # scrollable region keyboard reachable for users who navigate without a mouse.
    document = re.sub(r'<pre(?![^>]*\btabindex=)', '<pre tabindex="0"', document)
    seen_legacy_images = set()

    def preserve_image_anchor(match):
        anchor = match.group(1)
        alias = ''
        if anchor not in seen_legacy_images:
            seen_legacy_images.add(anchor)
            alias = f'<span id="{anchor}" class="legacy-anchor" aria-hidden="true"></span>'
        return '<figure>' + alias

    return re.sub(r'<figure data-legacy-anchor="(image-[a-f0-9]+)">', preserve_image_anchor, document)


os.makedirs(OUT, exist_ok=True)
for project in PROJECTS:
    legacy = PAGES.get(project['page'])
    content = render_case_study(project, legacy)
    with open(os.path.join(OUT, project['page'] + '.html'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(content)
    print('written', project['page'])
