"""Validate recorded real-output reviews; never render, inspect or promote media."""
import argparse
import hashlib
import json
from pathlib import Path

WEIGHTS={"action":25,"camera":20,"identity":15,"space":15,"impact":10,"vfx":10,"audio":5}
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def gate(candidate_hash,baseline_hash,required,reviews):
    errors=[]; scores=[]
    if candidate_hash==baseline_hash: errors.append("Candidate identical to baseline")
    if not required or len(set(required))!=len(required): errors.append("Invalid required case IDs")
    for case in required:
        pair={}
        for role,sha in (("baseline",baseline_hash),("candidate",candidate_hash)):
            matches=[r for r in reviews if r.get("case_id")==case and r.get("role")==role]
            if len(matches)!=1:
                errors.append(f"{case}/{role}: exactly one review required");continue
            r=matches[0]
            if r.get("skill_sha256")!=sha or r.get("source")!="rendered_video" or not all(isinstance(r.get(k),str) and r[k].strip() for k in ("reviewer","media_id","generator","settings_id")):
                errors.append(f"{case}/{role}: missing or mismatched provenance");continue
            defects=r.get("critical_defects")
            ratings=r.get("ratings")
            if not isinstance(defects,list) or not isinstance(ratings,dict) or set(ratings)!=set(WEIGHTS) or any(type(v) not in (int,float) or not 0<=v<=100 for v in ratings.values()):
                errors.append(f"{case}/{role}: invalid ratings or defects");continue
            score=sum(ratings[k]*w/100 for k,w in WEIGHTS.items())
            pair[role]=(score,r)
            if role=="candidate" and (defects or score<85): errors.append(f"{case}: candidate fails quality gate")
        if len(pair)==2:
            b,br=pair["baseline"];c,cr=pair["candidate"]
            if br["settings_id"]!=cr["settings_id"] or br["generator"]!=cr["generator"] or br["media_id"]==cr["media_id"]:
                errors.append(f"{case}: incomparable renders")
            if c<b or any(cr["ratings"][k]<br["ratings"][k]-5 for k in WEIGHTS):
                errors.append(f"{case}: regression")
            scores.append({"case_id":case,"baseline":b,"candidate":c})
    return {"eligible_for_manual_release":not errors,"errors":errors,"scores":scores,"note":"Validates submitted review records, not video content or reviewer truthfulness."}

def main():
    p=argparse.ArgumentParser()
    for name in ("baseline","candidate","reviews","required","output"):p.add_argument("--"+name,type=Path,required=True)
    a=p.parse_args()
    if a.output.exists():p.error("Refusing to overwrite report")
    report=gate(digest(a.candidate),digest(a.baseline),json.loads(a.required.read_text(encoding="utf-8")),json.loads(a.reviews.read_text(encoding="utf-8")))
    with a.output.open("x",encoding="utf-8") as f:json.dump(report,f,ensure_ascii=False,indent=2)
    print(json.dumps(report,ensure_ascii=False,indent=2))
    return 0 if report["eligible_for_manual_release"] else 1
if __name__=="__main__":raise SystemExit(main())
