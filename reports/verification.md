# Delivery verification

Verified on 18 December 2026 using Python 3.12.10 on Windows.

## Data and reproducibility

- Retrieved the original UCI archive and verified both source CSV SHA-256 checksums.
- Rebuilt the pipeline from bundled raw files. The cleaned CSV, SQL results and preprocessing audit matched the previous build byte for byte.
- SQLite integrity check returned `ok`. The database holds 1,044 course records, with 395 Mathematics and 649 Portuguese records.
- Independent raw-CSV calculations agree with the API totals, grade means, absence means and pass percentages.
- Eight SQL queries executed successfully and match the saved results. Six real Matplotlib/Seaborn PNG figures are bundled and served by the backend.

## Automated checks

`python -m pytest -q` passed **24 tests**, including preprocessing edge cases, pass boundaries, category encoding, database constraints, parameterized search, filters, pagination, CSV exports, saved SQL results, all six chart routes and empty states.

The same 24 tests passed after extracting the ZIP into a fresh folder. An actual Waitress process started from that extracted folder and served a valid health response, the dashboard HTML and an attendance PNG over HTTP. Dependency resolution with `pip install --dry-run --ignore-installed -r requirements-dev.txt` completed successfully. The app was tested with the installed pinned direct dependencies and separately installed Waitress. A complete fresh virtual-environment installation was not performed.

One non-failing warning comes from Seaborn's internal use of a Matplotlib boxplot argument scheduled for future removal. It does not affect the delivered figures or passing checks.

## Browser review

The connected in-app browser showed the working local Waitress site. Desktop and 390px mobile layouts were visually inspected. Mobile page width stayed within the viewport. All six chart images loaded. Subject/school filtering, empty search results, SQL parameters, reset and animation pause worked. The real downloaded Mathematics/MS CSV independently contained exactly 46 matching records. No browser console errors were observed during review. Details are in `browser_checks.json`.

Standalone Playwright browser launch was unavailable on this host, so the connected browser provided visual and interaction evidence instead. No automated accessibility audit or complete cross-browser compatibility test is claimed.

## Presentation

All 13 slides were rendered and visually inspected. The PPTX package and layout checks passed, including the exact 16:9 canvas and Arial font policy. Four native editable charts passed their embedded-workbook range/cache checks. Three tables remain native editable tables. All 13 slides include source notes, and all four embedded workbooks contain source credits outside the plotted data ranges. The authoring tool also re-imported the candidate successfully.

The finalizer's hard-link publication step was unavailable on this host. After its checks, the independent package, layout and chart checks ran again and passed. The identical validated PPTX bytes were copied to the final destination and the hashes matched. Desktop PowerPoint was not used for a native open/edit test. Website animations remain in the web application; the presentation uses a static theme.

## Archive and limitations

The final ZIP contains the application source, raw and cleaned datasets, SQLite database, SQL files, six PNG charts, tests, documentation and PPTX. Cache directories and local runtime files are excluded. `MANIFEST.sha256` records all other included file hashes. ZIP CRC and manifest checks passed.

No public deployment URL is claimed. Render configuration and Docker instructions are included. Public hosting and Docker build/runtime were not executed. Team names, roll numbers and the instructor's Google Sheet link were unavailable. Replace placeholders and complete team registration before submission. The deadline year is assumed to be 2026 from the current request.
