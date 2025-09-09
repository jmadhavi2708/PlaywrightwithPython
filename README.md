Playwright
npm version Chromium version Firefox version WebKit version Join Discord

Documentation | API reference
Playwright is a framework for Web Testing and Automation. It allows testing Chromium, Firefox and WebKit with a single API. Playwright is built to enable cross-browser web automation that is ever-green, capable, reliable and fast.

Linux	macOS	Windows
Chromium 141.0.7390.7	✅	✅	✅
WebKit 26.0	✅	✅	✅
Firefox 141.0	✅	✅	✅
Headless execution is supported for all browsers on all platforms. Check out system requirements for details.

Looking for Playwright for Python, .NET, or Java?

Installation
Playwright has its own test runner for end-to-end tests, we call it Playwright Test.

Using init command
The easiest way to get started with Playwright Test is to run the init command.

# Run from your project's root directory
npm init playwright@latest
# Or create a new project
npm init playwright@latest new-project
This will create a configuration file, optionally add examples, a GitHub Action workflow and a first test example.spec.ts. You can now jump directly to writing assertions section.

Manually
Add dependency and install browsers.

npm i -D @playwright/test
# install supported browsers
npx playwright install
You can optionally install only selected browsers, see install browsers for more details. Or you can install no browsers at all and use existing browser channels.

Getting started
API reference
