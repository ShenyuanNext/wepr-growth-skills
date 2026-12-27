"""Offline reporting guardrails for paired ranks and sampled AI citations."""
import json
import sys
from pathlib import Path


def summarize(data):
    ranks, platforms = [], {}
    for pair in data["rank_pairs"]:
        a, b = pair["before"], pair["after"]
        gaps = [k for k in ("source", "query", "page", "market", "device")
                if not isinstance(a.get(k), str) or not a[k].strip() or a[k] != b.get(k)]
        if any(r.get("complete") is not True for r in (a, b)):
            gaps.append("incomplete")
        if any(type(r.get("position")) not in (int, float)
               or not 1 <= r["position"] < float("inf") for r in (a, b)):
            gaps.append("position")
        ranks.append({"query": a.get("query"), "page": a.get("page"),
                      "gain": None if gaps else round(a["position"] - b["position"], 3),
                      "excluded_for": gaps})
    for answer in data["answers"]:
        key = answer["platform"].strip()
        if not key:
            raise ValueError("missing platform")
        row = platforms.setdefault(key, dict(valid=0, cited=0, excluded=0))
        if answer.get("searched") is not True or type(answer.get("cited")) is not bool:
            row["excluded"] += 1
        else:
            row["valid"] += 1
            row["cited"] += int(answer["cited"])
    for row in platforms.values():
        row["rate"] = row["cited"] / row["valid"] if row["valid"] else None
    return {"rank_pairs": ranks, "platforms": platforms}


if __name__ == "__main__":
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(json.dumps(summarize(data), ensure_ascii=False, indent=2))
