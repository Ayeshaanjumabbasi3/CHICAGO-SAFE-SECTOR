# Actual execution evidence

PNG files are real Chromium screenshots from the existing app on4Dec2026. day4-pdf-first-page.png is rendered from the actual generated PDF using pdftoppm. browser_download.pdf/.json/.csv were downloaded through Streamlit buttons, not mocked responses. browser_results.json and responsive_results.json record execution; seven390px layouts had no document-level horizontal overflow. Some screenshot windows show only a viewport section, not an entire page. No fake screenshots were generated.

Automated test evidence is the real text log in reports/upgrade/day4_final_pytest.log. For a terminal screenshot, manually open that log and capture it; no terminal image is fabricated. Additional manual pass/fail steps are in FINAL_MANUAL_UI_CHECKLIST.md.
