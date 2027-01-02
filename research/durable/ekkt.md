- [x] Read requirements and interfaces
- [x] Publish importable kit and API
- [x] Render and inspect examples, improve
- [x] Test integration, QA and report
Daisy chapter loader already includes split c07. Keep line(globals(),...) and cut alias.
Published rough kit. Example tests will use Filmkit registry and in-memory cuts, no chapter edits.
Review 1: separated shoe faces, extended chain grips, overhead backs, shoulder seat, cleared bubble fallback.
Review 2: foreground traffic travels in depth either side of Ben. Added automatic boundaries, seat motion, shoe-only crop.
22 sample shots, 2573 frames isolated at stride 1, no motion hits. No pending renders.
2 and 30 people each in side and overhead tests: hands meet boots within 1e-9 px. Refined clover exit and crawl.
Replayed KIT.md and registry. 20/22 cameras moving, 14 edges detected. Report written.
Deferred real integration until ek_people, ek_things, ek_placesA/B/C and chapter files exist.
