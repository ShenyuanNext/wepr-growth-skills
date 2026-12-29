"""Convert selected narration ranges to an offline, hard-cut paper edit."""
import argparse
import csv
import json
import sys
from pathlib import Path


def stamp(ms):
    seconds, frac = divmod(ms, 1000)
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02}:{minutes:02}:{seconds:02}.{frac:03}"


def build(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("需要非空镜头数组")
    result = [["镜号","口播源","源入","源出","成片入","成片出","口播","画面类型","配画","证据","状态"]]
    cursor = 0
    for i, row in enumerate(rows, 1):
        source, a, b, line, kind, visual, proof = row
        if type(a) is not int or type(b) is not int or not 0 <= a < b:
            raise ValueError(f"镜头 {i} 时间无效")
        if kind not in ("真人","实拍","AI空镜","代码动效"):
            raise ValueError(f"镜头 {i} 类型无效")
        for val in (source, line, visual, proof):
            if not isinstance(val, str) or not val.strip() or val.lstrip().startswith(("=", "+", "-", "@")):
                raise ValueError(f"镜头 {i} 缺字段或存在表格公式风险")
        if kind == "AI空镜" and proof != "示意":
            raise ValueError("AI 空镜只能标为示意")
        end = cursor + b - a
        status = "待补证" if proof == "待补" or (kind == "实拍" and proof == "示意") else "待审片"
        result.append([i,source,stamp(a),stamp(b),stamp(cursor),stamp(end),line,kind,visual,proof,status])
        cursor = end
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    result = build(json.loads(args.input.read_text(encoding="utf-8")))
    if args.out:
        with args.out.open("x", encoding="utf-8-sig", newline="") as stream:
            csv.writer(stream).writerows(result)
    else:
        csv.writer(sys.stdout).writerows(result)
