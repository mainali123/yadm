---
name: cloak
description: "Controls and automates the Cloak stealth browser in either headless mode or full GUI browser mode. Activated when the user says 'cloak headless', 'Cloak browser', or requests web actions using Cloak."
metadata:
  icon: travel_explore
---

# Cloak Stealth Browser Skill

This skill governs how to run and automate the Cloak stealth browser (`cloakbrowser` / Chromium 146.0.7680.177 with antidetect and automation-hiding patches) in both **headless** and **headed GUI browser** modes.

## Trigger Routing

When the user gives a command containing:
* **"cloak headless"** (or requests background / headless scraping / automation): Follow [Headless Mode](#1-headless-mode-cloak-headless).
* **"Cloak browser"** (or requests visual browsing / interactive GUI window): Follow [Browser GUI Mode](#2-browser-gui-mode-cloak-browser).

---

## 1. Headless Mode ("cloak headless")

Run Cloak in headless mode without displaying a browser window to the user. Ideal for background scraping, automated testing, taking automated snapshots, and DOM inspections.

### A. T3 Code Preview MCP Tools
When performing browser tasks using T3 Code's built-in preview tools:
* Use `preview_open` with `open: false`:
  ```json
  {
    "url": "https://target-site.com",
    "open": false
  }
  ```
* Automate the page using `preview_navigate`, `preview_snapshot`, `preview_evaluate`, and `preview_act`.

### B. Command-Line / Terminal Execution
Execute commands directly in headless mode:
* Using the dedicated wrapper:
  ```bash
  cloak-headless "<url>"
  ```
* Or directly via `cloak`:
  ```bash
  cloak --headless "<url>"
  ```
* **HTML / DOM extraction**:
  ```bash
  cloak-headless --dump-dom "<url>"
  ```
* **Headless screenshots**:
  ```bash
  cloak-headless --screenshot="/path/to/screenshot.png" --window-size=1920,1080 "<url>"
  ```

### C. Chrome DevTools MCP (`chrome-devtools-mcp`)
When starting or using `chrome-devtools-mcp`:
* Pass `--headless` in addition to the executable path:
  ```bash
  npx -y chrome-devtools-mcp@latest --executablePath=/home/diwash/.local/bin/cloak --headless
  ```

### D. Playwright / Python Scripting
```python
from cloakbrowser import launch

browser = launch(headless=True)
page = browser.new_page()
page.goto("https://target-site.com")
print(page.title())
browser.close()
```

---

## 2. Browser GUI Mode ("Cloak browser")

Run Cloak as an interactive, visible GUI browser. Ideal when the user wants to see the page, interact manually, inspect visually, or navigate with extensions.

### A. T3 Code Preview MCP Tools
* Use `preview_open` with `open: true` (or leave default `open: true`) to display the preview tab visibly in T3 Code:
  ```json
  {
    "url": "https://target-site.com",
    "open": true
  }
  ```

### B. Launching Desktop GUI Window
Launch the full interactive Cloak browser window on the user's desktop:
* Using the dedicated wrapper:
  ```bash
  cloak-browser "<url>" &
  ```
* Or via `cloak`:
  ```bash
  cloak "<url>" &
  ```

### C. Playwright / Python Scripting (Headed)
```python
from cloakbrowser import launch

browser = launch(headless=False)
page = browser.new_page()
page.goto("https://target-site.com")
# Keep open for interaction
```

---

## Technical Details & Environment

* **Launcher Path**: `/home/diwash/.local/bin/cloak`
* **Headless Launcher**: `/home/diwash/.local/bin/cloak-headless`
* **GUI Launcher**: `/home/diwash/.local/bin/cloak-browser`
* **Binary Location**: `/home/diwash/.cloakbrowser/chromium-146.0.7680.177.5/chrome`
* **T3 Code Integration**: `/home/diwash/.t3/tools/chrome-headless-shell/linux64/154.0.8037.92/chrome-headless-shell` routes through `/home/diwash/.local/bin/cloak`.
* **Socket Path Safety**: `TMPDIR=/tmp` is enforced in all launchers to ensure Linux domain sockets never exceed the 108-character `UNIX_PATH_MAX` limit.
