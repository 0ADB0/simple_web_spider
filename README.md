## Description

This script is a foundational "Reconnaissance" (Recon) tool for the initial phase of a web penetration test. It functions as a simple "Web Spider" or "Crawler."

While Project 18 (Web Scraper) extracted the human-readable *text* of links, this project (Project 19) extracts the *destination* (`href` attribute) of those links. This is a critical distinction, as it allows an operator to discover the full "attack surface" (all reachable pages) of a target domain.

The spider crawls a single target URL, extracts all links, and then "cleans" and "filters" them to produce two lists:
1.  **Internal Links:** All unique URLs that belong to the *same domain* as the target (These are the new "Targets" for scanning).
2.  **External Links:** All unique URLs that lead to *outside* domains (Considered "Noise").

## A Note on My Learning Process (Protocol v3.0)

This is the second project I have built from the ground up using my "Protocol v3.0" (The Engineer's Gauntlet) learning model.

Following the "blueprint" (technical specs) from my AI Coach, I wrote the initial `v1.0` code myself. This first draft contained several critical, real-world "Mühendislik" (v2.0) bugs:
1.  **`AttributeError` (Bug #1):** I mistook the link attribute `href` for `link` (`.get('link')`).
2.  **`AttributeError` (Bug #2):** I initialized my storage as a `tuple` (`()`) instead of a `set` (`set()`), which broke the `.add()` method.
3.  **`AttributeError` (Bug #3):** I used `import urllib` instead of the correct `from urllib.parse import urljoin, urlparse`.

I actively debugged and corrected these "ateşleme teklemesi" (misfire) bugs, which was a core part of the "Protokol v3.0" learning process.

## Core Features (The "Aşırı Profesyonel" (v2.0) Logic)

* **HTTP Requests:** Uses `requests` with a `User-Agent` header to mimic a real browser and avoid simple anti-bot measures.
* **HTML Parsing:** Uses `BeautifulSoup` to find all `<a>` (anchor) tags in the document.
* **Link Normalization (The "Brain"):**
    * Uses **`urllib.parse.urljoin()`** to intelligently convert all "relative" links (e.g., `/artists.php`, `login.php`) into "absolute," fully-qualified URLs (e.g., `http://testphp.vulnweb.com/artists.php`).
* **Link Filtering (The "Security Guard"):**
    * Uses **`urllib.parse.urlparse()`** to extract the `netloc` (domain name) from both the target URL and the newly discovered link.
    * It compares the domains to precisely filter "Internal" (target) links from "External" (noise) links.
* **Unique Storage:**
    * Uses a **`set()`** data structure to store the discovered links. This automatically and efficiently ensures that the final list contains only unique (non-repeated) URLs.
* **Color-Coded Output:**
    * Uses `termcolor` to provide a clean, color-coded report that visually separates "Internal Targets" (Green) from "External Noise" (Red).

## How to Use

1.  **Prerequisites:** This tool requires several libraries.
    ```bash
    pip install requests beautifulsoup4 lxml termcolor
    ```

2.  **Run the Script:** The target URL (`http://testphp.vulnweb.com`) is currently hard-coded.
    ```bash
    python spider_v1.py
    ```

## Example Usage and Output

*(Testing against the intentionally vulnerable `testphp.vulnweb.com`)*
---Simple Web Crawler (v1.0) started--- [+] Found 20 total links on http://testphp.vulnweb.com

--- Found 18 INTERNAL Links (Targets) --- [TARGET] http://testphp.vulnweb.com/categories.php [TARGET] http://testphp.vulnweb.com/artists.php [TARGET] http://testphp.vulnweb.com/AJAX/index.php [TARGET] http://testphp.vulnweb.com/guestbook.php [TARGET] http://testphp.vulnweb.com/cart.php [TARGET] http://testphp.vulnweb.com/index.php [TARGET] http://testphp.vulnweb.com/disclaimer.php [TARGET] http://testphp.vulnweb.com/search.php [TARGET] http://testphp.vulnweb.com/contact.php [TARGET] http://testphp.vulnweb.com/profile.php [TARGET] http://testphp.vulnweb.com/login.php [TARGET] http://testphp.vulnweb.com/Windows/ [TARGET] http://testphp.vulnweb.com/docs/ [TARGET] http://testphp.vulnweb.com/pictures/ [TARGET] http://testphp.vulnweb.com/stats/ [TARGET] http://testphp.vulnweb.com/about.php [TARGET] http://testphp.vulnweb.com/privacy.php [TARGET] http://testphp.vulnweb.com/signup.php Read more --- Found 2 EXTERNAL Links (Noise) --- [NOISE] http://www.acunetix.com [NOISE] http://www.vulnweb.com

---Crawling finished---

*(Note: The actual number of links found may vary slightly.)*

## Disclaimer

⚠️ **FOR EDUCATIONAL AND AUTHORIZED USE ONLY.** ⚠️

This tool is a proof-of-concept for reconnaissance. It should **NEVER** be used on any website or system without explicit, written permission from the owner. The default target `http://testphp.vulnweb.com` is a well-known, intentionally vulnerable website provided for the sole purpose of testing security tools.