"""Generate the index and per-question notes from the curated local catalog."""

import json
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    inventory = json.loads((root / "inventory.json").read_text())
    catalog = json.loads((root / "catalog.json").read_text())
    provenance = json.loads((root / "provenance.json").read_text())
    manifest = []
    rows = ["# Agoda all-time question index", "",
            "| ID | Question | Difficulty | Primary solution |",
            "|---|---|---|---|"]
    for problem_id, title, slug, difficulty in inventory["problems"]:
        details = catalog[str(problem_id)]
        folder = root / "problems" / f"{problem_id:04d}-{slug}"
        accepted = provenance["accepted"].get(str(problem_id))
        language = accepted[3] if accepted else "Python3"
        solution = folder / ("solution.cpp" if language == "C++" else "solution.py")
        if not solution.is_file():
            raise FileNotFoundError(solution)
        source = f"https://leetcode.com/problems/{slug}/"
        origin = "User accepted" if accepted else "Original implementation"
        lines = [
            f"# {problem_id}. {title}", "",
            f"**Difficulty:** {difficulty}. [Original problem]({source}).",
            "**Contract below is a paraphrase of the page read in signed-in Chrome.**",
            "", "## Input and output", "", details["contract"],
            f"Entry point: `{details['method']}`. Inputs are shown in the examples; "
            "output is the result unless explicitly in-place.",
            "", "## Constraints and variants", "", details["constraints"],
            "", "## Examples and edge cases", "",
        ]
        for args, expected in details["cases"]:
            if expected == "valid":
                expected_text = "any valid rearrangement"
            else:
                expected_text = f"`{json.dumps(expected)}`"
            lines.append(f"- Arguments `{json.dumps(args)}` -> {expected_text}.")
        lines.extend(["", "## Primary solution", "", f"**{origin}; {language}.**"])
        submission_url = None
        if accepted:
            submission_id, submitted, passed, _ = accepted
            submission_url = source + f"submissions/{submission_id}/"
            lines.append(f"[Accepted submission]({submission_url}), displayed date/time "
                         f"`{submitted}` (page timezone unspecified); Chrome confirmed "
                         f"**{passed}/{passed} testcases passed**.")
            lines.append("Existing source content is preserved, including comments; "
                         "rendered line numbers were removed and a final newline added.")
        else:
            lines.append("Written for this collection after inspecting the live contract. "
                         "Not submitted to LeetCode and not claimed as previously accepted.")
        lines.extend(["", details["approach"], "", details["complexity"],
                      "", f"Source file: [{solution.name}]({solution.name})."])
        note = provenance["notes"].get(str(problem_id))
        if note:
            lines.extend(["", "## Important note", "", note])
        lines.extend(["", "## Validation", "",
                      "See the collection's `validation.json` for local results. "
                      "Historical LeetCode acceptance and local testing are separate evidence.", ""])
        (folder / "question.md").write_text("\n".join(lines))
        entry = {
            "id": problem_id, "title": title, "slug": slug, "difficulty": difficulty,
            "url": source, "description_access": "full", "language": language,
            "provenance": origin, "previously_solved": bool(accepted),
            "submission_url": submission_url,
            "path": str(folder.relative_to(root)),
            "solution": str(solution.relative_to(root)),
            "captured": inventory["captured"],
        }
        if accepted:
            entry.update(submitted_at_displayed=accepted[1],
                         historical_tests_passed=accepted[2])
        manifest.append(entry)
        relative = folder.relative_to(root).as_posix()
        rows.append(f"| {problem_id} | [{title}]({relative}/question.md) | "
                    f"{difficulty} | {origin}, {language} |")
    if len(manifest) != 35 or sum(p["previously_solved"] for p in manifest) != 23:
        raise ValueError("The collection does not match the verified company inventory.")
    (root / "manifest.json").write_text(json.dumps({
        "source": inventory["source"], "captured": inventory["captured"],
        "total": len(manifest), "user_accepted": 23, "original": 12,
        "coverage_gaps": [], "problems": manifest,
    }, indent=2) + "\n")
    (root / "INDEX.md").write_text("\n".join(rows) + "\n")
    print(f"Generated {len(manifest)} question notes and index.")


if __name__ == "__main__":
    main()
