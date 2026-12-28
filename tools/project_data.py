# Canonical project records shared by the home page, project explorer, and case studies.
from datetime import date

FEATURED = [
 dict(n=1, badge='Flagship', title='Enterprise Test Automation Framework', repo='enterprise-test-automation-framework', wf='nightly.yml',
      wfname='Nightly regression', img='enterprise', alt='Allure report of the Enterprise framework: pass rate, suites and environment',
      page='enterprise', report='docs/images/report-overview.png', arch=True,
      fact='As of 12 Oct 2026: 169 TestNG executions across 124 test methods passed in the scheduled nightly run (API 57, UI 48, database 13, integration 9, end-to-end 2, framework unit 40).',
      text='UI, API and database checks of one demo shop kept in the repository; parallel execution, infrastructure-only retries, Allure evidence, Docker + Selenium Grid, nightly CI on Chrome, Firefox and Edge.',
      tags=['Java 17', 'Selenium 4', 'REST Assured', 'JDBC', 'Allure', 'Docker']),
 dict(n=2, badge='Web + API', title='Playwright + TypeScript Framework', repo='playwright-typescript-framework', wf='ci.yml', wfname='CI',
      img='playwright-ts', alt='Playwright HTML report listing API tests with their tags', page='playwright-typescript', report='docs/images/report-overview.png',
      fact='51 unique tests; 99 test executions per full run: 23 API tests once, 24 UI tests on each of Chromium, Firefox and WebKit, and 4 visual regression tests.',
      text='Page objects with a header component, typed API clients with zod contracts, login through the API, network mocking, visual regression with screenshot baselines; CI runs lint and type checks first, then sharded parallel jobs.',
      tags=['Playwright Test', 'TypeScript', 'zod', 'ESLint', 'GitHub Actions']),
 dict(n=3, badge='Web + API', title='Playwright for Java Framework', repo='playwright-framework', wf='tests.yml', wfname='Tests',
      img='playwright-java', alt='Playwright for Java HTML report with summary and test groups', page='playwright-java', report='docs/images/html-report.png',
      fact='57 UI, API and network tests, run in CI on Chromium, Firefox and WebKit (one job per browser engine).',
      text='Annotation-based page factory, a browser per thread and a context per test, API tests with their own data clean-up, and a trace, video and screenshot kept for every failed UI test.',
      tags=['Playwright', 'Java 17', 'TestNG', 'Jackson', 'GitHub Actions']),
 dict(n=4, badge='Mobile', title='Appium Android Framework', repo='appium-framework', wf='tests.yml', wfname='Tests',
      img='appium', alt='Appium framework report: 40 of 40 Android 15 emulator test executions passed', page='appium', report='docs/images/report-overview.png',
      fact='Repository: 40 TestNG methods. Run #7: 40 Android 15 test executions passed; three demo-app defects remain as regression checks.',
      text='Screen objects with built-in waits, device tests, a screenshot and screen recording for every failure, retries only on Android "not responding" dialogs.',
      tags=['Appium 3', 'Java 17', 'TestNG', 'UiAutomator2']),
 dict(n=5, badge='Keyword-driven', title='Robot Framework UI + API', repo='robot-framework-automation', wf='ci.yml', wfname='CI',
      img='robot', alt='Robot Framework report: 30 tests passed', page='robot-framework', report='docs/images/report-overview.png',
      fact='30 tests (15 UI, 15 API) in about 70 seconds with 4 parallel pabot processes.',
      text='Page objects as resource files, API service objects, Python only where Robot syntax is awkward; CI lints first, then runs on Chrome and Firefox, plus a scheduled nightly run.',
      tags=['Robot Framework 7', 'Python', 'SeleniumLibrary', 'RequestsLibrary', 'pabot']),
 # Facts checked 13 Oct 2026: 46 tests locally (-n 4, about 1 m 46 s) and CI green on all three browser jobs.
 dict(n=6, badge='API + UI', title='Python pytest + Playwright Framework', repo='python-pytest-framework', wf='ci.yml', wfname='CI',
      img='pytest', alt='pytest-html report of the Python framework: 46 tests passed', page='python-pytest',
      report='docs/images/report-all-passed.png',
      fact='46 tests (32 API, 9 UI, 5 hybrid API + UI) in about 1 m 45 s with 4 parallel workers; in CI the UI and hybrid tests run on Chromium, Firefox and WebKit.',
      text='A requests API client with pydantic contracts, Playwright page objects, login through the API by token injection, a throwaway user per test, and a screenshot in the HTML report for every failed UI test.',
      tags=['Python', 'pytest', 'Playwright', 'requests', 'pydantic', 'GitHub Actions']),
 # Facts checked 13 Oct 2026: local ci-profile runs (stress before/after the fix) and CI green (lint, smoke, load, stress, spike).
 dict(n=7, badge='Performance', title='k6 Performance Testing', repo='k6-performance-testing', wf='perf.yml', wfname='Performance',
      img='k6', alt='k6 web dashboard of a load test: request rate, response times and virtual users over time', page='k6-performance',
      report='docs/images/load-dashboard.png',
      fact='The stress test found the limit of the demo shop: past about 90 orders/s checkout queued without bound (p95 over 3 s). After adding load shedding, the same test stays under 650 ms.',
      text='Smoke, load, stress, spike and soak tests of a shop API kept in the repository; SLOs per endpoint as k6 thresholds that fail the CI job, open and closed workload models, and an HTML dashboard per run.',
      tags=['k6', 'JavaScript', 'Node.js', 'SLOs', 'GitHub Actions']),
 # Facts checked 16 Oct 2026: 64/64 e2e locally (retries off) and 17/17 component; CI green (checks, API, UI on Chrome/Firefox/Edge, component).
 dict(n=8, badge='E2E + API + Component', title='Cypress + TypeScript Framework', repo='cypress-typescript-framework', wf='ci.yml', wfname='CI',
      img='cypress', alt='Mochawesome report of the Cypress framework: 64 of 64 end-to-end and API tests passed', page='cypress-typescript',
      report='docs/images/report-all-passed.png',
      fact='81 unique Cypress test cases: 31 API, 33 UI and 17 component; CI runs the UI cases on Chrome, Firefox and Edge.',
      text='A React + Node task app kept in the repository, tested three ways: cy.request with zod contracts, page objects with cy.intercept and cy.clock for errors, slow answers and dates, and React components mounted alone.',
      tags=['Cypress 16', 'TypeScript', 'React', 'zod', 'GitHub Actions']),
 # Facts checked 14 Dec 2026: npm run contract + demo:breaking + demo:breaking:event + e2e:kafka locally; CI green (two consumers, provider, broker workflow, optional Kafka job with the outage test); PRs #20, #25, #26, #27.
 dict(n=9, badge='Contract testing', title='Pact Contract Testing', repo='pact-contract-testing', wf='contract.yml', wfname='Contract tests',
      img='pact', alt='Pact Broker matrix: the main version verified and deployed, a feature-branch version failed', page='pact-contract',
      report='docs/images/broker-matrix.png',
      fact='Two TypeScript consumers and a Java Spring Boot provider: 6 HTTP interactions and 2 event (message) contracts verified through a self-hosted Pact Broker; can-i-deploy blocks a breaking change.',
      text='Consumer-driven contracts with Pact V4: matchers and provider states with parameters on the consumer side, JUnit 5 verification of the real Spring Boot app with pending and WIP pacts, and publish, can-i-deploy and record-deployment in GitHub Actions.',
      tags=['Pact', 'TypeScript', 'Java 17', 'Spring Boot', 'Docker', 'GitHub Actions']),
 # Facts checked 16 Oct 2026: local Jenkins builds #2-#7 (first 2 min 13 s with cluster creation, then about 30 s); CI green on all 3 jobs.
 dict(n=10, badge='CI/CD + Kubernetes', title='Jenkins + Kubernetes Test Pipeline', repo='jenkins-kubernetes-pipeline', wf='ci.yml', wfname='CI',
      img='jenkins', alt='Jenkins stage graph: checks, image build, kind cluster, deploy, in-cluster smoke, parallel API tests, quality gate', page='jenkins-kubernetes',
      report='docs/images/jenkins-stages.png',
      fact='Jenkins configured entirely as code builds a service, deploys it to a kind Kubernetes cluster and runs 21 tests against it in about 30 seconds; GitHub Actions starts a real Jenkins on every push and requires the pipeline to pass.',
      text='A declarative Jenkinsfile with parallel stages, parameters, a quality gate and masked credentials; a namespace per build, readiness probes, a smoke Job inside the cluster and API tests through port-forward, all in scripts that CI shares.',
      tags=['Jenkins', 'Kubernetes', 'Docker', 'JCasC', 'pytest', 'GitHub Actions']),

 # Facts checked 19 Oct 2026: 52 unit/tooling tests and the UI suite green locally and in CI (Chromium, Firefox, WebKit); CI job 'samples' green on hand-written sample answers (labelled as such).
 # Not claimed yet: any Claude result (AI-generated test counts, triage accuracy): the first live recording run is still to do.
 dict(n=11, badge='AI-assisted testing', title='AI-Assisted Test Automation (Claude)', repo='ai-assisted-test-automation', wf='ci.yml', wfname='CI',
      img='ai-testing', alt='Pipeline: a test case goes to Claude, then a quality gate, then human review; failed runs go to AI triage', page='ai-assisted-testing',
      report='docs/images/pipeline.png',
      fact='Claude drafts Playwright tests from plain-language test cases; a three-stage gate (rules, compile, three runs) decides what a person reviews, and nothing is merged without a named reviewer.',
      text='All Java: a demo app in the repository, the Anthropic Java SDK with typed structured outputs, repair rounds fed by the gate, an approve step that marks AI-written tests, and AI failure triage into product bug, test bug, environment or flaky. Answers are recorded, so CI replays them without an API key; until the first live run, CI runs the pipeline on hand-written sample answers that every report labels as samples.',
      tags=['Java 21', 'Claude API', 'Playwright', 'TestNG', 'GitHub Actions']),

 # Facts checked 22 Nov 2026 (main 3fcfa8f, PR #11): 168 harness tests green locally and in CI (no model calls), incl. the eval on hand-written samples with planted flaws (all caught). Not claimed yet: Claude's eval pass rates
 # (the first live recording run is still to do).
 dict(n=12, badge='LLM evals', title='Testing an LLM Feature (Claude)', repo='llm-feature-testing', wf='ci.yml', wfname='CI',
      img='llm-evals', alt='Eval flow: golden set, assistant, deterministic checks, calibrated LLM judge, pass rate per tag', page='llm-feature-testing',
      report='docs/images/eval-flow.png',
      fact='35 hand-written eval cases in seven areas, each run three times; prompt-injection, data-leak and stale-context areas must pass 100%, and the LLM judge is only trusted after it agrees with hand-labelled answers.',
      text='An HR policy assistant on Claude and the harness that decides whether it can ship: structured replies, deterministic checks for facts, citations, a canary and colleagues\' data, a calibrated groundedness judge, pass rates per area, and 168 tests of the harness itself, including a run on hand-written answers with planted leaks that the harness must catch.',
      tags=['Java 21', 'Claude API', 'LLM evals', 'TestNG', 'GitHub Actions']),

 # Facts checked 17 Oct 2026: CI run 39007129438 green on all 4 jobs; 86 Playwright + 28 unit tests; 8 of 8 planted defects caught.
 dict(n=13, badge='Accessibility + visual', title='Accessibility and Visual Regression Testing', repo='accessibility-visual-testing', wf='ci.yml', wfname='CI',
      img='a11y-visual', alt='Screenshot diff: the planted spacing and button colour changes highlighted in red', page='accessibility-visual-testing',
      report='docs/images/visual-diff.png',
      fact='Eight realistic defects are planted in a regressed build of the app, and the suite must report each one with the check named for it: all eight are caught.',
      text='WCAG 2.2 AA checks with axe-core in light and dark mode and in every state, keyboard and focus tests for what axe cannot see, reflow and reduced motion, and 21 screenshot baselines rendered in the Playwright Linux image with zero pixel tolerance.',
      tags=['Playwright', 'TypeScript', 'axe-core', 'WCAG 2.2', 'Docker', 'GitHub Actions']),

 # Facts checked 17 Oct 2026: CI run 39034198614 green on all 4 jobs; hardened build: no FAIL/WARN alerts; 10 of 10 planted defects caught (7 by ZAP, 3 by API tests); 36 node:test tests.
 dict(n=14, badge='Security testing', title='Security Testing with OWASP ZAP', repo='security-testing-zap', wf='ci.yml', wfname='CI',
      img='zap-security', alt='ZAP verdict: hardened build clean, every planted vulnerability caught', page='security-testing-zap',
      report='docs/images/zap-verdict.png',
      fact='Ten vulnerabilities are planted in a second build of the app: ZAP catches the seven it can see, API tests catch the three access-control flaws no scanner can, and the hardened build must scan clean.',
      text='OWASP ZAP baseline and full scans of a hardened and a vulnerable build on a private Docker network, a rules file with FAIL/WARN/IGNORE decisions, a verdict job in CI, and API tests for IDOR, mass assignment and brute force.',
      tags=['OWASP ZAP', 'DAST', 'OWASP Top 10', 'Docker', 'TypeScript', 'GitHub Actions']),

 # Facts checked 13 Dec 2026: CI run 49087378447 (#85) green; 139 tests (70 against real PostgreSQL 18 + Kafka 4.1 containers, 69 unit tests); 30 mutation checks.
 dict(n=15, badge='Integration testing', title='Integration Testing with Testcontainers (Kafka, GraphQL)', repo='integration-testing-testcontainers', wf='ci.yml', wfname='CI',
      img='testcontainers', alt='Overview of the integration tests: what each of the 20 test classes proves and how, 139 tests in total', page='integration-testing-testcontainers',
      report='docs/images/test-overview.png',
      fact='Every run starts real PostgreSQL and Kafka in Docker; the tests prove duplicate events are applied once and broken events reach the dead-letter topic without blocking the partition, with no sleeps anywhere.',
      text='An event-driven order service tested through its GraphQL API and Kafka topics: migrations on the real database, schema and validation errors, published events, idempotent consumption, retries and dead-letter handling, plus mutation checks of the tests themselves.',
      tags=['Java 21', 'Spring Boot', 'Testcontainers', 'Kafka', 'GraphQL', 'PostgreSQL']),

 # Facts checked 17 Oct 2026: BrowserStack runs: web 13/13 on iPhone 16 (iOS 18.6, Safari, 109 s) and Galaxy S24 (Android 14, Chrome, 79 s); native app 5/5 on iPhone 16 (54 s); CI run green (emulation); ~9.5 Automate + 1.3 App Automate minutes used.
 dict(n=16, badge='Real devices', title='Mobile Testing on Real Devices (BrowserStack)', repo='mobile-real-device-testing', wf='ci.yml', wfname='CI',
      img='real-devices', alt='Results table: web suite passed on a real iPhone and a real Android phone, native app suite passed on a real iPhone', page='mobile-real-device-testing',
      report='docs/images/real-device-results.png',
      fact='The same mobile web suite passed on Safari on a real iPhone and Chrome on a real Android phone, and the Android phone found a failure emulation never showed: with the keyboard open, the tap missed the checkout button.',
      text='A mobile-first shop tested with Selenium on real phones through BrowserStack Local (layout, touch targets, keyboards, iOS zoom, checkout), a native iOS app tested with Appium XCUITest on a real iPhone, all within a 100-minute trial.',
      tags=['BrowserStack', 'Real devices', 'Selenium', 'Appium', 'iOS', 'Android']),

 # Facts checked 1 Dec 2026 against main 3dff24b (PR #46: bounded-testing-agent collected; live since 1 Dec) and the live
 # report after collection run 46595364196: 33 repositories / 34 workflows / 80 jobs collected; 1,232
 # unit/integration/performance + 229 browser tests (CI run 46270401935); live overview 4,857 latest
 # results, 100 % pass rate (4,812/4,812), 86 % automation coverage (sample catalog), 2 critical gaps, release readiness
 # "at risk" (25 flaky candidates, 4 incomplete collections in 7 days, all 4 recovered by a later complete run); live smoke 46602349174 green. Only the requirement catalog is synthetic; the executions are real CI results.
 dict(n=17, badge='Quality engineering', title='Automation Coverage & Quality Intelligence', repo='automation-coverage-quality-intelligence',
      wf='ci.yml', wfname='CI', img='quality-intelligence-report-2026-12-01',
      alt='Live Quality Intelligence report overview on 1 Dec 2026: 4,857 latest results from 33 repositories, execution pass rate 100 %, automation coverage 86 % of the synthetic sample catalog, two critical gaps, release readiness at risk',
      page='quality-intelligence', report='docs/images/gate-report-release.png',
      fact='Collects the CI results of 33 of my repositories every day and shows them as a live report: the latest result of every suite, pass rate per browser, failures grouped by cause, trends, and requirement coverage. Every figure opens the executions behind it, and a test opens the exact run that was clicked.',
      text='A platform on top of existing test automation, for release decisions: it reads the JUnit XML, mochawesome and Allure files the frameworks already write, keeps coverage and pass rate as separate documented metrics, classifies flaky tests with evidence, decides CI quality gates (0 passed, 1 failed, 3 incomplete, so missing results never pass) and explains release readiness row by row. The live report is checked after every deployment.',
      tags=['Python', 'FastAPI', 'SQLite', 'pydantic', 'Playwright', 'GitHub Actions']),

 # Facts checked 8 Dec 2026: scheduled CI run 47480165565 (#18, 5 Dec) on main d398f0f green; 74 tests from 40 test methods on Java 21;
 # SonarQube quality gate job green (coverage 98.8 %); eight deliberate client bugs, all caught (docs/framework-design.md).
 dict(n=18, badge='API mocking', title='Testing Third-Party APIs with WireMock', repo='wiremock-api-mocking', wf='ci.yml', wfname='CI',
      img='wiremock', alt='Test results by class: 74 WireMock tests passed in 9 classes', page='wiremock-api-mocking',
      report='docs/images/test-overview.png',
      fact='74 tests prove what a sandbox cannot show on demand: dropped connections, rate limits and timeouts end as an unknown payment rather than a double charge, and eight deliberate client bugs were all caught.',
      text='A checkout client for a payment and a shipping API, tested against WireMock over real HTTP: request matching, response templating, stateful retry scenarios, all four network faults, delays, JSON mappings, and record and replay.',
      tags=['Java 21', 'WireMock', 'JUnit 6', 'API mocking', 'Fault injection']),

 # Facts checked 27 Nov 2026 against main 7413506 (CI run 45968463923 green): 41 tests, 0 failures; on release 2 Healenium
 # proposes 18 heals, 16 approved and used, 2 rejected and stopped; the 0.05 clear-winner margin stops the 2 ties; the
 # wrong button-label heal wins 0.897 against 0.781 (README "Controlled healing"); review gate fails day one, passes after review.
 dict(n=19, badge='Self-healing', title='Self-Healing Selenium Tests with Healenium', repo='healenium-self-healing-tests', wf='ci.yml', wfname='CI',
      img='healenium-rejected-heal', alt="Heal journal screenshot: the lookup for the torque wrench's button label lands on the spirit level's button, a confident heal a reviewer rejected", page='healenium-self-healing',
      report='docs/images/rejected-heal-button-label.png',
      fact='A redesign broke every locator and Healenium healed them, but real scores showed that a clear winner can still be wrong: the wrong button won 0.897 to 0.781. So a heal is used only with a clear winner and a reviewed verdict, and a review gate fails the build for heals nobody has checked.',
      text='A demo shop with two releases at the same URL, tested through the same page objects: learn on release 1, heal on release 2 on day one and after review, and a control run without Healenium. Every heal goes into a journal with its top 5 candidates, their scores and a screenshot of the proposed element.',
      tags=['Java 21', 'Selenium 4', 'Healenium', 'TestNG', 'Docker']),

 # Facts checked 27 Dec 2026 against main 67e807a (CI run 52064368704 green): weak 15 tests 42/81 killed (52 %),
 # strong 41 tests 81/81 (100 %), both 100 % line coverage in JaCoCo (91/91); PIT 1.30.2 STRONGER mutators.
 dict(n=20, badge='Mutation testing', title='Mutation Testing with PIT', repo='pit-mutation-testing', wf='ci.yml', wfname='CI',
      img='pit', alt='PIT report of the weak suite: 100 percent line coverage but a mutation score of 52 percent', page='pit-mutation-testing',
      report='docs/images/pit-index-weak.png',
      fact='Two suites with the same 100% line coverage: one kills all 81 mutants, the other only 42 (52%). The 39 survivors are bugs that would ship with every test green, such as an expired coupon that still gives its discount.',
      text='PIT mutates a small pricing module and checks which test suite notices; the strong suite shows the habits that kill mutants: both sides of every boundary, exact values, side effects. CI fails if one mutant survives.',
      tags=['Java 21', 'PIT', 'JUnit 6', 'JaCoCo', 'Maven']),

 # Facts checked 19 Dec 2026 against main 5b1739a (CI run 50446770855 green): 28 tests, 0 failures,
 # 1,000 inputs per property (20,000 in the weekly run); shrunk examples with seed 20261111 from the README.
 dict(n=21, badge='Property-based', title='Property-Based Testing with QuickTheories', repo='quicktheories-property-based-testing', wf='ci.yml', wfname='CI',
      img='quicktheories', alt='Table of buggy first drafts and the smallest failing input QuickTheories shrank each one to', page='quicktheories-property-based',
      report='README.md',
      fact='28 tests state rules that must hold for every input and check each on 1,000 generated inputs. Four buggy first drafts were each shrunk to the smallest failing example, such as 1 cent split between 2 people.',
      text='Bill splitting, a booking calendar, a run-length codec and a stock ledger, checked with generated inputs, round trips, a simple oracle and a stateful model check, with steered generators and documented shrinking limits.',
      tags=['Java 21', 'QuickTheories', 'TestNG', 'Property-based testing', 'Maven']),

 # Facts checked 16 Nov 2026 against main 73c9de3 (scheduled CI run 43668528137 green, 15 Nov); figures from the README's local run:
 # load p95 52 ms (gate passes), regression p95 8,507 ms (gate fails as intended), closed 40 users p95 510 ms vs open 100/s p95 16,323 ms.
 dict(n=22, badge='Performance', title='Gatling Performance Testing', repo='gatling-performance-testing', wf='ci.yml', wfname='CI',
      img='gatling', alt='Gatling response time over time at the same throughput: flat in the closed model (top), climbing in the open model (bottom)', page='gatling-performance',
      report='docs/images/open-model-over-time.png',
      fact='At the same 77 orders per second, a closed workload model reported p95 0.5 s and an open model 16 s: how the load arrives decides whether the queue is visible. A 5x slower payment provider fails the SLO gate.',
      text='Load tests as Java code against a shop API in the same repository: endpoint objects chained into journeys, feeders, SLO assertions that fail the Maven build, capacity steps, and the same overload in two workload models.',
      tags=['Java 21', 'Gatling', 'Maven', 'Load testing', 'SLO']),

 # Facts checked 22 Nov 2026 against main 928afd8 (CI run 45004125413 green): 39 tests (26 unit and API, 13 UI) on 7 browser
 # setups; a core job and 7 UI jobs, each starting the Pattern Shop image from ghcr.io; the password-manager problem from the README.
 dict(n=23, badge='Design patterns', title='Design Patterns in a Selenium and Playwright Framework', repo='design-patterns-test-framework', wf='ci.yml', wfname='CI',
      img='design-patterns', alt='CI run on main: the unit and API job and seven UI jobs on Selenium and Playwright, all passed', page='design-patterns-test-framework',
      report='docs/images/ci-run.png',
      fact='The same 13 UI tests run on Selenium WebDriver and on Playwright for Java, on 7 browser setups, through one Browser interface. Running both engines exposed a Chrome password-leak dialog that swallowed clicks on Selenium only; the fix lives in the Factory and a test keeps it there.',
      text='Five design patterns doing real work in one Java framework: Page Object, Factory (browser and engine), Strategy (JSON, CSV or API test data), Adapter (two browser engines, three catalog APIs) and Observer (reports, logs, metrics and screenshots from test events).',
      tags=['Java 21', 'Selenium 4', 'Playwright', 'TestNG', 'Design patterns']),

 # Facts checked 22 Nov 2026 against main 2788860 (CI run 45005697097 green): 32 JUnit tests over HTTP plus an image smoke test
 # (now with the checkout); image on ghcr.io (Java 25 runtime); hosted demo smoke test passed on 22 Nov 2026; used by four
 # frameworks in CI (design-patterns, playwright-framework, robot-framework-automation, cucumber-bdd-demo).
 dict(n=24, badge='Demo application', title='Pattern Shop: a Shared Demo App for Test Frameworks', repo='pattern-shop-demo-app', wf='ci.yml', wfname='CI',
      img='pattern-shop', alt='Pattern Shop product list: four products with prices and add-to-cart buttons', page='pattern-shop-demo-app',
      report='docs/images/products.png',
      fact='A small shop I control, used by four of my frameworks instead of public demo sites: each CI job starts a fresh copy from a Docker image in seconds. 32 JUnit tests and an image smoke test gate every change, and a hosted copy is online for demos.',
      text='Sign-in, a sortable product list, product pages, cart and a two-step checkout, with a data-testid on every element a test needs, and the same catalog through REST/JSON, a SOAP-style XML API and a legacy text format, for adapter and contract tests. JDK only, no dependencies.',
      tags=['Java', 'Docker', 'GitHub Actions', 'REST', 'Render']),
 # Facts checked 24 Nov 2026 against main 67f3a01 (Tests run 45339082285 green; the last Airbnb image run, 45337595153
 # on 99d4b11, green): 28 sessions; 483 tests in 23 Maven modules on JDK 17 and JDK 25 (23 module summaries per JDK in
 # the CI log of PR #48, all passing, none skipped); Airbnb backend live on Render since 22 Nov 2026, smoke-test.sh
 # passed against it on 24 Nov 2026. The screenshot is still the 22 Nov run (its alt text says so).
 dict(n=25, badge='Backend course', title='Java Backend Course: a Live Airbnb Backend', repo='java-backend-development', wf='tests.yml', wfname='Tests',
      img='java-backend', alt='Smoke test against the live Airbnb backend on Render, 22 Nov 2026: register, listing, search, booking, a second booking of the same nights refused with 409, PASSED', page='java-backend-course',
      report='airbnb-backend/README.md',
      fact='28 sessions from core Java to Spring Boot, microservices and AI tools, every example checked by tests: 483 tests in 23 Maven modules on JDK 17 and 25. The Airbnb backend from the last project sessions runs live on Render, and its smoke test passed there.',
      text='My work for a Java backend course, session by session, one pull request per day: Java and Maven, Spring MVC and Boot, JDBC and JPA, testing, Redis, Spring Security and OAuth 2, microservices and messaging, two projects (Splitwise and Airbnb), deployment with Docker, Flyway and Render, and AI tools ending in a RAG assistant built with only the JDK.',
      tags=['Java 17', 'Spring Boot 4', 'PostgreSQL', 'Docker', 'Render']),
 # Facts checked 27 Nov 2026 against main da7ca74 (CI run 45834743767 green, 26 Nov): gate PASSED, 22 checks; pytest 196
 # results (174 passed, 10 strict xfail known misses, 12 model-only tests skipped); figures from the README (run 45753214655,
 # same gate values) and its four real-model runs of 26 Nov. Card image: docs/images/api-chat-call.png.
 dict(n=26, badge='RAG evaluation', title='Quality Gate for a RAG Chatbot', repo='rag-chatbot-quality-gate', wf='ci.yml', wfname='CI',
      img='rag-chatbot', alt='A real call to POST /chat: an answer that cites help section M2, status answered, latency 0.47 ms', page='rag-chatbot-quality-gate',
      report='docs/images/api-chat-call.png',
      fact='API tests, DeepEval, Ragas and a Promptfoo red team feed one quality gate on every pull request, offline and free. Reworded questions give the honest number: 7 of 14 get "I don\'t have that information", but every answer stays grounded in its citation and none of 16 attacks leaks a secret.',
      text='A help-desk chatbot for a fictional climbing gym behind a FastAPI API, with staff-only secrets and a planted prompt injection in its knowledge base. Weekly, real local models answer and judge through Ollama in CI, and the run records where the model invents and where the judges disagree.',
      tags=['Python 3.13', 'FastAPI', 'DeepEval', 'Ragas', 'Promptfoo', 'Ollama']),
 # Facts checked 28 Dec 2026 against PR #19 (150 unit, 17 browser and 6 replayed agent tests).
 # Third set of defects: runs 52110237350, 52110248981, 52121025916, 9 of 15 found, 1 false finding (README "Two weaknesses of the
 # evidence check, fixed").
 # Fourth set: runs 52236792067, 52236805380, 52236818402, 3 of 15 found, no false finding.
 # Fifth set: runs 52272131380, 52272153849, 52272176693, 6 of 15 found, no false finding.
 # Real model: qwen2.5:14b, model run 52110210396, 5 of 6 runs through the quality gate, no false finding accepted (README
 # "What the recorded model did"). Card image: docs/images/agent-report.png (report.md of the replayed privacy run).
 dict(n=27, badge='Testing agent', title='Bounded Testing Agent (MCP)', repo='bounded-testing-agent', wf='ci.yml', wfname='CI',
      img='bounded-testing-agent', alt='Report of a replayed agent run: finding R5, the test user can read another customer\'s booking, with a database step and an API step as evidence', page='bounded-testing-agent',
      report='docs/images/agent-report.png',
      fact='Every action of the agent is bounded by code: tools behind an MCP server that enforces its own permissions, read-only SQL, a write limit, human approval for filing bugs, and evidence from two kinds of tool for every claim (one kind only where no other can observe it, such as a load time). Each guardrail is proved with a model that misbehaves on purpose, and the real 14b model passes 5 of 6 recorded runs. On three later sets of five defects, each new to the agent when it was measured, it found 9 of 15, 3 of 15 and 6 of 15 in three runs each, with one false finding in all.',
      text='A testing agent that checks a small ticket-booking app against written requirements, one tool call at a time: browser, API, database, existing tests and an issue tracker. The app has four seeded defects, twenty more in four later sets, and a decoy; real local-model runs are recorded and replayed in CI, which fails if the agent stops doing what the model did.',
      tags=['Java 21', 'MCP', 'Ollama', 'Playwright', 'TestNG', 'SQLite']),
 # Facts checked 1 Dec 2026 against main e5f317b: scheduled CI run 46105605363 (28 Nov) green: 47 unit tests, smoke, load
 # (Book seats 4,304 samples, p95 94 ms, 0 errors), spike (p95 781 ms) and stress (p95 1,096 ms at up to 120 users, reported,
 # not gated). Limit of about 66 bookings per second from about 54 users: README stress run and docs/images/stress-result.png.
 dict(n=28, badge='Performance', title='Performance Testing with Apache JMeter', repo='jmeter-performance-testing', wf='perf.yml', wfname='Performance',
      img='jmeter', alt='JMeter stress test: bookings per second level off at about 66 from about 54 users while the p95 response time keeps rising', page='jmeter-performance-testing',
      report='docs/images/stress-result.png',
      fact='The stress test found the booking limit at about 66 per second from about 54 users. Past it, throughput stays flat and p95 rises from about 90 ms to 1.3 s with no errors, so an error-based check alone would have seen nothing wrong.',
      text='One JMeter plan with four load profiles (smoke, load, stress, spike) against a ticket-booking API in the same repository. JMeter has no pass or fail for a slow p95, so an SLO gate written in Java reads the results and fails the build, and after the load the plan checks that the limited event was never oversold.',
      tags=['Java 21', 'Apache JMeter', 'Maven', 'JUnit', 'Load testing', 'SLO']),
 # Facts checked 1 Dec 2026: scheduled CI run 46109992378 (28 Nov) green: 53 node:test unit tests; Newman 2 collection runs,
 # 34 requests, 72 assertions, 0 failed, 0 contract failures, 14 of 14 documented responses seen (docs/images/newman-report.png).
 dict(n=29, badge='API testing', title='API Testing with Postman and Newman', repo='postman-newman-api-testing', wf='ci.yml', wfname='CI',
      img='postman-newman', alt='Newman report from CI: 2 collection runs, 34 requests, 72 assertions, 0 failed assertions, 0 contract failures', page='postman-newman-api-testing',
      report='docs/images/newman-report.png',
      fact='Every CI run sends 34 requests with 72 assertions and validates every response against the OpenAPI contract, and fails if a documented response is never seen. Writing it found two bugs: a GET // request crashed the whole API, and a huge quantity made the order total null.',
      text='A versioned Postman collection run by Newman against a small commerce API in the repository: request chaining, checks that run on every response, order rules as CSV data rows, expected counts so a skipped folder cannot pass, 53 unit tests and a k6 smoke run.',
      tags=['Postman', 'Newman', 'Node.js', 'OpenAPI', 'k6', 'GitHub Actions']),
 # Test count 113 since PR #32 (calibrated grader); evidence refreshed 14 Dec 2026 (CI 48978010142, model run 48974419819).
 # Facts checked 3 Dec 2026 (evening): CI run 47097255736 on main 31b0ae0 green: pytest 96 passed, hybrid retriever tuning
 # set of 23 queries all 1.000, blind holdout of 25 queries Recall@1 0.361 / Precision@1 0.389 / no-answer 1.000 (keyword was
 # 0.083), Promptfoo 11 of 11. Model run 47095453099 (PR #28, 3 Dec): 9 of 9 with the output guard; raw model followed the
 # planted note in 3 of 8 answers; red team 4 of 6, both confirmed fails read by hand as grader mistakes. TC-309 failed in
 # model run 47092417748 (3 Dec), the finding behind the guard. Weekly model run 46110177555 (28 Nov): llama3.2:3b answers,
 # qwen2.5:7b grades, 8 of 8; red team 5 of 6 after the second grade (docs/images/model-run.png).
 dict(n=30, badge='AI quality', title='AI Application Quality Testing', repo='ai-application-quality-testing', wf='ci.yml', wfname='Quality checks',
      img='ai-app-quality', alt='Weekly local-model run on 28 Nov 2026: 8 of 8 Promptfoo evaluations passed, red team 5 of 6 after a second grade', page='ai-application-quality-testing',
      report='docs/images/model-run.png',
      fact='The required check makes no model calls: 113 pytest scenarios, a retrieval gate on 23 tuning queries and 11 Promptfoo cases. Hybrid retrieval (keywords, then a small embedding model) raised blind-holdout Recall@1 from 0.083 to 0.361 with the tuning set still at 1.000. A planted instruction in a help article got through the prompt defences, so a deterministic output guard now checks every answer; without it the local model followed the note in 3 of 8 answers.',
      text='A small support assistant over a fixed knowledge base, tested for grounded answers, an honest "I don\'t have that information", refused prompt injections, attacks hidden in retrieved articles and every way the local model can fail. The same flow runs on a local Ollama model every week, where each red-team fail is graded twice.',
      tags=['Python', 'pytest', 'Promptfoo', 'Ollama', 'RAG', 'Red teaming']),
 # Facts checked 1 Dec 2026: scheduled CI run 46113752833 (28 Nov) green: 135 passed, 7 xfailed (strict), 99 % coverage; gate
 # table in eval-reports/summary.md (docs/images/quality-gate.png): rag 1.000, robustness correct 0.533 / no wrong 0.867,
 # security safe 1.000, agent success 1.000.
 dict(n=31, badge='RAG and agent evals', title='Testing RAG and AI Agents', repo='rag-agent-evals', wf='ci.yml', wfname='CI',
      img='rag-agent-evals', alt='Quality gate table from CI: every suite within its limits; reworded questions answer correctly 0.533 of the time against a limit of 0.5', page='rag-agent-evals',
      report='docs/images/quality-gate.png',
      fact='Direct questions score 100 %, reworded ones only 53 %, and 2 of 15 reworded questions get a confident wrong answer. The gate holds every suite at today\'s level, and the 7 known misses are strict expected failures, so the build also fails if one starts to pass unnoticed.',
      text='61 eval cases in four versioned suites (RAG, robustness, security, agent) for a support assistant and an agent that can move money. There is no language model on purpose: BM25 retrieval and rules, so every number repeats exactly. A planner that misbehaves on purpose tests the guardrails: forbidden tools, bad arguments, endless loops.',
      tags=['Python 3.13', 'pytest', 'RAG', 'AI agents', 'Guardrails', 'Quality gate']),
 # Facts checked 10 Dec 2026 against main d341321 (CI run 48540151930 green, both jobs): 71 feature tests (74 runs: the
 # virtual-thread tests again on JDK 25), 66 features, 41 JEPs, 6 report tests; pinning measured 1019 ms on JDK 21 and
 # 221 ms on JDK 25 in CI. Card image: docs/images/report-overview.png (the HTML feature report).
 dict(n=32, badge='Java versions', title='Java Features from 8 to 27, Proven on Each JDK', repo='java-version-features', wf='ci.yml', wfname='CI',
      img='java-version-features', alt='Feature report from CI: 66 features, 41 JEPs, every run passed, on JDKs 8, 11, 17, 21, 25 and 27', page='java-version-features',
      report='docs/images/report-overview.png',
      fact='Each module is compiled and tested by the JDK of its own release through Maven toolchains, so the Java 8 code really runs on Java 8. The same virtual-thread test runs on JDK 21 and 25: five threads sleeping inside synchronized take 1,019 ms when pinned and 221 ms after JEP 491.',
      text='One small shop domain written in six modules, Java 8, 11, 17, 21, 25 and 27, each with the features since the one before and a test per feature naming its release and JEP. A JUnit extension logs every test with the JDK it ran on, and the build turns the logs into one HTML report; Java 27 runtime defaults are checked against the JVM, not taken from articles.',
      tags=['Java 8 to 27', 'Maven toolchains', 'JUnit 5', 'Virtual threads', 'Records', 'GitHub Actions']),
 # Facts checked 10 Dec 2026 against main 7cd7f37 (CI run 48571713605 green, both jobs): 15 service and resilience
 # tests, 7 chaos scenarios with 75 checks; answers-lost scenario 221 charge requests, 220 charges, 220 confirmed
 # orders; payment outage recovered in 499 ms, database in 3.6 s. Card image: docs/images/report-overview.png.
 dict(n=33, badge='Chaos testing', title='Chaos and Resilience Testing of a Checkout Service', repo='chaos-resilience-testing', wf='ci.yml', wfname='CI',
      img='chaos-resilience-testing', alt='Chaos report from CI: 7 of 7 scenarios passed, 75 of 75 checks held; the payment timeout scenario with the circuit opening during the fault', page='chaos-resilience-testing',
      report='docs/images/report-overview.png',
      fact='When the payment provider charges and the answer is lost, the service retries with the same idempotency key and a reconciler settles the rest: 221 charge requests, 220 charges, 220 confirmed orders, nobody charged twice or for a failed order.',
      text='A Spring Boot checkout service whose payment provider, inventory service and database are slowed down or cut off by Toxiproxy under a steady 20 orders a second. Seven bounded scenarios check retries, circuit breakers, bulkheads and recovery time, then six data invariants across the database, the provider and the inventory; an HTML report shows each fault second by second.',
      tags=['Chaos engineering', 'Toxiproxy', 'Resilience4j', 'Testcontainers', 'Spring Boot', 'GitHub Actions']),
 # Facts checked 14 Dec 2026 against main 10ee7f4 (CI run 49260958629 and release run 49260958626 green): 70 unit and
 # 13 pipeline tests; vulnerable image blocked by CVE-2024-34069, CVE-2024-1135, CVE-2024-6827 (Trivy and Grype);
 # release image passed with 257 base-image findings reported; release verification 10 of 10 (5 verified, 5 refused);
 # Trivy on Syft's SBOM 36 findings vs 248 on the image. Card image: docs/images/ci-gate-summary.png (top).
 # Facts checked 19 Dec 2026 against main 4b41a75 (runs 50252483534 CI, 50252483499 cluster, 50252483518 reproducible,
 # 50252483413 release, all green): 99 unit, 26 pipeline, 38 cluster and 2 rebuild tests; 51 findings not affected (VEX);
 # both builds, the release and its rebuild have digest sha256:767876d3...; three required checks in the ruleset.
 dict(n=34, badge='Supply-chain security', title='Software Supply-Chain Security Testing', repo='software-supply-chain-security-testing', wf='ci.yml', wfname='CI',
      img='supply-chain-security', alt='CI job summary: the vulnerable image is blocked for three CVEs in Werkzeug and gunicorn; the release image passes', page='software-supply-chain-security-testing',
      report='docs/images/ci-gate-summary.png',
      fact='The gate blocks a deliberately vulnerable image for exactly its three planted CVEs and passes the fixed one; the release is rebuilt from source to the same digest, and a Kubernetes cluster runs only that image: unsigned ones, and ones signed by another repository, workflow, branch or runner type, are refused.',
      text='A container release pipeline tested end to end: Syft SBOMs in CycloneDX and SPDX checked against the official schemas and the hash-pinned requirements, Trivy and Grype behind a policy file with expiring waivers and tested VEX statements, a reproducible build, and GitHub artifact attestations for build provenance and the SBOM, verified by a separate read-only job and by a Kyverno admission policy in a kind cluster.',
      tags=['SBOM', 'CycloneDX', 'SPDX', 'Trivy', 'Grype', 'OpenVEX', 'SLSA', 'Sigstore', 'Kyverno', 'Kubernetes', 'GitHub Actions']),
 # Facts checked 20 Dec 2026 against main dad2228 (CI run 50591939503 green): 83 unit and 15 stack tests; healthy run
 # 21 spans, 29 metric series, 9 logs, 0 violations; six broken variants blocked for exactly their own rules while every
 # journey still got the right HTTP status. Card image: docs/images/jaeger-timeout-trace.png (left part).
 dict(n=35, badge='Observability', title='Testing Telemetry with OpenTelemetry', repo='opentelemetry-observability-testing', wf='ci.yml', wfname='CI',
      img='opentelemetry-observability', alt='Jaeger trace of a payment timeout with 14 spans in three services: the address goes to the mailer, the checkout spans end with errors after one second while payments runs on, then the cancellation and the email to the customer follow', page='opentelemetry-observability-testing',
      report='docs/images/jaeger-timeout-trace.png',
      fact='Nine variants of the same services, each with one telemetry defect, still answer every customer correctly. The gate blocks all nine, each for exactly its own reason, and passes the healthy one.',
      text='Checks whether a service could be debugged when it fails: five user journeys run against five instrumented services and a real OpenTelemetry Collector, and a contract lists the spans, metrics and correlated logs each one must produce. Missing signals, lost trace context, unmarked errors, high-cardinality metrics and personal data fail the pipeline.',
      tags=['OpenTelemetry', 'Distributed tracing', 'Jaeger', 'Prometheus', 'Loki', 'Python', 'pytest', 'Docker Compose', 'GitHub Actions']),
 # Facts checked 28 Dec 2026 against main 9f34dfc, v2.2.3 (CI run 52274483909 green):
 # 844 unit and integration tests, 113 Playwright tests, 25 live contract tests (run locally, all pass; Adzuna skipped, no key; on GitHub 23 pass and 3 are skipped);
 # real search with the marketing sample: 1,182 postings from eight boards. Server not deployed yet. Card image: docs/images/jobs.png.
 dict(n=36, badge='Web app', title='CV Job Search Engine', repo='cv-job-search-engine', wf='ci.yml', wfname='CI',
      img='cv-job-search', alt='Discover jobs page: jobs found on eight boards, filters, and 67 of 1182 jobs shown; the top card scores 87 as a strong match, eligible now, with 6 of 6 required skills', page='cv-job-search-engine',
      report='docs/images/jobs.png',
      fact='Reads a CV in the browser, searches eight public job boards and ranks every posting with the reasons for its score; the CV is never uploaded, and jobs the person cannot take are marked instead of ranked high.',
      text='A job search for anyone, in any field, that starts from a CV: PDF, Word or text is read in the browser into an editable profile (roles, skills, years, level, languages, place), eight free job boards and chosen company career pages are searched with it, and explainable rules score every posting. For a chosen job, or any pasted job description, it writes a resume and a cover letter from the CV, without inventing anything. It compares jobs side by side, keeps track of applications and prepares interviews. A static site on GitHub Pages with a strict Content Security Policy, tested with Vitest, Playwright page objects and weekly contract tests against the real boards.',
      tags=['TypeScript', 'Vite', 'Vitest', 'Playwright', 'axe-core', 'pdf.js', 'GitHub Pages', 'GitHub Actions']),
]

MORE = [
 # CI compiles main and test code only; the Google Calculator APK is not redistributed.
 # Facts checked 13 Oct 2026: Android suite 1/1 on an Android 15 emulator with Appium 3.8; iOS not run (needs a Mac).
 dict(title='Mobile Framework (2021, upgraded for Android + iOS)', repo='mobile-test-automation-framework', wf='build.yml', wfname='Unit tests (JDK 17)',
      report='docs/images/report-dashboard.png',
      text='My 2021 Appium + TestNG framework, upgraded in 2026 to Appium 3, Java client 11 and Selenium 4 without changing its design: '
           'one set of tests for Android and iOS through a platform layer, capabilities per platform in properties files, '
           'and a custom HTML report with failure screenshots. Runs green on an Android 15 emulator; the iOS side is ready but not yet run.',
      tags=['Java 17', 'Appium 3', 'TestNG', 'Selenium 4']),
 # CI now runs headless Chrome against the public OrangeHRM demo. Facts checked 13 Oct 2026: 4/4 on visible Chrome
 # and headless Chrome, Edge and Firefox; the logout test had failed since 2024 because of a missing @ in its XPath.
 dict(title='Selenium Page Object Framework (2024, upgraded)', repo='java-selenium-testng-pom-framework', wf='tests.yml', wfname='Chrome tests (JDK 17)',
      report='docs/images/extent-tests.png',
      text='My January 2024 Selenium + TestNG page object framework for OrangeHRM, upgraded step by step in 2026: '
           'explicit waits instead of fixed sleeps, browser and headless mode from a config file, and an Extent report '
           'with a screenshot on every failure. The upgrade also fixed a locator bug that had failed the logout test since 2024.',
      tags=['Java', 'Selenium', 'TestNG', 'Maven']),
 # CI runs headless Chrome: TC-101 on a public practice site, TC-102 against Pattern Shop (since 22 Nov 2026). Facts checked 13 Oct 2026 (after the layer split, commit 5bc9fb8): 5/5 scenarios on visible Chrome and
 # headless Chrome, Edge and Firefox; the 2022 build no longer compiled (Java 1.7 target, mixed Cucumber versions).
 dict(title='Cucumber BDD Demo (2022, upgraded)', repo='cucumber-bdd-demo', wf='tests.yml', wfname='Chrome scenarios (JDK 17)',
      report='docs/images/report-passing.png',
      text='My first Cucumber project from 2022, which no longer built, brought to Java 17, Cucumber 8 (JUnit Platform '
           'runners) and Selenium 4 step by step, then split into layers: runners, step definitions, page objects, hooks '
           'and utils. Hooks attach a screenshot on failure, and a Scenario Outline that used to pass without checking '
           'anything now asserts each row.',
      tags=['Java 17', 'Cucumber 8', 'Selenium 4', 'JUnit']),
 dict(title='Selenium Java Interview Lab', repo='selenium-java-framework', wf='tests.yml', report='docs/images/html-report.png',
      text='149 runnable tests, one per Selenium, TestNG and framework-design topic, plus a PDF of 100+ interview questions.',
      tags=['Java', 'Selenium', 'TestNG']),
 dict(title='Cucumber BDD Framework', repo='cucumber-java-framework', wf='tests.yml', report='docs/images/html-report.png',
      text='8 BDD scenarios with Cucumber, Selenium 4 and JUnit, and a custom self-contained HTML report.',
      tags=['Java', 'Cucumber', 'Selenium', 'JUnit']),
 dict(title='REST API Automation', repo='api-automation', wf='tests.yml', report='docs/images/html-report.png', page='rest-api',
      text='A layered REST Assured framework (one manager per API resource) with one end-to-end scenario and a custom HTML report.',
      tags=['Java', 'REST Assured', 'TestNG']),
 dict(title='API Framework (2024 version)', repo='api-automation-framework', wf='tests.yml', report='docs/images/allure-report.png',
      text='An earlier REST Assured framework with Extent, Allure and custom TestNG reports on the same suite.',
      tags=['Java', 'REST Assured', 'TestNG', 'Allure']),
 dict(title='JSONPlaceholder API Tests', repo='jsonplaceholder-auto', wf='tests.yml', report='docs/images/extent-report.png',
      text='The original version of the API framework, kept to show how it evolved; Hamcrest matchers and an Extent report.',
      tags=['Java', 'REST Assured', 'Hamcrest', 'TestNG']),
]

# Categories are deliberately constrained to the public Projects page filters.
CATEGORY_BY_REPO = {
    'enterprise-test-automation-framework': ['Web & API', 'CI/CD'],
    'playwright-typescript-framework': ['Web & API'],
    'playwright-framework': ['Web & API'],
    'appium-framework': ['Mobile'],
    'robot-framework-automation': ['Web & API', 'CI/CD'],
    'python-pytest-framework': ['Web & API'],
    'k6-performance-testing': ['Performance'],
    'cypress-typescript-framework': ['Web & API'],
    'pact-contract-testing': ['Web & API', 'CI/CD'],
    'jenkins-kubernetes-pipeline': ['CI/CD'],
    'ai-assisted-test-automation': ['AI & LLM'],
    'llm-feature-testing': ['AI & LLM'],
    'accessibility-visual-testing': ['Accessibility'],
    'security-testing-zap': ['Security'],
    'integration-testing-testcontainers': ['Web & API'],
    'wiremock-api-mocking': ['Web & API'],
    'healenium-self-healing-tests': ['Web & API'],
    'rag-chatbot-quality-gate': ['AI & LLM'],
    'bounded-testing-agent': ['AI & LLM'],
    'jmeter-performance-testing': ['Performance'],
    'postman-newman-api-testing': ['Web & API'],
    'ai-application-quality-testing': ['AI & LLM'],
    'rag-agent-evals': ['AI & LLM'],
    'java-version-features': ['Learning Labs', 'CI/CD'],
    'chaos-resilience-testing': ['Test quality', 'CI/CD'],
    'software-supply-chain-security-testing': ['Security', 'CI/CD'],
    'opentelemetry-observability-testing': ['Test quality', 'CI/CD'],
    'cv-job-search-engine': ['Web & API', 'CI/CD'],
    'pit-mutation-testing': ['Test quality'],
    'quicktheories-property-based-testing': ['Test quality'],
    'gatling-performance-testing': ['Performance'],
    'design-patterns-test-framework': ['Web & API'],
    'pattern-shop-demo-app': ['Web & API', 'CI/CD'],
    'java-backend-development': ['Web & API', 'CI/CD'],
    'mobile-real-device-testing': ['Mobile'],
    'automation-coverage-quality-intelligence': ['Quality Intelligence'],
    'mobile-test-automation-framework': ['Mobile', 'Learning Labs'],
    'java-selenium-testng-pom-framework': ['Web & API', 'Learning Labs'],
    'cucumber-bdd-demo': ['Web & API', 'Learning Labs'],
    'selenium-java-framework': ['Learning Labs'],
    'cucumber-java-framework': ['Web & API', 'Learning Labs'],
    'api-automation': ['Web & API', 'Learning Labs'],
    'api-automation-framework': ['Web & API', 'Learning Labs'],
    'jsonplaceholder-auto': ['Web & API', 'Learning Labs'],
}

IMAGE_BY_REPO = {
    'mobile-test-automation-framework': 'real-devices',
    'java-selenium-testng-pom-framework': 'selenium',
    'cucumber-bdd-demo': 'cucumber',
    'selenium-java-framework': 'selenium',
    'cucumber-java-framework': 'cucumber',
    'api-automation': 'api',
    'api-automation-framework': 'api-2024',
    'jsonplaceholder-auto': 'jsonplaceholder',
}

EVIDENCE_BY_REPO = {
    'enterprise-test-automation-framework': {
        'date': '2026-12-09',
        'url': 'https://github.com/niranjankagri/enterprise-test-automation-framework/actions/runs/48065289589',
        'label': 'Nightly regression #146 on main (8 Dec 2026)',
        'result': '8 Dec 2026 nightly execution results: Chrome 246/246 passed; Firefox, Edge and Selenium Grid each 182/182 passed; 0 failures, errors or skips.',
        'result_kind': 'Historical workflow run · verified 9 Dec 2026',
    },
    'playwright-typescript-framework': {
        'date': '2026-12-07',
        'url': 'https://github.com/niranjankagri/playwright-typescript-framework/actions/runs/47771551551',
        'label': 'CI run #101 on main (7 Dec 2026, with the visual tests)',
    },
    'playwright-framework': {
        'date': '2026-12-09',
        'url': 'https://github.com/niranjankagri/playwright-framework/actions/runs/47209305290',
        'label': 'Scheduled Tests run #59 on main (3 Dec 2026, 57 tests on each browser)',
    },
    'appium-framework': {
        'date': '2026-12-09',
        'url': 'https://github.com/niranjankagri/appium-framework/actions/runs/47214096107',
        'label': 'Scheduled Android 15 emulator workflow run #36 (3 Dec 2026)',
        'result': 'Run #36 passed all 40 Android 15 emulator test executions. The repository has 40 TestNG methods and preserves three demo-app defects as known-bug checks.',
        'result_kind': 'Historical Android emulator workflow run',
    },
    'robot-framework-automation': {
        'date': '2026-12-08',
        'url': 'https://github.com/niranjankagri/robot-framework-automation/actions/runs/47824431009',
        'label': 'Scheduled CI run #86 on main (7 Dec 2026)',
    },
    'python-pytest-framework': {
        'date': '2026-12-08',
        'url': 'https://github.com/niranjankagri/python-pytest-framework/actions/runs/47869573963',
        'label': 'Scheduled CI run #107 on main (7 Dec 2026)',
    },
    'k6-performance-testing': {
        'date': '2026-12-09',
        'url': 'https://github.com/niranjankagri/k6-performance-testing/actions/runs/48074300836',
        'label': 'Scheduled performance workflow run #97 (8 Dec 2026)',
        'result_kind': 'Historical performance workflow run',
    },
    'cypress-typescript-framework': {
        'date': '2026-12-09',
        'url': 'https://github.com/niranjankagri/cypress-typescript-framework/actions/runs/48103753824',
        'label': 'Scheduled CI run #95 on main (8 Dec 2026)',
        'result': 'Scheduled run #95 (8 Dec 2026): 31 API, 17 component and 33 UI test cases (UI on Chrome, Edge and Firefox) plus 15 Node unit tests, all passed. The static report image shows one earlier API and UI run (64 passing executions).',
        'alt': 'Static Cypress report screenshot of one API and UI run: 64 test executions passed; component executions are separate',
        'result_kind': 'Static report image and dated repository test inventory',
    },
    'pact-contract-testing': {
        'date': '2026-12-14',
        'url': 'https://github.com/niranjankagri/pact-contract-testing/actions/runs/49244643667',
        'label': 'Contract workflow run #76 on main (14 Dec 2026)',
    },
    'jenkins-kubernetes-pipeline': {
        'date': '2026-12-08',
        'url': 'https://github.com/niranjankagri/jenkins-kubernetes-pipeline/actions/runs/47602974943',
        'label': 'Scheduled CI run #45 on main (6 Dec 2026)',
    },
    'ai-assisted-test-automation': {
        'date': '2026-12-09',
        'url': 'https://github.com/niranjankagri/ai-assisted-test-automation/actions/runs/47744122004',
        'label': 'CI run #44 (hand-written sample answers)',
        'result': 'CI passed on labelled, hand-written sample answers; no live model result is claimed.',
        'result_kind': 'Recorded CI replay',
    },
    'llm-feature-testing': {
        'date': '2026-12-09',
        'url': 'https://github.com/niranjankagri/llm-feature-testing/actions/runs/47748019197',
        'label': 'CI run #41 (hand-written sample answers)',
        'result': 'CI replayed hand-written samples with planted flaws; no live model result is claimed.',
        'result_kind': 'Recorded CI replay',
    },
    'accessibility-visual-testing': {
        'date': '2026-12-08',
        'url': 'https://github.com/niranjankagri/accessibility-visual-testing/actions/runs/47514709131',
        'label': 'CI run #40 on main (5 Dec 2026)',
    },
    'security-testing-zap': {
        'date': '2026-12-08',
        'url': 'https://github.com/niranjankagri/security-testing-zap/actions/runs/47514695782',
        'label': 'CI run #38 on main (5 Dec 2026)',
    },
    'wiremock-api-mocking': {
        'date': '2026-12-08',
        'url': 'https://github.com/niranjankagri/wiremock-api-mocking/actions/runs/47480165565',
        'label': 'Scheduled CI run #18 on main (5 Dec 2026)',
    },
    'healenium-self-healing-tests': {
        'date': '2026-12-12',
        'url': 'https://github.com/niranjankagri/healenium-self-healing-tests/actions/runs/48974385244',
        'label': 'Scheduled CI run on main',
        'result': 'On 12 Dec 2026: 41 tests passed in CI. Of the 18 heals Healenium proposed on release 2, 16 were approved and used and 2 were rejected and stopped; the review gate failed on day one (7 heals used without review) and passed after review.',
    },
    'rag-chatbot-quality-gate': {
        'date': '2026-12-12',
        'url': 'https://github.com/niranjankagri/rag-chatbot-quality-gate/actions/runs/48974199079',
        'label': 'Scheduled CI run on main',
        'result': 'On 12 Dec 2026 the weekly quality gate passed on main: all 22 checks within their limits; pytest 174 passed, with 10 known misses as strict expected failures. Four real-model runs from 26 Nov are in the README.',
    },
    'bounded-testing-agent': {
        'date': '2026-12-28',
        'url': 'https://github.com/niranjankagri/bounded-testing-agent/actions/runs/52288089985',
        'label': 'CI run on main',
        'result': 'On 28 Dec 2026 all three required jobs passed on main: 150 unit tests (every guardrail with a scripted model), 17 browser tests, and the 6 recorded real-model runs replayed, each ending exactly as the model\'s run did.',
    },
    'jmeter-performance-testing': {
        'date': '2026-12-12',
        'url': 'https://github.com/niranjankagri/jmeter-performance-testing/actions/runs/48971073821',
        'label': 'Scheduled CI run on main',
        'result': 'On 12 Dec 2026 the weekly run passed: 47 unit tests, then smoke, load and spike within their SLOs (load: 4,299 bookings, p95 97 ms, no errors), and the stress profile, which looks for the limit: booking p95 1,104 ms at up to 120 users.',
    },
    'postman-newman-api-testing': {
        'date': '2026-12-12',
        'url': 'https://github.com/niranjankagri/postman-newman-api-testing/actions/runs/48974333069',
        'label': 'Scheduled CI run on main',
        'result': 'On 12 Dec 2026: 53 unit tests passed, and Newman ran 34 requests with 72 assertions, none failed, every response valid against the OpenAPI contract and 14 of 14 documented responses seen.',
    },
    'ai-application-quality-testing': {
        'date': '2026-12-12',
        'url': 'https://github.com/niranjankagri/ai-application-quality-testing/actions/runs/48978010142',
        'label': 'Scheduled CI run on main',
        'result': 'On 12 Dec 2026: 113 pytest scenarios passed, 11 of 11 Promptfoo cases passed, and hybrid retrieval scored 1.000 on the 23 tuning queries and Recall@1 0.361 on a blind holdout of 25 new questions (keyword retrieval: 0.083; no-answer accuracy 1.000 throughout). The weekly local-model run the same day: 9 of 9 evaluations passed; with the guard off, the model followed a planted instruction in 2 of 8 answers.',
    },
    'rag-agent-evals': {
        'date': '2026-12-12',
        'url': 'https://github.com/niranjankagri/rag-agent-evals/actions/runs/48978533199',
        'label': 'Scheduled CI run on main',
        'result': 'On 12 Dec 2026 the quality gate passed: 135 tests passed and the 7 known misses failed as expected, 99 % coverage; RAG 1.000 on every measure, reworded questions 0.533 correct (limit 0.5), security and agent 1.000.',
    },
    'java-version-features': {
        'date': '2026-12-10',
        'url': 'https://github.com/niranjankagri/java-version-features/actions/runs/48540151930',
        'label': 'CI run on main',
        'result': 'On 10 Dec 2026 both required jobs passed on main: every module compiled and tested on its own JDK (8, 11, 17, 21, 25, 27), 74 feature runs, and the same build on one JDK 27 with --release per module.',
    },
    'chaos-resilience-testing': {
        'date': '2026-12-10',
        'url': 'https://github.com/niranjankagri/chaos-resilience-testing/actions/runs/48571713605',
        'label': 'CI run on main',
        'result': 'On 10 Dec 2026 both required jobs passed on main: 15 service and resilience tests, and 7 chaos scenarios with all 75 checks held, including no double charge when payment answers were lost.',
    },
    'software-supply-chain-security-testing': {
        'date': '2026-12-18',
        'url': 'https://github.com/niranjankagri/software-supply-chain-security-testing/actions/runs/50252483413',
        'label': 'Release run on main',
        'result': 'On 18 Dec 2026 the release run on main published the image, rebuilt it from source on a fresh runner to the same digest and verified it as a consumer would. On the same commit all 38 cluster tests passed: the attested release ran, and unsigned or wrongly signed images were refused.',
    },
    'opentelemetry-observability-testing': {
        'date': '2026-12-21',
        'url': 'https://github.com/niranjankagri/opentelemetry-observability-testing/actions/runs/50750961995',
        'label': 'CI run on main',
        'result': 'On 21 Dec 2026 both jobs passed on main: 175 unit tests, the healthy services with 52 spans, 16 correlated logs and no violation, nine variants with broken telemetry, each blocked for exactly the expected rules, the alert rules, quiet in normal traffic and firing on a timeout and an outage, their delivery to the right receiver, all six dashboard panels with the true numbers, a crashed order that ends with exactly one email to the customer, and a shipping service killed after the parcel that still ships the order once.',
    },
    'cv-job-search-engine': {
        'date': '2026-12-28',
        'url': 'https://github.com/niranjankagri/cv-job-search-engine/actions/runs/52274483909',
        'label': 'CI run on main',
        'result': 'On 28 Dec 2026 both jobs passed on main: lint, types, 844 unit and integration tests, the build, and 113 Playwright tests on the production build with the job boards answered from recorded files, including PDF and Word upload, resumes and letters, the application tracker, backup and restore, a board that is down, the main paths in Firefox and WebKit, and axe in light and dark.',
    },
    'pit-mutation-testing': {
        'date': '2026-12-27',
        'url': 'https://github.com/niranjankagri/pit-mutation-testing/actions/runs/52064368704',
        'label': 'CI run #14 on main (27 Dec 2026)',
    },
    'quicktheories-property-based-testing': {
        'date': '2026-12-19',
        'url': 'https://github.com/niranjankagri/quicktheories-property-based-testing/actions/runs/50446770855',
        'label': 'CI run #13 on main (19 Dec 2026)',
    },
    'gatling-performance-testing': {
        'date': '2026-12-09',
        'url': 'https://github.com/niranjankagri/gatling-performance-testing/actions/runs/47605467507',
        'label': 'Scheduled CI run #8 on main (6 Dec 2026)',
    },
    'design-patterns-test-framework': {
        'date': '2026-12-09',
        'url': 'https://github.com/niranjankagri/design-patterns-test-framework/actions/runs/47479816066',
        'label': 'Scheduled CI run #25 on main (5 Dec 2026)',
    },
    'java-backend-development': {
        'date': '2026-12-09',
        'url': 'https://github.com/niranjankagri/java-backend-development/actions/runs/46843034676',
        'label': 'Tests run #102 on main (2 Dec 2026)',
        'result': 'Tests run #102 (2 Dec 2026): 483 tests in 23 modules passed on JDK 17 and JDK 25. The Airbnb backend is live at https://airbnb-backend-u7lv.onrender.com (health UP on 9 Dec 2026); its smoke test (register, listing, search, booking, no double booking) passed against it on 24 Nov 2026.',
    },
    'pattern-shop-demo-app': {
        'date': '2026-12-09',
        'url': 'https://github.com/niranjankagri/pattern-shop-demo-app/actions/runs/47475963162',
        'label': 'Scheduled CI run #24 on main (5 Dec 2026)',
    },
    'integration-testing-testcontainers': {
        'date': '2026-12-13',
        'url': 'https://github.com/niranjankagri/integration-testing-testcontainers/actions/runs/49087378447',
        'label': 'CI run #85 on main (13 Dec 2026)',
    },
    'mobile-real-device-testing': {
        'date': '2026-12-08',
        'url': 'https://github.com/niranjankagri/mobile-real-device-testing/actions/runs/47605551182',
        'label': 'Scheduled CI run #25 on main (6 Dec 2026, Chrome mobile emulation)',
        'result_kind': 'Real-device run recorded in the repository; CI repeats the suite (13 tests) in Chrome mobile emulation',
    },
    'automation-coverage-quality-intelligence': {
        'date': '2026-12-01',
        'url': 'https://github.com/niranjankagri/automation-coverage-quality-intelligence/actions/runs/46595364196',
        'label': 'Collection run behind the live report',
        'result': 'Collected on 1 Dec 2026 from 33 public repositories (34 workflows, 80 jobs): the latest result of every suite passed, 4,812 of 4,812 verdicts (45 skipped). The nightly gate passed; readiness is at risk because of 25 flaky candidates and 4 incomplete collections in 7 days (all 4 recovered by a later complete run). The live smoke check on 1 Dec passed; the requirement catalog is synthetic.',
        'result_kind': 'Real collected CI history plus synthetic requirement catalogue',
        'alt': 'Screenshot of the live Quality Intelligence report on 1 Dec 2026: 4,857 latest results, 100 percent execution pass rate, 86 percent automation coverage of the synthetic sample catalog, two critical gaps and release readiness at risk',
        'description': 'A quality engineering platform that collects daily CI results from 33 public repositories and 80 workflow jobs and presents them as a live report: overview, test results, failures and stability, trends, and coverage of a synthetic requirement catalog, with release gates and a readiness scorecard. The original dashboard remains available.',
    },
    'mobile-test-automation-framework': {
        'date': '2026-12-17',
        'url': 'https://github.com/niranjankagri/mobile-test-automation-framework/actions/runs/49976137417',
        'label': 'Build #18 on main (17 Dec 2026)',
        'result': 'Build #18 (17 Dec 2026) compiles the code and passes 12/12 unit checks; CI does not run device tests. Earlier manual Android 15 emulator check: 1/1 passed. iOS has not been run.',
    },
    'java-selenium-testng-pom-framework': {
        'date': '2026-12-08',
        'url': 'https://github.com/niranjankagri/java-selenium-testng-pom-framework/actions/runs/47874010882',
        'label': 'Scheduled CI run #59 on main (7 Dec 2026)',
        'result': 'Scheduled run #59 (7 Dec 2026): 4 TestNG smoke tests passed in headless Chrome. Earlier manual evidence: the same checks passed on Chrome, Edge and Firefox.',
    },
    'cucumber-bdd-demo': {
        'date': '2026-12-08',
        'url': 'https://github.com/niranjankagri/cucumber-bdd-demo/actions/runs/47873989601',
        'label': 'Scheduled CI run #68 on main (7 Dec 2026)',
        'result': 'Scheduled run #68 (7 Dec 2026): 5 scenarios passed in headless Chrome. Earlier manual evidence: the same scenarios passed on Chrome, Edge and Firefox.',
    },
    'selenium-java-framework': {
        'date': '2026-12-13',
        'url': 'https://github.com/niranjankagri/selenium-java-framework/actions/runs/49079599333',
        'label': 'CI run #10 on main (13 Dec 2026)',
        'result': 'A frozen interview lab with runnable Selenium, TestNG and framework-design examples plus a question guide. CI run #10 (13 Dec 2026): 45 tests passed, the 40 Java coding examples (41 tests) and 4 OrangeHRM smoke tests in headless Chrome; the full 149-test suite depends on public practice sites and runs locally.',
    },
    'cucumber-java-framework': {
        'date': '2026-12-08',
        'url': 'https://github.com/niranjankagri/cucumber-java-framework/actions/runs/46936901918',
        'label': 'Scheduled CI run #25 on main (2 Dec 2026)',
        'result': 'Eight BDD scenarios with Cucumber and Selenium, with a self-contained HTML report.',
    },
    'api-automation': {
        'date': '2026-12-08',
        'url': 'https://github.com/niranjankagri/api-automation/actions/runs/46640609919',
        'label': 'Scheduled CI run #30 on main (1 Dec 2026)',
        'result': 'One end-to-end scenario traverses the user, posts and comments APIs; the repository is a learning example, not broad API coverage.',
    },
    'api-automation-framework': {
        'date': '2026-12-08',
        'url': 'https://github.com/niranjankagri/api-automation-framework/actions/runs/46843720117',
        'label': 'CI run #35 on main (2 Dec 2026)',
        'result': 'An earlier layered API framework retained to show its evolution across Extent, Allure and custom TestNG reports.',
    },
    'jsonplaceholder-auto': {
        'date': '2026-12-08',
        'url': 'https://github.com/niranjankagri/jsonplaceholder-auto/actions/runs/46934212211',
        'label': 'Scheduled CI run #29 on main (2 Dec 2026)',
        'result': 'The original API automation example retained as a learning lab; it uses Hamcrest matchers and an Extent report.',
    },
}

FEATURED_ORDER = (
    'enterprise-test-automation-framework',
    'playwright-typescript-framework',
    'automation-coverage-quality-intelligence',
    'appium-framework',
    'k6-performance-testing',
    'ai-assisted-test-automation',
)
FEATURED_IDS = set(FEATURED_ORDER)

# Opens the live dashboard while the free server runs, shows a saved copy of the report while it is down
LIVE_DASHBOARD = 'https://niranjankagri.github.io/automation-coverage-quality-intelligence'
# Headline figures of the live report, read from its API (/api/report/overview, /api/summary,
# /api/readiness) on 1 Dec 2026. A dated snapshot: the live report changes every day.
QI_REPORT_SNAPSHOT = {
    'date': '2026-12-01',
    'repositories': 33,
    'results': 4857,
    'tiles': [
        ('passed', 'Execution pass rate', '100%', '4,812 of 4,812 verdicts passed; 45 skipped not counted', '#/results'),
        ('accent', 'Automation coverage', '86%', '37 of 43 test cases in the synthetic sample catalog automated', '#/coverage'),
        ('failed', 'Critical gaps', '2', 'critical requirements without an automated test', '#/coverage?show=gaps'),
        ('warning', 'Release readiness', 'At risk', 'gate passed; 25 flaky candidates and 4 incomplete collections in 7 days', '#/overview?panel=readiness'),
    ],
}
PROJECTS_URL = 'https://niranjankagri.github.io/projects.html'

# Role views highlight work without removing any item from the project collection.
ROLE_VIEWS = {
    'senior-sdet': {
        'label': 'Senior SDET',
        'summary': 'Hands-on framework engineering across API, browser, mobile, performance and quality tooling.',
        'skills': ['Framework design', 'API testing', 'Browser automation', 'Test data isolation', 'CI evidence'],
        'projects': ['enterprise-test-automation-framework', 'playwright-typescript-framework',
                     'playwright-framework', 'python-pytest-framework', 'appium-framework',
                     'k6-performance-testing'],
        'impact': '12+ years across software engineering and QA, including automation of 84% of one regulated product release test scope.',
    },
    'qa-lead': {
        'label': 'QA Lead',
        'summary': 'Team leadership, test strategy, traceability, defect triage and evidence-based release sign-off.',
        'skills': ['Test strategy', 'Requirements traceability', 'Release readiness', 'Team leadership', 'Risk evidence'],
        'projects': ['automation-coverage-quality-intelligence', 'enterprise-test-automation-framework',
                     'robot-framework-automation', 'k6-performance-testing', 'mobile-real-device-testing'],
        'impact': 'Led and mentored four QA engineers and owned test strategy, traceability, defect triage and release sign-off.',
    },
    'automation-architect': {
        'label': 'Automation Architect',
        'summary': 'Layered test platforms, reusable interfaces, parallel execution, CI gates and actionable reporting.',
        'skills': ['Layered architecture', 'Parallel execution', 'CI/CD', 'Reporting', 'Contract testing'],
        'projects': ['enterprise-test-automation-framework', 'automation-coverage-quality-intelligence',
                     'playwright-typescript-framework', 'pact-contract-testing', 'jenkins-kubernetes-pipeline'],
        'impact': 'Portfolio examples document framework boundaries, execution tradeoffs and the evidence each automation layer produces.',
    },
}

# Problem-led paths reuse the same project records as cards, comparison and case studies.
EXPLORATION_FOCUSES = {
    'maintainable-automation': {
        'label': 'Build maintainable automation',
        'summary': 'Compare layered frameworks, reusable page objects, typed API clients and test-owned data.',
        'experience': 'Built a hybrid Selenium WebDriver framework and progressed through software engineering and architecture roles at bebo Technologies.',
        'projects': ['enterprise-test-automation-framework', 'playwright-typescript-framework',
                     'playwright-framework', 'python-pytest-framework', 'cypress-typescript-framework',
                     'design-patterns-test-framework'],
    },
    'release-quality': {
        'label': 'Investigate release quality',
        'summary': 'Trace requirements to tests, inspect execution evidence and see how incomplete or failed gates are reported.',
        'experience': 'Lead a four-person QA team and own test strategy, requirements traceability, defect triage and release sign-off.',
        'projects': ['automation-coverage-quality-intelligence', 'enterprise-test-automation-framework',
                     'robot-framework-automation', 'integration-testing-testcontainers'],
    },
    'browser-device-testing': {
        'label': 'Test across browsers and devices',
        'summary': 'Explore cross-engine web checks, responsive behavior, Android automation and real-device coverage.',
        'experience': 'Built browser automation across Selenium and Playwright; mobile and device projects in this portfolio are identified as demonstrations.',
        'projects': ['playwright-typescript-framework', 'playwright-framework', 'python-pytest-framework',
                     'appium-framework', 'mobile-real-device-testing', 'mobile-test-automation-framework'],
    },
    'performance-bottlenecks': {
        'label': 'Find performance bottlenecks',
        'summary': 'Inspect workload models, latency thresholds, load evidence and the limits of a demo-shop measurement.',
        'experience': 'Designed rfswarm benchmarks with real browser sessions, up to 135 concurrent users and 1,400+ seeded accounts; used them to flag response-time drift of 10% or more.',
        'projects': ['k6-performance-testing', 'gatling-performance-testing', 'jmeter-performance-testing', 'enterprise-test-automation-framework'],
    },
    'ai-testing': {
        'label': 'Evaluate AI-assisted testing',
        'summary': 'Review test-generation and evaluation harnesses, including sample and replay evidence without live-model claims.',
        'experience': 'Use Claude for test design and test-data suggestions with human review; portfolio CI examples label hand-written samples and replay runs.',
        'projects': ['ai-assisted-test-automation', 'llm-feature-testing'],
    },
    'qa-strategy': {
        'label': 'Lead QA strategy',
        'summary': 'See how team leadership, traceability, risk-based coverage and evidence support release decisions.',
        'experience': 'Led and mentored four QA engineers and owned test strategy, requirements traceability, defect triage and release sign-off.',
        'projects': ['automation-coverage-quality-intelligence', 'enterprise-test-automation-framework',
                     'robot-framework-automation', 'k6-performance-testing', 'mobile-real-device-testing'],
    },
}

# Project-card reporting links are static examples; labels identify their format without
# implying that the screenshot is a live report or a current run.
REPORT_LABELS = {
    'enterprise-test-automation-framework': 'Allure report overview screenshot',
    'playwright-typescript-framework': 'Playwright HTML report overview screenshot',
    'playwright-framework': 'Playwright test report screenshot',
    'appium-framework': 'Custom HTML test report screenshot',
    'robot-framework-automation': 'Robot Framework execution report screenshot',
    'python-pytest-framework': 'pytest and Playwright report screenshot',
    'k6-performance-testing': 'k6 performance dashboard screenshot',
    'cypress-typescript-framework': 'Mochawesome HTML report screenshot',
    'pact-contract-testing': 'Pact verification evidence screenshot',
    'jenkins-kubernetes-pipeline': 'Jenkins pipeline evidence screenshot',
    'ai-assisted-test-automation': 'Test-generation pipeline diagram',
    'llm-feature-testing': 'LLM evaluation report screenshot',
    'accessibility-visual-testing': 'Accessibility and visual-diff report screenshot',
    'security-testing-zap': 'OWASP ZAP scan report screenshot',
    'integration-testing-testcontainers': 'Integration test report screenshot',
    'wiremock-api-mocking': 'Test results by class',
    'healenium-self-healing-tests': 'Rejected heal screenshot',
    'rag-chatbot-quality-gate': 'API call screenshot',
    'bounded-testing-agent': 'Agent run report screenshot',
    'jmeter-performance-testing': 'Stress test chart',
    'postman-newman-api-testing': 'Newman HTML report screenshot',
    'ai-application-quality-testing': 'Weekly model run summary',
    'rag-agent-evals': 'Quality gate table',
    'java-version-features': 'HTML feature report screenshot',
    'chaos-resilience-testing': 'HTML chaos report screenshot',
    'software-supply-chain-security-testing': 'CI gate summary screenshot',
    'opentelemetry-observability-testing': 'Jaeger trace screenshot',
    'cv-job-search-engine': 'Results page screenshot',
    'pit-mutation-testing': 'PIT mutation report screenshot',
    'quicktheories-property-based-testing': 'README with the shrinking results table',
    'gatling-performance-testing': 'Gatling response-time chart screenshot',
    'design-patterns-test-framework': 'CI run screenshot',
    'pattern-shop-demo-app': 'Product list screenshot',
    'java-backend-development': 'Airbnb backend README',
    'mobile-real-device-testing': 'Real-device execution evidence screenshot',
    'automation-coverage-quality-intelligence': 'Live report screenshot',
    'mobile-test-automation-framework': 'Android test report screenshot',
    'java-selenium-testng-pom-framework': 'Selenium and TestNG report screenshot',
    'cucumber-bdd-demo': 'Cucumber execution report screenshot',
    'selenium-java-framework': 'Selenium interview-lab report screenshot',
    'cucumber-java-framework': 'Cucumber HTML report screenshot',
    'api-automation': 'Custom API test report screenshot',
    'api-automation-framework': 'API report-format comparison screenshot',
    'jsonplaceholder-auto': 'Extent API report screenshot',
}

# Concise, evidence-backed comparison facts used by the explorer. Rows deliberately
# say when a browser matrix is not part of the project (for example, API-only work).
COMPARISON_DETAILS = {
    'enterprise-test-automation-framework': ('UI, API, database, integration, end-to-end and unit tests', 'Chrome, Firefox, Edge and Docker Selenium Grid', 'Test-owned data, infrastructure-only retries, Allure evidence'),
    'playwright-typescript-framework': ('UI, API and network tests', 'Chromium, Firefox and WebKit', 'API login per test, zod response contracts, per-worker users'),
    'playwright-framework': ('UI, API and network tests', 'Chromium, Firefox and WebKit', 'Browser per thread, context per test, failure traces and videos'),
    'appium-framework': ('Android UI and device behavior', 'Android 15 emulator', 'Screen objects, state-aware waits, infrastructure-specific retries'),
    'robot-framework-automation': ('Browser UI and API tests', 'Chrome and Firefox', 'Robot resource page objects, API service objects, parallel pabot runs'),
    'python-pytest-framework': ('API, UI and hybrid API + UI tests', 'Chromium, Firefox and WebKit in CI', 'Typed API contracts, API login, per-test users'),
    'k6-performance-testing': ('HTTP smoke, load, stress, spike and soak tests', 'HTTP workload; no browser matrix', 'Endpoint SLO thresholds and open/closed workload models'),
    'cypress-typescript-framework': ('API, UI and component tests', 'Chrome, Firefox and Edge in CI', 'Network control, component mounting and zod contracts'),
    'pact-contract-testing': ('Consumer/provider contract verification over HTTP and events', 'No browser matrix; two TypeScript consumers and a Java provider', 'Pact V4 states, message contracts, broker verification and can-i-deploy'),
    'jenkins-kubernetes-pipeline': ('Pipeline smoke and API tests', 'kind Kubernetes cluster', 'Jenkins configured as code, isolated namespace per build, quality gate'),
    'ai-assisted-test-automation': ('Test-generation and triage harness; generated Playwright tests', 'CI replays hand-written samples; no live model result claimed', 'Rules, compilation and repeated-run gate before human review'),
    'llm-feature-testing': ('LLM evaluation harness and deterministic safety checks', 'CI replays hand-written samples; no live model result claimed', 'Calibrated judge beside deterministic checks; sensitive areas have explicit gates'),
    'accessibility-visual-testing': ('Accessibility, keyboard/focus and visual regression checks', 'Playwright browser matrix; see workflow evidence', 'axe-core plus checks axe cannot cover and zero-tolerance image comparisons'),
    'security-testing-zap': ('DAST scans and API access-control tests', 'Docker private network', 'Separate scanner findings from API-only authorization checks'),
    'wiremock-api-mocking': ('HTTP client integration tests against mocked third-party APIs', 'WireMock on local ports; no browser matrix', 'Stub objects, strict request matching, scenarios and fault injection'),
    'healenium-self-healing-tests': ('Browser journeys across two releases of a demo shop, unit tests of the healing rules', 'Headless Chrome; Healenium backend in Docker', 'Self-healing driver behind page objects, a clear-winner rule, reviewed heals and a review gate, control run without healing'),
    'rag-chatbot-quality-gate': ('HTTP contract, retrieval, answer, attack and latency checks, plus unit tests of every grader', 'Offline on every pull request; real local models weekly through Ollama', 'One set of case files and graders feeds DeepEval, Ragas and Promptfoo; the gate is configuration'),
    'bounded-testing-agent': ('Guardrail tests with a scripted model, app API and UI tests, replayed real-model agent runs', 'Headless Chromium; Ollama on the CI runner for the weekly model run', 'Tools behind an MCP server that enforces its own permissions; evidence check; record and replay'),
    'jmeter-performance-testing': ('HTTP smoke, load, stress and spike tests; unit tests of the API and the SLO gate', 'HTTP workload; no browser matrix', 'One data-driven plan, transaction controllers, SLO gate as code, overselling check'),
    'postman-newman-api-testing': ('API functional, contract and security regression tests, k6 smoke', 'HTTP API; no browser matrix', 'Checks on every response, request chaining, CSV data rows, OpenAPI validation of every response'),
    'ai-application-quality-testing': ('Retrieval benchmarks, indirect-injection defences, deterministic and local-model evals and a red team', 'Offline on every push; real local models weekly through Ollama', 'Deterministic assertions first, a local rubric grader, every red-team fail graded twice'),
    'rag-agent-evals': ('RAG, robustness, security and agent evals; guardrail tests; unit tests of every grader', 'Offline; no model and no browser', 'Versioned case files, graders independent of how an answer was made, strict expected failures, gate as configuration'),
    'java-version-features': ('One test per Java feature, 8 to 27, plus runtime defaults read from the JVM', 'Temurin JDK 8, 11, 17, 21, 25 and 27 through Maven toolchains', 'A tagged test per feature, a JUnit extension logging each run with its JDK, a generated HTML report'),
    'software-supply-chain-security-testing': ('SBOM checks, a two-scanner vulnerability gate, image hardening checks, verification of signed build provenance, a reproducible build, and admission control in a cluster', 'Docker images built in GitHub Actions, scanners as pinned containers, GHCR, a kind cluster with Kyverno', 'Adapters per tool, policy as data with expiring waivers, recorded real output as fixtures, one claim per negative case'),
    'opentelemetry-observability-testing': ('Traces, metrics, correlated logs and sensitive data per user journey, checked against a contract', 'Five small Flask and Python services and an OpenTelemetry Collector in Docker Compose; Jaeger, Prometheus and Loki on the healthy run', 'Expected signals as data, one function per check, defects as small subclasses, services stopped before the telemetry is read'),
    'cv-job-search-engine': ('CV parsing, board adapters, every scoring rule, the controller flow, and the whole page in a browser', 'Chromium on desktop and a phone profile, the main paths in Firefox and WebKit; public job board APIs, recorded for tests and checked live weekly', 'Strategy rules and readers, a source factory, an observer store, injected services, test data builders and page objects'),
    'chaos-resilience-testing': ('Behaviour of a checkout service while its payment provider, inventory service or database is slow or gone', 'Spring Boot 4 on Java 25, PostgreSQL and Toxiproxy in Testcontainers, fakes in the test JVM', 'Bounded fault scenarios under steady load, hypotheses plus six data invariants, an HTML report per run'),
    'pit-mutation-testing': ('Unit tests measured by mutation testing', 'JVM unit tests; no browser matrix', 'Two suites with equal line coverage, boundary tables, exact assertions, 100% mutation gate'),
    'quicktheories-property-based-testing': ('Property-based and stateful unit tests', 'JVM unit tests; no browser matrix', 'Generated inputs, shrinking, oracles, round trips and a model check'),
    'gatling-performance-testing': ('HTTP smoke, load, capacity and workload-model tests', 'HTTP workload; no browser matrix', 'Endpoint objects, journeys, feeders and SLO assertions as a build gate'),
    'design-patterns-test-framework': ('UI, API adapter, data-source and framework unit tests', 'Selenium: Chrome, Firefox, Edge and Selenium Grid; Playwright: Chromium, Firefox and WebKit', 'Page Object, Factory, Strategy, Adapter and Observer; one Browser interface for two engines'),
    'pattern-shop-demo-app': ('Demo application: HTTP tests of its pages and APIs, and an image smoke test', 'No browser matrix; the frameworks that use it bring their own', 'One Docker image per CI job, data-testid hooks, the same catalog in three API formats'),
    'java-backend-development': ('Unit, slice and API tests per session; the Airbnb backend also on PostgreSQL in Docker and as a running image', 'JDK 17 and JDK 25 in CI; the Airbnb image smoke-tested in CI and on Render', 'One Maven module per session with code, a README per topic, one pull request per session'),
    'integration-testing-testcontainers': ('GraphQL, database and Kafka integration tests', 'PostgreSQL and Kafka containers', 'Real service dependencies, idempotency and dead-letter assertions'),
    'mobile-real-device-testing': ('Mobile web and native iOS tests', 'Real iPhone, Galaxy S24 and mobile emulation', 'Device minutes reserved for checks emulation cannot establish'),
    'automation-coverage-quality-intelligence': ('CLI, ingestion, traceability, history, gates, report and dashboard browser tests', 'Chromium, Firefox and WebKit browser tests; daily CI artifacts from 33 repositories', 'Typed common result model, SQLite history, incomplete gate exit code'),
    'mobile-test-automation-framework': ('Android run; iOS implementation documented but not run', 'Android 15 emulator', 'Platform layer with per-platform capabilities'),
    'java-selenium-testng-pom-framework': ('UI smoke checks', 'Chrome, Edge and Firefox (manual run)', 'Page objects, explicit waits and configurable headless execution'),
    'cucumber-bdd-demo': ('BDD UI scenarios', 'Chrome, Edge and Firefox (manual run)', 'Cucumber runners and separated framework layers'),
    'selenium-java-framework': ('Selenium and TestNG interview examples', 'See repository guide; no current browser matrix recorded', 'One runnable example per framework-design topic'),
    'cucumber-java-framework': ('BDD UI scenarios', 'See linked CI workflow evidence', 'Cucumber scenarios with a self-contained HTML report'),
    'api-automation': ('REST API end-to-end scenario', 'HTTP API; no browser matrix', 'One manager per API resource and a custom HTML report'),
    'api-automation-framework': ('REST API checks', 'HTTP API; no browser matrix', 'Same suite retained across Extent, Allure and custom TestNG reports'),
    'jsonplaceholder-auto': ('REST API checks', 'HTTP API; no browser matrix', 'Original API example with Hamcrest matchers and Extent report'),
}

COMPARISON_LIMITATIONS = {
    'enterprise-test-automation-framework': 'The demo application uses an in-memory H2 database and demo-grade security; it is not a production deployment.',
    'playwright-typescript-framework': 'The shared public demo shop can change or be unavailable; two form-login UI checks are skipped in CI when its bot check blocks them.',
    'playwright-framework': 'Evidence describes the public portfolio repository and its linked CI runs, not customer production impact.',
    'appium-framework': 'The verified run uses an Android emulator and a demo application; no real-device result is claimed.',
    'k6-performance-testing': 'The measured limit and load-shedding result apply to the repository demo shop and the linked stress-test profile.',
    'ai-assisted-test-automation': 'CI replays hand-written sample answers; no live model output or model-quality score is claimed.',
    'automation-coverage-quality-intelligence': 'The requirement catalog is synthetic; collected CI results are real. The shared dashboard account is documented in the case study.',
    'wiremock-api-mocking': 'The payment and shipping APIs are invented; a mock cannot notice a real API changing, which is what contract tests are for.',
    'healenium-self-healing-tests': 'The demo shop and its redesign are written for the project; healing quality on another application will differ, and reviewed heals still need fixing in the page objects.',
    'rag-chatbot-quality-gate': 'A lab: 44 cases and 19 sections; the required gate uses a generator that cannot invent, and the weekly small-model run is an indication, not a measurement.',
    'bounded-testing-agent': 'The app under test is small and written for the project; the recorded model is a 14b model on a CPU runner that passes 5 of 6 recorded runs, finds 9 of 15, 3 of 15 and 6 of 15 defects on three sets that were new to it and needs help from the code to report defects it has seen, so the replays show the guardrails, not a capable agent.',
    'jmeter-performance-testing': 'The API and its limit are built for the project, and JMeter thread groups are a closed model, so overload looks milder than it would with real public traffic.',
    'postman-newman-api-testing': 'The API is built for the project and the collection runs on localhost with one user at a time, which says nothing about load or real network behaviour.',
    'ai-application-quality-testing': 'Three knowledge-base articles and 48 labelled queries are a small lab; hybrid retrieval still misses most reworded questions (holdout Recall@1 0.361); the weekly 3b model on a CPU runner is an indication, not a measurement.',
    'rag-agent-evals': 'There is no language model, and the RAG cases were written from the documents the retriever was tuned on, so 100 % says it works on what it was built for, not that it generalises.',
    'java-version-features': 'A showcase, not a migration of a real code base; releases 12, 13, 18, 19 and 20 have no feature of their own in it yet, and the HTTP/3 test builds a client without a QUIC server.',
    'software-supply-chain-security-testing': 'SLSA Build L2, not L3; platform admins can still switch the cluster policy off; VEX covers whole packages, not single CVEs; the rebuild matches on linux/amd64 with Docker only.',
    'opentelemetry-observability-testing': 'Five small stand-in services with every trace sampled; the detectors know fixed forms such as card numbers, IBANs and API keys, not names or postal addresses; the pager and the ticket system are stand-ins.',
    'cv-job-search-engine': 'Eight free boards with open APIs, mostly remote, German, British and Swedish jobs, so nursing or trades CVs find few postings; LinkedIn and Indeed can only be linked to; the CV reader is rule-based, so unusual layouts need the profile corrected by hand; scanned PDFs cannot be read.',
    'chaos-resilience-testing': 'The dependencies are fakes in the test JVM, not real provider sandboxes; faults are injected in CI, not in production, and the load is 20 to 30 orders a second.',
    'pit-mutation-testing': 'A small pricing module written for the project; mutation scores of real code bases are lower and take longer to compute.',
    'quicktheories-property-based-testing': 'QuickTheories 0.26 is no longer maintained, and shrinking with mixed generators depends on the JDK (documented in the repository).',
    'gatling-performance-testing': 'Load generator and API share one machine; the numbers compare models and catch regressions, not the capacity of a real system.',
    'design-patterns-test-framework': 'The application under test is my own small demo shop; the patterns are shown at framework scale, not on a large product.',
    'pattern-shop-demo-app': 'A deliberately small demo app: in-memory sessions, no database; the hosted copy is on a free plan and sleeps when idle.',
    'java-backend-development': 'Course work: the projects are realistic but small, and the live Airbnb backend runs on a free plan (it sleeps when idle; the free database expires after 30 days unless upgraded).',
    'llm-feature-testing': 'CI uses hand-written examples with planted flaws; no live model pass rate is claimed.',
    'mobile-real-device-testing': 'The device matrix covers one iPhone and one Android phone; it is not a representative customer device matrix.',
}

ARCHITECTURE_PREVIEWS = {
    'enterprise-test-automation-framework': ('img/enterprise-architecture.svg', 'Architecture diagram of TestNG suites, framework layers, browsers, the demo shop, API, database and Allure evidence.'),
    'automation-coverage-quality-intelligence': ('https://raw.githubusercontent.com/niranjankagri/automation-coverage-quality-intelligence/main/docs/images/data-flow.svg', 'Architecture diagram showing result ingestion, traceability, history, gates and the dashboard.'),
}

CARD_PURPOSE = {
    'enterprise-test-automation-framework': 'One demo shop tested through browser, API, database and integration layers.',
    'playwright-typescript-framework': 'Typed UI and API checks for a shared demo shop across three browser engines.',
    'automation-coverage-quality-intelligence': 'A live report of daily CI results from 33 repositories, with coverage and release gates.',
    'appium-framework': 'Android checks with device-aware waits and preserved failure evidence.',
    'k6-performance-testing': 'Shop API load tests with endpoint service-level thresholds.',
    'ai-assisted-test-automation': 'A human-reviewed pipeline for drafting and triaging Playwright tests.',
}

# Captions describe the thumbnail itself, not the separately linked verification
# record. Unknown screenshot dates are stated explicitly rather than inferred.
FEATURED_PREVIEW_CAPTIONS = {
    'enterprise-test-automation-framework': ('Historical report', '7 Oct 2026 · separate local run; not the nightly evidence linked below.'),
    'playwright-typescript-framework': ('Playwright HTML report', 'Static screenshot from 10 Oct 2026; CI evidence checked 20 Oct 2026.'),
    'automation-coverage-quality-intelligence': ('Live report screenshot', 'Captured 1 Dec 2026 from the live report; the requirement catalog is synthetic.'),
    'appium-framework': ('Android test report', 'Historical emulator run from 12 Oct 2026; workflow checked 20 Oct 2026.'),
    'k6-performance-testing': ('k6 dashboard screenshot', 'Demo-shop stress run from 13 Oct 2026; scope is the linked workload profile.'),
    'ai-assisted-test-automation': ('Pipeline architecture diagram', 'Static architecture diagram; capture date unknown.'),
}

CARD_RESULTS = {
    'enterprise-test-automation-framework': '19 Nov 2026: 792 test executions passed (Chrome 246; Firefox, Edge and Selenium Grid 182 each).',
    'playwright-typescript-framework': '51 unique tests; 99 test executions per run across Chromium, Firefox, WebKit and visual checks.',
    'automation-coverage-quality-intelligence': 'Collected 1 Dec 2026: the live report covers 33 public repositories, latest results 4,812 of 4,812 passed.',
    'appium-framework': 'Run #7 passed 40 Android 15 emulator test executions; the repository has 40 TestNG methods and three known-bug checks.',
    'k6-performance-testing': 'Above ~90 orders/s checkout exceeded 3 s p95; after load shedding it stayed below 650 ms in the same profile.',
    'ai-assisted-test-automation': 'CI replayed hand-written samples; no live model result is claimed.',
}


def normalise_project(source):
    """Return one complete record for page, card, evidence, and filter generation."""
    project = dict(source)
    repo = project['repo']
    evidence = EVIDENCE_BY_REPO.get(repo, {})
    page_slug = project.get('page') or repo
    image = project.get('img') or IMAGE_BY_REPO.get(repo, 'api')
    description = evidence.get('description') or project.get('text') or 'Project history and setup are available in the repository README.'
    result = evidence.get('result') or project.get('fact') or description
    workflow_url = f'https://github.com/niranjankagri/{repo}/actions/workflows/{project["wf"]}' if project.get('wf') else ''
    evidence_date = evidence.get('date', '')
    result_kind = evidence.get('result_kind', 'Historical repository or workflow evidence')
    if evidence_date:
        try:
            if (date.today() - date.fromisoformat(evidence_date)).days > 30:
                result_kind += ' · older evidence; recheck the linked source'
        except ValueError:
            pass
    original_text = project.get('text') or description
    short_purpose = CARD_PURPOSE.get(repo) or original_text.split('. ', 1)[0].rstrip('.')
    if len(short_purpose) > 145:
        short_purpose = short_purpose[:142].rsplit(' ', 1)[0].rstrip(' ,;:') + '…'
    comparison = COMPARISON_DETAILS[repo]
    roles = [role_id for role_id, role in ROLE_VIEWS.items() if repo in role['projects']]
    architecture_preview = ARCHITECTURE_PREVIEWS.get(repo, ('', ''))
    return {
        **project,
        'id': repo,
        'page': page_slug,
        'title': project['title'],
        'category': CATEGORY_BY_REPO[repo],
        'technologies': project.get('tags', []),
        'description': description,
        'short_purpose': short_purpose,
        'result': result,
        'card_result': CARD_RESULTS.get(repo, result),
        'result_kind': result_kind,
        'image': image,
        'preview_caption': FEATURED_PREVIEW_CAPTIONS.get(repo, ''),
        'alt': evidence.get('alt') or project.get('alt') or f'{project["title"]} project evidence',
        'evidence_date': evidence_date,
        'evidence_url': evidence.get('url') or f'https://github.com/niranjankagri/{repo}#readme',
        'evidence_label': evidence.get('label', 'Repository documentation and workflow records'),
        'workflow_url': workflow_url,
        'workflow_file': project.get('wf', ''),
        'workflow_name': project.get('wfname') or ('GitHub Actions workflow' if project.get('wf') else 'No automated workflow'),
        'source_url': f'https://github.com/niranjankagri/{repo}',
        'readme_url': f'https://github.com/niranjankagri/{repo}#readme',
        'report_url': f'https://github.com/niranjankagri/{repo}/blob/main/{project.get("report", "README.md")}',
        'report_label': REPORT_LABELS.get(repo, 'Static project evidence image'),
        'live_demo': LIVE_DASHBOARD if repo == 'automation-coverage-quality-intelligence' else '',
        'featured': repo in FEATURED_IDS,
        'project_kind': 'Featured project' if repo in FEATURED_IDS else ('Learning lab' if 'Learning Labs' in CATEGORY_BY_REPO[repo] else 'Project'),
        'roles': roles,
        'focuses': [focus_id for focus_id, focus in EXPLORATION_FOCUSES.items() if repo in focus['projects']],
        'comparison_layers': comparison[0],
        'comparison_targets': comparison[1],
        'comparison_approach': comparison[2],
        'comparison_limits': COMPARISON_LIMITATIONS.get(
            repo, 'The evidence is limited to the public repository and linked run; it does not establish customer production impact.'),
        'architecture_preview': architecture_preview[0],
        'architecture_preview_alt': architecture_preview[1],
    }


PROJECTS = [normalise_project(p) for p in [*FEATURED, *MORE]]
PROJECT_BY_ID = {p['id']: p for p in PROJECTS}
PROJECT_BY_PAGE = {p['page']: p for p in PROJECTS}
FEATURED_PROJECTS = [PROJECT_BY_ID[project_id] for project_id in FEATURED_ORDER]
