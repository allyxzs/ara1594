
"""Witness statement organizer core."""
from datetime import date
DEMO={"statements":[
 {"witness":"Ana Ribeiro","date":"2026-03-02","time":"09:10","event":"gate opened","note":"Saw the gate open","signed":True},
 {"witness":"Bruno Costa","date":"2026-03-02","time":"09:55","event":"gate opened","note":"Heard the gate later","signed":True},
 {"witness":"Ana Ribeiro","date":"2026-03-03","time":"14:00","event":"document delivered","note":"Envelope handed over","signed":True},
 {"witness":"Carla Nunes","date":"2026-03-05","time":"11:30","event":"meeting","note":"Present at meeting","signed":False},
 {"witness":"Bruno Costa","date":"2026-03-08","time":"16:20","event":"photo taken","note":"Photo of the yard","signed":True},
 {"witness":"Carla Nunes","date":"2026-03-12","time":"10:00","event":"follow-up call","note":"Call summary","signed":True}]}
def _mins(t):
 h,m=t.split(":");return int(h)*60+int(m)
def analyze(data):
 items=sorted(data.get("statements",[]),key=lambda x:(x["date"],x["time"],x["witness"]))
 timeline=[];prev=None
 for it in items:
  d=date.fromisoformat(it["date"]);gap=0 if prev is None else (d-prev).days;prev=d
  timeline.append({**it,"gap_days_from_previous":gap})
 by_event={}
 for it in items:by_event.setdefault(it["event"],[]).append(it)
 conflicts=[]
 for ev,group in sorted(by_event.items()):
  times=[_mins(g["time"]) for g in group if g["date"]==group[0]["date"]]
  if len(group)>1 and times and max(times)-min(times)>30:
   conflicts.append({"event":ev,"date":group[0]["date"],"spread_minutes":max(times)-min(times),"witnesses":sorted({g["witness"] for g in group})})
 witnesses=sorted({i["witness"] for i in items});signed=sum(1 for i in items if i.get("signed"))
 return {"total":len(items),"witnesses":witnesses,"witness_count":len(witnesses),"signed":signed,"unsigned":len(items)-signed,
 "completeness_pct":round(100*signed/len(items),1) if items else 0,"conflicts":conflicts,"conflict_count":len(conflicts),"timeline":timeline}
def metrics(r):return [("statements",r["total"]),("witnesses",r["witness_count"]),("signed",r["signed"]),("conflicts",r["conflict_count"])]
