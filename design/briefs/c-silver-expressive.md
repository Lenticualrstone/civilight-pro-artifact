# 시안 브리프 · `c-silver-expressive` (은빛 표현)

Build design draft **`c-silver-expressive` (은빛 표현)** for Civilight Pro.

Read first, all in this repo: `AGENTS.md`, `docs/00-scope.md`, `docs/01-design-brief.md` (your spec — sections 4–7 define postures, the 5 screens, your direction and the deliverable), `research/google-ai-era-identity-m3-expressive.md`, `research/oc-wiki-and-namu.md`, `tokens/dist/civilight-default.theme.json` (merged default theme; the editable modules live in `tokens/themes/civilight-default/`, see `tokens/README.md`).

**Direction:** Material 3 Expressive at full strength. Character avatars framed in MaterialShapes (cookie, clover, circle) that morph on selection and mode switch; floating toolbar; emphasized type; metallic silver surfaces. The most expressive of the three, but key actions keep labels and familiar patterns. Provide both light and dark.

**Must show** (per the brief):
- cover / unfolded / tabletop postures
- the 5 screens: home·library·archive (dock on cover, side panel on unfolded), chat scenario editor, node mind map + node-view file explorer, wiki card list + detail, settings > theme
- light/dark toggle

**Editor specifics:**
- all blocks aligned to the same side (no left/right bubbles)
- dialogue = avatar + name + text; direction/scene = text-only blocks told apart by shape
- composer with 3 modes 대사 / 지침 / 장면
- character icon in the attach slot, opening a speaker picker
- swiping or long-pressing a block moves its text into the composer in an editing state

Use original fictional sample content only. Do not look at or borrow from the older `Lenticualrstone/civilight` repo. UI text in Korean.

**First:** the user must be able to *see* the draft, and cloud sessions cannot report back. If a Claude artifacts server is available in your session (tools named like `publish_version` / `guide`), call its `guide` with intent `design` before writing, and publish `index.html` as a design artifact as soon as a first full version exists; republish after major changes.

Also handle both width classes of the unfolded screen (Medium 600–839dp and Expanded ≥840dp), see brief section 4.

**Deliverable** (done = all pushed):
- `design/c-silver-expressive/index.html` — one self-contained HTML file (inline CSS/SVG/JS; web fonts allowed), with controls for posture, screen and light/dark; interactions working where feasible
- `design/c-silver-expressive/README.md` — intent, proposed hex values, M3 components used, how it differs from the other two directions, open issues
- `tokens/themes/c-silver-expressive.json` if your colours differ from the default (same format)
- `logs/sessions/2026-12-07-design-c-silver-expressive.md` — session log (request / done / decisions / open)
- the README's first line states the design artifact link, or `artifact: not available` if no artifacts tool existed
- commit on branch `design/c-silver-expressive` and push it; never push to `main`; no personal data
