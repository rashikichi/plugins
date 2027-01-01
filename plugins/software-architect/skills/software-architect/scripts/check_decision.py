#!/usr/bin/env python3
"""Check an architecture decision record without any model judgment.

Usage: python3 check_decision.py decision.json [--root DIR] [--run]

The same record and files always give the same report.
--root  folder that evidence paths are relative to (default: current folder)
--run   also run the record's command checks. Read those commands first.

Exit codes: 0 PASS, 1 FAIL, 2 FRAGILE, 3 unreadable record.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from statistics import median

LOW, HIGH = 1, 5
# How far a score can move, by the evidence behind it.
SLACK = {"file": 0, "command": 0, "url": 0, "reasoning": 1, "assumption": HIGH - LOW}
METHODS = ("workflow", "subagents", "alone")
COMMAND_TIMEOUT = 600
EPS = 1e-9


class BadRecord(Exception):
    """The record does not have the documented shape."""


def parse(data):
    """Validate the shape once, so the rest of the script can trust it."""
    def need(obj, key, kind, where):
        if not isinstance(obj, dict) or not isinstance(obj.get(key), kind) or obj[key] in ("", []):
            raise BadRecord(f"{where}: '{key}' is missing, empty, or the wrong type")
        return obj[key]

    need(data, "question", str, "record")
    if data.get("method") not in METHODS:
        raise BadRecord(f"method: must be one of {', '.join(METHODS)}")
    for group in ("constraints", "drivers", "options", "scores", "checks"):
        items = data.setdefault(group, [])
        if not isinstance(items, list) or not all(isinstance(i, dict) for i in items):
            raise BadRecord(f"{group}: must be a list of objects")
    for group in ("drivers", "options"):
        ids = [need(x, "id", str, group) for x in need(data, group, list, "record")]
        if len(set(ids)) != len(ids):
            raise BadRecord(f"{group}: ids must be unique")
    drivers = {d["id"] for d in data["drivers"]}
    options = {o["id"] for o in data["options"]}

    for d in data["drivers"]:
        need(d, "scenario", str, f"driver {d['id']}")
        need(d, "measure", str, f"driver {d['id']}")
    if sorted(str(d.get("rank")) for d in data["drivers"]) != sorted(str(i + 1) for i in range(len(drivers))):
        raise BadRecord("drivers: ranks must be 1, 2, 3 and so on, with no ties")

    constraints = {need(c, "id", str, "constraints") for c in data["constraints"]}
    for o in data["options"]:
        need(o, "name", str, f"option {o['id']}")
        if set(o.setdefault("violates", [])) - constraints:
            raise BadRecord(f"option {o['id']}: 'violates' names an unknown constraint")

    seen = set()
    for s in need(data, "scores", list, "record"):
        cell = (s.get("option"), s.get("driver"), need(s, "perspective", str, "scores"))
        if cell[0] not in options or cell[1] not in drivers:
            raise BadRecord(f"scores: unknown option or driver in {cell}")
        if cell in seen:
            raise BadRecord(f"scores: {cell} appears twice")
        seen.add(cell)
        if type(s.get("score")) is not int or not LOW <= s["score"] <= HIGH:
            raise BadRecord(f"scores: {cell} needs a whole number from {LOW} to {HIGH}")
        kind = need(need(s, "evidence", dict, str(cell)), "kind", str, str(cell))
        if kind not in SLACK:
            raise BadRecord(f"scores: {cell} has unknown evidence kind '{kind}'")
        for key in {"file": ("path", "quote"), "command": ("run", "output"), "url": ("url",)}.get(kind, ("note",)):
            need(s["evidence"], key, str, f"{cell} evidence")

    if need(data, "choice", str, "record") not in options:
        raise BadRecord("choice: not one of the options")
    for c in data["checks"]:
        if c.get("driver") not in drivers or not (c.get("run") or c.get("metric")):
            raise BadRecord("checks: each one needs a known 'driver' and a 'run' or a 'metric'")
    data.setdefault("reopenWhen", [])
    return data


def rank_weights(drivers):
    """Rank order centroid weights, so nobody has to invent percentages."""
    n = len(drivers)
    return {d["id"]: sum(1 / k for k in range(d["rank"], n + 1)) / n for d in drivers}


def totals(table, weights, options):
    return {o: sum(w * table[o, d] for d, w in weights.items()) for o in options}


def winners(total):
    best = max(total.values())
    return {o for o, t in total.items() if best - t < EPS}


def missing_evidence(score, root):
    ev = score["evidence"]
    if ev["kind"] != "file":
        return None
    root = root.resolve()
    path = (root / ev["path"]).resolve()
    if root not in path.parents or not path.is_file():
        return f"{ev['path']} is not a file under the root"
    squash = lambda text: " ".join(text.split())
    if squash(ev["quote"]) not in squash(path.read_text(encoding="utf-8", errors="replace")):
        return f"{ev['path']} does not contain the quoted text"
    return None


def check(rec, root):
    """Return (failures, doubts, report lines). Failures block, doubts need an answer."""
    fail, doubt, out = [], [], []
    names = {o["id"]: o["name"] for o in rec["options"]}
    drivers = sorted(rec["drivers"], key=lambda d: d["rank"])
    choice = rec["choice"]

    if not any(o.get("statusQuo") for o in rec["options"]):
        fail.append("No option is marked statusQuo. Include the one that changes the least.")
    viable = [o["id"] for o in rec["options"] if not o["violates"]]
    for o in rec["options"]:
        if o["violates"]:
            out.append(f"Eliminated: {o['name']} violates {', '.join(o['violates'])}.")
    if choice not in viable:
        fail.append(f"The choice violates a constraint: {names[choice]}.")
    if len(viable) < 2:
        fail.append("Fewer than two options meet the constraints, so nothing was compared.")

    for d in drivers:
        if not re.search(r"\d", d["measure"]):
            fail.append(f"Driver {d['id']} has no number in its measure.")
        if not any(c["driver"] == d["id"] for c in rec["checks"]):
            fail.append(f"Driver {d['id']} has no check.")
    if not any(re.search(r"\d", str(r)) for r in rec["reopenWhen"]):
        fail.append("No reopenWhen condition contains a number.")

    for s in rec["scores"]:
        problem = missing_evidence(s, root)
        if problem:
            fail.append(f"Evidence by {s['perspective']} for {s['option']}/{s['driver']}: {problem}.")

    if rec["method"] == "alone":
        doubt.append("One agent gave every perspective, so the scores are not independent.")

    cells = {}
    for s in rec["scores"]:
        cells.setdefault((s["option"], s["driver"]), []).append(s)
    for o in viable:
        for d in drivers:
            if len(cells.get((o, d["id"]), [])) < 2:
                fail.append(f"{o}/{d['id']} has fewer than two perspectives.")
    if choice not in viable or any((o, d["id"]) not in cells for o in viable for d in drivers):
        return fail, doubt, out

    table = {c: median(s["score"] for s in cells[c]) for c in cells}
    weights = rank_weights(drivers)
    total = totals(table, weights, viable)

    out += ["", "| Option | " + " | ".join(f"{d['id']} ({weights[d['id']]:.0%})" for d in drivers) + " | Total |",
            "|---" * (len(drivers) + 2) + "|"]
    for o in sorted(viable, key=lambda o: (-total[o], o)):
        mark = " (choice)" if o == choice else ""
        out.append(f"| {names[o]}{mark} | " + " | ".join(f"{table[o, d['id']]:g}" for d in drivers) + f" | {total[o]:.2f} |")
    out.append("")

    top = winners(total)
    if choice not in top:
        reason = rec.get("override")
        (doubt if reason else fail).append(
            f"The choice does not have the highest total. {', '.join(sorted(names[o] for o in top))} does."
            + (f" Override: {reason}" if reason else ""))
    elif len(top) > 1:
        doubt.append("The choice ties with " + ", ".join(sorted(names[o] for o in top - {choice})) + ".")

    for o in viable:
        pairs = [(table[o, d["id"]], table[choice, d["id"]]) for d in drivers]
        if all(a >= b for a, b in pairs) and any(a > b for a, b in pairs):
            fail.append(f"{names[o]} is at least as good on every driver and better on one.")

    for d in drivers:
        better = sorted(names[o] for o in viable if table[o, d["id"]] > table[choice, d["id"]])
        if better:
            out.append(f"Gives up: {d['id']}. Better there: {', '.join(better)}.")

    for (o, d), group in sorted(cells.items()):
        values = [s["score"] for s in group]
        if o in viable and max(values) - min(values) >= 2:
            out.append(f"Disagreement: {o}/{d} scored " + ", ".join(f"{s['perspective']} {s['score']}" for s in group) + ".")

    if top == {choice}:
        for a, b in zip(drivers, drivers[1:]):
            swapped = [dict(x, rank={a["id"]: b["rank"], b["id"]: a["rank"]}.get(x["id"], x["rank"])) for x in drivers]
            now = winners(totals(table, rank_weights(swapped), viable))
            if now != {choice}:
                doubt.append(f"Ranking {b['id']} above {a['id']} changes the result to {', '.join(sorted(names[o] for o in now))}.")
        for o in viable:
            for d in drivers:
                cell = (o, d["id"])
                # Move each judge's score against the choice as far as its evidence allows.
                sign = -1 if o == choice else 1
                moved = median(min(HIGH, max(LOW, s["score"] + sign * SLACK[s["evidence"]["kind"]])) for s in cells[cell])
                if winners(totals({**table, cell: moved}, weights, viable)) != {choice}:
                    doubt.append(f"Sensitive to {o}/{d['id']}: {table[cell]:g} could be {moved:g}, and then the choice no longer wins alone. Get evidence for it.")
    return fail, doubt, out


def run_checks(rec, root):
    fail, out = [], []
    for c in rec["checks"]:
        if not c.get("run"):
            out.append(f"Not run: {c['driver']} is watched by the metric '{c['metric']}'.")
            continue
        try:
            code = subprocess.run(c["run"], shell=True, cwd=root, timeout=COMMAND_TIMEOUT,
                                  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode
        except subprocess.TimeoutExpired:
            code = "timeout"
        out.append(f"Ran: {c['run']} (exit {code})")
        if code != 0:
            fail.append(f"The check for {c['driver']} failed: {c['run']}")
    return fail, out


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check an architecture decision record.")
    ap.add_argument("record")
    ap.add_argument("--root", default=".")
    ap.add_argument("--run", action="store_true", help="run the record's command checks")
    args = ap.parse_args(argv)
    root = Path(args.root)
    try:
        rec = parse(json.loads(Path(args.record).read_text(encoding="utf-8")))
    except (OSError, ValueError, BadRecord) as e:
        print(f"UNREADABLE: {e}")
        return 3
    fail, doubt, out = check(rec, root)
    if args.run:
        ran_fail, ran_out = run_checks(rec, root)
        fail += ran_fail
        out += ran_out
    verdict, code = ("FAIL", 1) if fail else ("FRAGILE", 2) if doubt else ("PASS", 0)
    print(f"{verdict}: {rec['question']}")
    print("\n".join(out))
    for title, items in (("Must fix", fail), ("Must answer", doubt)):
        if items:
            print(f"\n{title}:")
            print("\n".join(f"- {i}" for i in items))
    return code


if __name__ == "__main__":
    sys.exit(main())
