# Accessibility and bilingual presentation / دسترس‌پذیری و نمایش دوزبانه

Target **WCAG 2.2 AA** as an engineering and editorial goal, not a self-certified claim.

## Visuals, widgets, and 3D scenes

- **Distinct `alt` vs `caption`:**
  - `alt` describes what is *visually shown* so a reader using a screen reader or text-only view gets the same structural information (example: *"Graph of $y=\sqrt{x-a}$ starting at $(a,0)$ and rising gently to the right, with a marked starting point on the horizontal axis."*).
  - `caption` guides exploration or highlights the takeaway (example: *"Drag $a$ left and right to see how the domain boundary shifts along the $x$-axis."*).
  - Never copy `caption` into `alt`, and never copy surrounding lesson prose verbatim into either field.
- **No color-only encoding:** Pair color with labels, line styles (solid vs dashed), shapes, or explicit text in `diagram`, `chart`, `scene`, `plot`, and `brainmap`.
- **Reduced motion & static fallbacks:** Every animated `scene` must define a meaningful `still` frame; every interactive `brainmap` (`explode`, `flow`, `measure`, `model3d`), `planes3d`, or `pylab` block must remain understandable from its static view, expected values, and text explanation when JavaScript or motion is disabled.
- **Network & lightweight 3D budget:** Any 3D asset or interactive widget added to the platform must respect narrow-bandwidth connections (~58 KB per response chunk, lazy-loaded on demand, zero heavy monolithic runtime bundles).

## Bilingual RTL/LTR and mathematical typography

- Preserve clean **RTL Persian** flow alongside **LTR mathematics, code, and English terms**.
- Always wrap inline English words or phrases inside Persian prose with `:en[…]` so punctuation and bidirectional ordering stay intact.
- Keep all mathematical expressions, superscripts, roots, inequalities, and logic operators inside KaTeX (`$…$` / `$$…$$`); never leave bare Unicode symbols (`√`, `x²`, `≤`, `≥`, `∧`, `∨`) in prose, and never place Persian characters inside `$…$`.
- Use standard Persian half-spaces (ZWNJ: `می‌شود`, `ماتریس‌ها`, `به‌دست`).

## Verification

- Test representative rendered pages in both `fa` and `en`, light and dark themes, desktop and narrow mobile viewports, at 200% zoom, and using keyboard-only navigation (Tab/Enter/Arrow controls on quizzes, sliders, and expandable boxes).
- Check for horizontal overflow in tables, wide equations, and diagrams. Record and track defects; do not claim conformance from automated CI alone.
