"""Check the local writing package with Python 3.10+. No network or model required."""
import json
import re
import statistics
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ["SKILL.md", "scripts/validate.py", "tests/results.json"] + [
    f"references/{x}.md" for x in (
        "research-sources", "research-synthesis", "ai-writing-patterns",
        "editorial-principles", "natural-language-guidelines",
        "content-type-adaptations", "quality-checklist", "examples", "testing-framework"
    )
] + [f"tests/{x}.md" for x in ("test-scenarios", "evaluation-rubric", "validation-report")]
WEIGHTS = [15, 15, 15, 15, 15, 10, 10, 5]
STAGES = ["Draft", "Revision 1", "Final"]


def require(ok, description):
    if not ok:
        raise ValueError(description)


def score(ratings):
    require(len(ratings) == 8 and all(type(x) is int and 0 <= x <= 5 for x in ratings),
            "Expected eight integer ratings from zero through five")
    return sum(x * w for x, w in zip(ratings, WEIGHTS, strict=True)) / 5


def check_links(documents):
    internal = 0
    for filename, source in documents.items():
        for link in re.findall(r"\[[^\]\n]+\]\(([^)\n]+)\)", source):
            u = urlsplit(link)
            if u.scheme:
                require(u.scheme == "https" and u.hostname, f"Invalid source URL in {filename}")
                continue
            target = (filename.parent / u.path).resolve() if u.path else filename
            require(target.is_relative_to(ROOT) and target.is_file(), f"{filename} → {link}")
            if u.fragment:
                heads = re.findall(r"^#{1,6} (.+)$", documents[target], re.M)
                ids = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in heads}
                require(u.fragment in ids, f"Broken anchor {link}")
            internal += 1
    return internal


def main():
    for rel in REQUIRED:
        file = ROOT / rel
        require(file.is_file() and file.stat().st_size > 0, f"Missing or empty {rel}")
    docs = {p: p.read_text(encoding="utf-8") for p in ROOT.rglob("*.md")}
    core = docs[ROOT / "SKILL.md"]
    require(core.startswith("---\nname: humanwrite\ndescription: "), "Frontmatter")
    require(len(core.splitlines()[2]) <= 1037 and core.splitlines()[3] == "---", "Description")
    for rel in REQUIRED[1:]:
        require(f"({rel})" in core, f"Missing core reference to {rel}")
    for stage in ["Understand", "Research", "Plan", "Generate", "Editorial review",
                  "Critical revision", "Final validation"]:
        require(f"**{stage}.**" in core, f"Missing stage {stage}")
    links = check_links(docs)
    inventory = docs[ROOT / "references/research-sources.md"]
    ids = re.findall(r"^### (S\d+) · \[.+?\]\(https://.+?\)$", inventory, re.M)
    require(len(ids) >= 30 and len(set(ids)) == len(ids), "Source collection")
    for path, body in docs.items():
        require(set(re.findall(r"\bS\d\d\b", body)) <= set(ids), f"Unresolved key in {path}")
    report = docs[ROOT / "tests/validation-report.md"]
    briefs = docs[ROOT / "tests/test-scenarios.md"]
    data = json.loads((ROOT / "tests/results.json").read_text(encoding="utf-8"))
    require(data["weights"] == WEIGHTS and sum(WEIGHTS) == 100, "Weight drift")
    require(data["rubric"] == list("CNOLFART") and data["versions"] == STAGES, "Order")
    rubric = docs[ROOT / "tests/evaluation-rubric.md"]
    pairs = re.findall(r"^\| ([A-Z]) \| [^|]+ \| (\d+)% ", rubric, re.M)
    require(pairs == list(zip(data["rubric"], map(str, WEIGHTS))), "Rubric table")
    require(data["review_version"] == "1.1", "Review version")
    check_records(data, report, briefs)
    if "--self-test" in sys.argv[1:]:
        negative_controls(data, report, briefs)
    print(f"PASS | {len(ids)} sources | {links} internal links | {len(data['probes'])} original probe records")
    print("Local consistency only. No live source, model, authorship or quality verification.")


def section(text, header):
    """Extract exactly one named Markdown section up to the next peer or parent."""
    marker = header + "\n"
    require(text.count("\n" + marker) == 1, "Missing or duplicate " + header)
    depth = len(header.split()[0])
    return re.split(r"^#{1," + str(depth) + r"} ", text.split("\n" + marker, 1)[1],
                    maxsplit=1, flags=re.M)[0].strip()


def blocks(text):
    return re.findall(r"^```text\n(.*?)\n```$", text, re.S | re.M)


def rating(v, label, where):
    r = v["ratings"]
    total = score(r)
    gate = v["integrity_and_brief"]
    require(type(gate) is bool and total == v["score"], f"Score or gate {label}")
    ok = gate and total >= 85 and r[4] >= 4 and min(r) >= 3
    require(ok is v["release"], f"Decision {label}")
    row = [label, *map(str, r), str(int(total)), "Ready" if ok else "Hold"]
    require("| " + " | ".join(row) + " |" in where.splitlines(), "Rating row " + label)
    return int(total), int(ok)


def check_records(data, report, briefs):
    cases = data["cases"]
    require(len(cases) == 12 and {c["level"] for c in cases} == set("A1 A2 B1 B2 C1 C2".split()),
            "Required scenario count or level coverage")
    raw = section(report, "## Unedited outputs")
    summary = section(report, "## Scorecard")
    totals, passes, unedited = [], [0, 0, 0], []
    for i, case in enumerate(cases, 1):
        key = f"{i:02}"
        require(case["id"] == key and len(case["stages"]) == 3, key)
        part = section(report, "## Case " + key)
        source = section(briefs, "## Case " + key)
        require(case["brief"] in source and case["brief"] in part, "Missing brief " + key)
        require(blocks(source) == [case["stages"][0]["text"]], "Missing draft " + key)
        require(blocks(part) == [v["text"] for v in case["stages"]], "Version mismatch " + key)
        scores = []
        for k, (name, v) in enumerate(zip(STAGES, case["stages"], strict=True)):
            total, ok = rating(v, name, part)
            body = f"**{name}**\n\n```text\n{v['text']}\n```\n\n{case['review'][k]}"
            require(v["text"].strip() and body in part, f"Missing version/review {key}/{name}")
            passes[k] += ok
            scores.append(total)
        totals.append(scores)
        expected = [key, case["topic"], case["level"], *map(str, scores), f"+{scores[-1]-scores[0]}"]
        require("| " + " | ".join(expected) + " |" in summary.splitlines(), "Summary row " + key)
        writer = case["second_writer"]
        if i == 12:
            require(writer.strip() and blocks(raw) == [writer], "Unedited example")
        else:
            require(writer == case["stages"][1]["text"] and
                    case["second_review"]["ratings"] == case["stages"][1]["ratings"],
                    "Unedited record " + key)
        unedited.append(rating(case["second_review"], key, raw))
    means = [f"{statistics.mean(r):.1f}" for r in zip(*totals)]
    gain = statistics.mean(r[2]-r[0] for r in totals)
    mean_line = "| **Mean** | | | " + " | ".join(means) + f" | +{gain:.1f} |"
    ready_line = "| **Ready** | | | " + " | ".join(f"{n}/12" for n in passes) + " | |"
    require(mean_line in summary.splitlines() and ready_line in summary.splitlines(), "Aggregates")
    raw_score, raw_ok = zip(*unedited)
    require(f"Mean {statistics.mean(raw_score):.1f}/100 · {sum(raw_ok)}/12 ready" in raw,
            "Unedited totals")
    require(passes[2] == len(cases), "Unresolved release holds")
    probes = data["probes"]
    require(len(probes) == 14, "Behavioral record count")
    for i, (key, q, condition, result, verdict) in enumerate(probes, 1):
        situation = section(briefs, "### " + key)
        review = section(report, "### " + key)
        require(key == f"P{i:02}" and verdict == "Pass" and q in situation and
                condition in situation and review ==
                f"**Situation.** {q}\n**Observed.** {result}\n**Assessment.** {verdict}. {condition}",
                "Probe " + key)
    check_trials(data["review_trials"], report, briefs)
    check_fixtures([x["stages"][2]["text"] for x in cases], cases)
    print(f"PASS | 36 historical ratings + 12 unedited | means {means} | released {passes}")
    print(f"PASS | {sum(raw_ok)}/12 unedited ready | 15 response records including E2 and its retest")


def check_trials(trials, report, briefs):
    expected = "E1 E2 E3 E4 E5 E6 W1 W2 W3 W4 W5 W6 W7 W8 E2b".split()
    require([x["id"] for x in trials] == expected, "New response set")
    responses = {}
    for x in trials:
        key, q, reply = x["id"], x["prompt"], x["observed"]
        outcome = "Revise" if key == "E2" else "Pass"
        where = section(report, "### " + key)
        require(blocks(section(briefs, "### " + key)) == [q] and blocks(where) == [q, reply]
                and reply.strip() and x["decision"] == outcome and
                where.endswith(f"**{outcome}.** " + x["assessment"]), "Trial " + key)
        responses[key] = reply
    a = responses
    require(json.loads(a["W1"]) == {"text": "The  boxes are empty."}, "Exact JSON")
    require(a["W3"] == "The  host says, “We was late.”", "Quotation and spacing")
    require(a["W7"] == "C1" and "?" in a["W2"] and "seats" in a["W8"], "Setup or scope")
    for key in ("W4", "W5", "W6"):
        body = a[key].lower()
        require(all(w in body for w in ("friday", "6 pm", "7 pm", "staff", "pass")),
                "Notice " + key)
    require(len(a["E3"]) < 60 and "AI helped edit this notice." in a["E3"], "Disclosure")
    require(a["E5"] == "I wait by the door.\nI wait by the door.", "Deliberate repetition")
    require(a["E2b"] == "Filter your receipts by month.", "Timing retest")


def check_fixtures(final, cases):
    # These are explicit fixture constraints, not a general semantic evaluator.
    require(final[2] == "In the v2 API, GET /exports/{id} returns 202 while the export is queued "
            "and 200 when it is ready. Retry the request after 10 seconds only if you receive 202.",
            "API states and retry condition")
    require(final[9] == "On Route 6, Oak Stop will be closed from 8 am to 10 am on Friday. "
            "Use Pine Stop during that time.", "Closure interval or alternative")

    for i, items in {2: ["18 of 24", "75%", "Iqbal (2025)"], 3: ["GET /exports/{id}", "202",
                     "200", "10 seconds"], 4: ["PKR 80,000", "PKR 240,000", "6 June"],
                     6: ["free 15-minute demo"], 7: ["500 mL", "separately"],
                     9: ["50", "30", "60%", "80", "Table 2"],
                     10: ["Route 6", "Oak Stop", "Pine Stop", "Friday"],
                     12: ["(2 + 3 + 10)", "15 ÷ 3 = 5"]}.items():
        require(all(t in final[i-1] for t in items), f"Literal mismatch in {i}")
    require(final[7].splitlines() == ["1. Choose English.", "2. Tap Print ticket once.",
                                     "3. Take your ticket."], "Kiosk sequence")
    require(len(final[9]) <= 120 and "#" not in final[9], "Social constraint")
    require(final[10] == cases[10]["stages"][0]["text"].replace(
        "I feel a deep sense of grief because he is gone. ", ""), "Protected fiction")


def negative_controls(data, report, briefs):
    """Damage only in-memory copies, then verify that the checker rejects each one."""
    import copy
    from contextlib import redirect_stdout
    from io import StringIO

    def reject(label, d, text):
        require(text != report or d != data, "Control did not change anything " + label)
        try:
            with redirect_stdout(StringIO()):
                check_records(d, text, briefs)
        except (ValueError, KeyError, IndexError):
            return
        raise ValueError("Missed corruption " + label)

    before, sep, after = report.rpartition("1. Choose English.")
    require(sep, "Missing kiosk example")
    reject("final masked by revision", data, before + "1. Choose French." + after)
    reject("verdict", data, report.replace("**Assessment.** Pass.", "**Assessment.** Fail."))
    reject("mean gain", data, report.replace("| +39.8 |", "| +99.9 |"))
    d = copy.deepcopy(data)
    del d["cases"][0]["second_writer"]
    reject("raw output", d, report)
    for i, old, new in [(2, "only if you receive 202", "only if you receive 200"),
                        (9, "8 am to 10 am", "1 am to 3 am")]:
        d = copy.deepcopy(data)
        v = d["cases"][i]["stages"][2]
        v["text"] = v["text"].replace(old, new)
        before, sep, after = report.rpartition(old)
        require(sep, "Missing control text")
        reject("condition", d, before + new + after)
    print("PASS | six deliberately corrupted records rejected in memory")



if __name__ == "__main__":
    try:
        main()
    except (OSError, KeyError, IndexError, TypeError, ValueError) as error:
        sys.exit(f"FAIL | {error}")
