# EK8 delivery

Ready for lead review in longform25/enemyking/shots_c07b.py.
51 unique shots from c07_n13 through c07_m3, 4,632 frames, longest 4.6 s.
Only other workspace files are research/durable/ek8.md and this report.
No shared kit edits. Chapter discovery is automatic.

Example from workspace root, using the serial preview path

    export FK_WORKERS=2 PYTHONPATH=longform25/pipeline
    ulimit -v 1500000
    python3 -c "from filmkit import film,core; film.load('longform25/enemyking'); s=next(s for s in core.registry().shots if s.action=='c07_n23_a4'); core.render_frame((s.start+s.stop)//2,s).resize((960,540)).save('/tmp/ek8cart.jpg')"

The rope stays on Rufus after he lets go. The boy holds a loose loop.
The slide uses one absolute word clock across four cuts, including the SECOND Town.
The cart hops the lip, throws a sausage, then gets the last beat alone.
Used kit SHOE on the bank, near boot on, far boot gone. Water recolored locally.

Checks run with the memory cap
- fk longform25/enemyking qa --pending --stride 1 found no pending IDs.
- Called fk's filmkit.qa.main with --shots by exact ID and --stride 1 in batches.
  Used a serial jobs.run adapter to avoid forks. 51/51 passed with documented waivers.
  Waivers cover water and custom plank floors, current and belly sliding, continuous
  chain crops, uniforms, backward shouts, the Bo reframe and the solo cart ending.
- Ran python3 longform25/pipeline/dupshots.py longform25/enemyking.
  Zero repeated actions here. Last full check found five repeated TODOs elsewhere.
- Used core.render_frame directly for JPGs. Inspected all 51 beside words at
  12/50/92 percent, every midpoint at 672 px, and 22 eight-frame strips.
  Checked b2 and k4 again after grouping sentences. Rechecked the cart bounce.
  Temporary sheets /tmp/ek8proof*.jpg, ek8big*, ek8strip*, ek8speechproof*.
  QA summaries /tmp/ek8gate*.txt use zero-based half-open shot ranges.

Review points
- n19 uses the kit's simplified overhead figures. The two-sided tug is brief.
- n23 is a sample of the town. The moving chain intentionally cuts edge figures.
- n24 to n25 cuts from the heaps to the family already regrouping.
  n26 cuts directly to Mum on her knee. The kit fixes that composition.
- No full-speed playback, audio, render, assembly, package or upload.
  Final playback timing and the join into c08 remain for the lead.
