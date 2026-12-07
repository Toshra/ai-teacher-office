#!/usr/bin/env python3
"""CAPTION WORD DIFF — script-vs-caption completeness check for Lente videos.

Proves, word by word, that the delivered captions say everything the
narration script says — nothing silently dropped, nothing invented.

Usage:
  caption-word-diff.py <weekly-build-plan.json> <captions.srt> [prompts.txt]

  plan.json: the weekly build plan ({"plan": [...]}) whose entries carry
    offset (seconds), frames, kind ("narr" for narration segments) and
    aname (narration text file stem). Narration .txt files live in
    <plan_dir>/narration3 if present, else <plan_dir>/narration.
  captions.srt: the delivered caption file for the final MP4.
  prompts.txt (optional): one designed non-script caption line per line
    (e.g. on-screen recall prompts such as "Say the three readings from
    memory."). Words from these lines are excluded from the EXTRA count;
    they must be declared by the maker in the verification packet —
    undeclared extra caption words FAIL.

Method (proven in the 2026-12-03 cross-week caption audit, which found
96 dropped words across all 11 Science 8 Term 3 episodes):
  per narration segment, the script words (from the segment's .txt) are
  compared with the caption words in that segment's time window using
  difflib.SequenceMatcher (autojunk=False). A word missing from its own
  segment's captions is a defect even if the same word appears in a
  later segment — the caption at the moment the word is spoken lacks it.

Verdict: PASS iff missing == 0 and extra == 0 (after prompt exclusion).
Writes <captions>.diff.json beside the SRT and prints the same JSON.
Exit 0 on PASS, 1 on FAIL.
"""
import json
import os
import re
import sys
from collections import Counter
from difflib import SequenceMatcher

TOK = re.compile(r"[a-z0-9]+(?:['\-][a-z0-9]+)?")


def words(t):
    return TOK.findall(t.lower())


def parse_srt(path):
    cues = []
    raw = open(path, encoding="utf-8", errors="replace").read().strip()
    for block in re.split(r"\n\s*\n", raw):
        lines = [line for line in block.splitlines() if line.strip()]
        ti = [line for line in lines if "-->" in line]
        if not ti:
            continue
        m = re.match(r"(\d+):(\d+):(\d+)[,.](\d+)", ti[0].strip())
        if not m:
            continue
        cues.append((
            int(m.group(1)) * 3600 + int(m.group(2)) * 60
            + int(m.group(3)) + int(m.group(4)) / 1000.0,
            " ".join(
                line for line in lines
                if "-->" not in line and not line.strip().isdigit()),
        ))
    return cues


def main():
    if len(sys.argv) < 3:
        print("usage: caption-word-diff.py <plan.json> <captions.srt> "
              "[prompts.txt]", file=sys.stderr)
        return 2
    plan_path, srt_path = sys.argv[1], sys.argv[2]
    prompts_path = sys.argv[3] if len(sys.argv) > 3 else None

    plan_dir = os.path.dirname(os.path.abspath(plan_path))
    narr_dir = os.path.join(plan_dir, "narration3")
    if not os.path.isdir(narr_dir):
        narr_dir = os.path.join(plan_dir, "narration")
    plan = json.load(open(plan_path, encoding="utf-8"))["plan"]
    cues = parse_srt(srt_path)
    tot_end = max(p["offset"] + p["frames"] / 30.0 for p in plan)

    prompt_words = Counter()
    if prompts_path:
        for line in open(prompts_path, encoding="utf-8"):
            prompt_words.update(words(line))

    total_s, total_c = 0, 0
    total_missing, total_extra = 0, 0
    affected = []
    for idx, p in enumerate(plan):
        if p.get("kind") != "narr":
            continue
        start = p["offset"]
        end = plan[idx + 1]["offset"] if idx + 1 < len(plan) else tot_end
        aname = p["aname"]
        txt_path = os.path.join(
            narr_dir, aname if aname.endswith(".txt") else aname + ".txt")
        sw = words(open(txt_path, encoding="utf-8").read())
        cw = []
        for cs, ct in cues:
            if start - 0.05 <= cs < end - 0.05:
                cw.extend(words(ct))
        total_s += len(sw)
        total_c += len(cw)
        sm = SequenceMatcher(a=sw, b=cw, autojunk=False)
        missing_words, extra_words = [], []
        for tag, a1, a2, b1, b2 in sm.get_opcodes():
            if tag in ("delete", "replace"):
                missing_words.extend(sw[a1:a2])
            if tag in ("insert", "replace"):
                extra_words.extend(cw[b1:b2])
        # Declared prompt words are not extras: subtract them count-wise.
        if extra_words and prompt_words:
            remaining = []
            pool = prompt_words.copy()
            for w in extra_words:
                if pool.get(w, 0) > 0:
                    pool[w] -= 1
                else:
                    remaining.append(w)
            extra_words = remaining
        if missing_words or extra_words:
            affected.append({
                "segment": idx,
                "aname": aname,
                "missing": len(missing_words),
                "extra": len(extra_words),
                "missing_words": missing_words[:20],
                "extra_words": extra_words[:20],
            })
        total_missing += len(missing_words)
        total_extra += len(extra_words)

    verdict = "PASS" if (total_missing == 0 and total_extra == 0) else "FAIL"
    out = {
        "plan": plan_path,
        "captions": srt_path,
        "prompts": prompts_path,
        "verdict": verdict,
        "script_words": total_s,
        "caption_words": total_c,
        "missing": total_missing,
        "extra": total_extra,
        "affected_segments": affected,
    }
    print(json.dumps(out, indent=2))
    with open(srt_path + ".diff.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
