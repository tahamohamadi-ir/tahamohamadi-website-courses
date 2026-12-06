# Source typography and release QA — pass 6 (2026-12-06)

Baseline 0e30078a92ef152cc0142d914075e5e15607beb0. CI 47681385939 passed with 41 tests; CMS preview 47681385931 HTTP 200 on all five bundles, with calculus 39 changed lessons and 20 new drafts. Dry run did not publish anything.

Source review: scanned all 142 locale lesson texts for paired math delimiters and balanced braces outside fences. The baseline had 682 matched math spans and no delimiter/brace issues under this lexical scan. This is not a KaTeX compile or proof of visual correctness. Added automated regression tests. Added Cauchy's mean value theorem proof from Rolle, a prerequisite for the finite-point L’Hôpital derivation; clarified selected Persian technical terms and precise arc-length notation, clarified spectral stability and surface orientation. No new lesson slugs or changed answer keys.

Browser acceptance: independent desktop/mobile and light/dark cases, actual resolved theme assertion, required slider existence and SVG redraw, no-JS fallback visibility and native exam quiz count. Script expects 142 HTTP and 74 browser cases. Not executed against the newly authored site; no browser or CMS write performed. Further manual typography/RTL review, screen-reader/contrast review, independent academic review and publishing authorization remain open.
