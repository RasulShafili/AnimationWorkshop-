# Lunchchef cast handoff

Ready for chapter integration in longform25/lunchchef.
lc_people.py registers 19 people including three existing lead IDs and 16 K.add roles.
Process-local drawing hooks handle wardrobe, actor details, hurt and numb.
lc_things.py supplies 20 props, 16 foods with bite states, steam and taste.
CAST.md lists keys, pose options, timing and anchors. Import lc_people in each worker.
The following three lines ran with a Cairo context c and local seconds t.

    import lc_people as C, lc_things as T
    r = T.carry(c,'BEN','spoon',640,860,t,version='kitchen')
    r2 = T.taste(c,'OMAR',1200,860,'sleepy',t,-1,kind='pancakes')

I generated and inspected assets/cast_{line,0,1,2,3,holds,inserts,food,steam,taste,seat}.jpg.
Fixed curl overlap, phone contrast, printing clearance, shears angle, shaft heights and toast grip.
Ran single-process PYTHONPATH=../pipeline python3 Cairo/PIL checks under ulimit -v 1500000.
A.check returned no hits on 40 hold samples and 304 standing/seated bite samples.
Compared Omar's freeze pixels across feelings and tested steam suppression on cake, slice and cold soup.
Both fk commands initially lacked film.toml. After it appeared I reran both with FK_WORKERS=2.
fk longform25/lunchchef qa --pending --stride 1 exited 0 with no pending shots.
fk longform25/lunchchef sheet exited 1 because out/global.json was absent.
No shot QA coverage yet. Timeline, chapter integration and full film renders remain with the lead.
Check final furniture contact, moving handoffs, label legibility and close crops in the actual shots.
The seated demo uses test furniture. The actor helper takes a seat mark and expects the set to supply furniture.
