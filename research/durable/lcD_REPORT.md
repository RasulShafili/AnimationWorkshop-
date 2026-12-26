# Lunchchef c07 and c08 • lcD
Created longform25/lunchchef/shots_c07.py and shots_c08.py.
Tracked individual shots in research/durable/lcD.md. No changes to shared code, script, configuration or voice files.
Filmkit discovers both files. From the workspace root, to rebuild these chapters only
    export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1; ulimit -v 1500000
    longform25/pipeline/fk longform25/lunchchef qa --shots c07 c08 --stride 1 --workers 1
    free -m && longform25/pipeline/fk longform25/lunchchef render --shots c07 c08 --workers 1

64 cuts (34 + 30), 6,738 rendered JPEG frames in out/frames. One render worker.
Used Filmkit aligned line words and local shot time. Both bites continue through their reaction cuts.
Kept g2 and g3 in single shots per lead. Rosie uses the aligned mouth and bubble over two angles.
Reviewed three frames per cut with the spoken words, 16 seven-frame motion strips and rendered fk sheet --shots c07 c08 -n 3.
Rechecked six visible Ben shots for dry eyes and both Rosie speech angles after rerendering.
Use out/sheets/c07_r1_01.jpg for both updated angles. The complete sheet set was also refreshed.

## Lead review
c07_n3 phone portrait follows CALL. No cold bowl beside the phone. Hall is sparse.
c07_n6 Ben crosses in front of Rosie's legs. Limited heel clearance in the side view.
c07_n7 dinner push is a short reach. c07_n9 cake is already on the table, no separate knife pass.
c07_n10–11 use shared slice bites, no fork choreography. c07_n12 uses low tracks.
c08_n1 baby is a stylised bib portrait. c08_n6 SALT reveal and folder close use simplified movement.
c08_n7 plaque and bag stand in for packing the apron. Frank is seen in Grubb's hands.
c08_g2/g3 and n8 omit separate nose touch, clasp, photo tuck and orders business.
c08_n9 spoon contact is a hand insert. The bus covers the change to Ben alone.
c08_n10 ends with the recipe book on the steel counter. No Sunday poster.
No real-time audio review, assembly, package or full-film QA. No memes in these chapters.
Final post-render stride-one QA passed 13 scoped batches with zero unwaived hits. Exceptions and reasons in both chapter files.
