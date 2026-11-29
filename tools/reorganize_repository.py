#!/usr/bin/env python3
"""Migrate the repository into a canonical topic-first DSA layout."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE_EXTENSIONS = {".py", ".cpp", ".js"}
DOCUMENT_EXTENSIONS = {".md"}
COMPANIES = {
    "agoda": "Agoda",
    "agoda1": "Agoda",
    "agoda2": "Agoda",
    "capitalone": "Capital One",
    "salesfoce": "Salesforce",
    "salesforce": "Salesforce",
    "ebay": "eBay",
}
COLLECTIONS = {"topfrequent": "Top Frequent"}
CATEGORY_NAMES = {
    "lc",
    "leetcode",
    "array",
    "arrays",
    "binary-search",
    "binarysearch",
    "bits",
    "design",
    "dfs",
    "dijkstra",
    "dp",
    "graph",
    "greedy",
    "heaps",
    "intervals",
    "knapsack",
    "lcs",
    "linkedlist",
    "maths",
    "prefix-sum",
    "queue",
    "recursion",
    "sliding-window",
    "stack",
    "string",
    "subset",
    "topological-sorting",
    "tree",
    "trie",
    "unbounded-knapsack",
    "union-find",
}
SLUG_ALIASES = {
    "count-1-bits": "number-of-1-bits",
    "counting-1-bits": "number-of-1-bits",
    "fruit-in-basket": "fruit-into-baskets",
    "fruit-in-baskets": "fruit-into-baskets",
    "koko-eating-bananas": "koko-eating-bananas",
    "max-product-subarray": "maximum-product-subarray",
    "maxsum-subarray": "maximum-subarray",
    "put-marbles-in-bag": "put-marbles-in-bags",
    "square-of-a-sorted-array": "squares-of-a-sorted-array",
}
CANONICAL_ID_OVERRIDES = {
    "course-schedule": 207,
    "fruit-into-baskets": 904,
    "koko-eating-bananas": 875,
    "longest-common-subsequence": 1143,
    "longest-repeating-character-replacement": 424,
    "meeting-rooms-2": 253,
    "put-marbles-in-bags": 2551,
}
TOKEN_FIXES = {
    "collission": "collision",
    "containter": "container",
    "flattern": "flatten",
    "limitor": "limiter",
    "mwwting": "meeting",
    "pallindrome": "palindrome",
    "pallindromic": "palindromic",
    "sagreggation": "segregation",
    "susoku": "sudoku",
    "virtical": "vertical",
}
PATTERN_SLUGS = {
    "0-1-knapsack",
    "gfg-subset-sum-problem",
    "longest-repeating-subsequence",
    "perfect-sum-problem",
    "rod-cutting",
    "subset-sum-problem",
}
TOPIC_PRIORITY = [
    "binary-search",
    "sliding-window",
    "intervals",
    "prefix-sum",
    "dynamic-programming",
    "backtracking",
    "graphs",
    "trees",
    "tries",
    "linked-lists",
    "stacks-queues",
    "heaps",
    "greedy",
    "bit-manipulation",
    "strings",
    "arrays",
    "math",
    "design",
    "miscellaneous",
]
POST_MIGRATION_GROUPS = [
    (
        "linked-lists",
        "0002-add-two-numbers",
        2,
        "add-two-numbers",
        ["linked-lists/0002-add-numbers", "linked-lists/0002-add-two-numbers"],
    ),
    (
        "arrays",
        "0011-container-with-most-water",
        11,
        "container-with-most-water",
        ["arrays/0002-pointers"],
    ),
    (
        "sliding-window",
        "0003-longest-substring-without-repeating-characters",
        3,
        "longest-substring-without-repeating-characters",
        [
            "strings/0003-longest-substring-without-repeating-characters",
            "sliding-window/0003-longest-string-without-repeating-characters",
        ],
    ),
    (
        "binary-search",
        "0004-median-of-two-sorted-arrays",
        4,
        "median-of-two-sorted-arrays",
        [
            "arrays/0004-median-of-two-sorted-arrays",
            "binary-search/0004-median-of-2-sorted-array",
            "binary-search/0004-median-of-2-sorted-arrays",
        ],
    ),
    (
        "arrays",
        "0015-3sum",
        15,
        "3sum",
        ["arrays/0015-3sum", "arrays/0015-three-sum"],
    ),
    (
        "stacks-queues",
        "0020-valid-parentheses",
        20,
        "valid-parentheses",
        ["stacks-queues/0020-valid-parentheses", "stacks-queues/0020-valid-parenthesis"],
    ),
    (
        "dynamic-programming",
        "0062-unique-paths",
        62,
        "unique-paths",
        ["dynamic-programming/0062-unique-path", "dynamic-programming/0062-unique-paths"],
    ),
    (
        "binary-search",
        "0074-search-a-2d-matrix",
        74,
        "search-a-2d-matrix",
        [
            "binary-search/0074-search-in-sorted-2-d-matrix",
            "binary-search/0074-search-insorted-2-d-matrix",
        ],
    ),
    (
        "trees",
        "0102-binary-tree-level-order-traversal",
        102,
        "binary-tree-level-order-traversal",
        [
            "trees/0102-binary-tree-level-order-traversal",
            "trees/0102-level-order-traversal",
        ],
    ),
    (
        "arrays",
        "0122-best-time-to-buy-and-sell-stock-ii",
        122,
        "best-time-to-buy-and-sell-stock-ii",
        ["arrays/0122-best-time-to-stock", "arrays/0122-buy-stell-stock-2"],
    ),
    (
        "trees",
        "0124-binary-tree-maximum-path-sum",
        124,
        "binary-tree-maximum-path-sum",
        [
            "trees/0124-binary-tree-max-sum-path",
            "trees/0124-binary-tree-maximum-path-sum",
        ],
    ),
    (
        "arrays",
        "0128-longest-consecutive-sequence",
        128,
        "longest-consecutive-sequence",
        [
            "arrays/0128-longest-consecutive-sequence",
            "arrays/0128-longest-consecutive-subsequence",
        ],
    ),
    (
        "tries",
        "0208-implement-trie-prefix-tree",
        208,
        "implement-trie-prefix-tree",
        ["trees/0208-implement-trie-prefix-tree", "tries/0208-implement-trie"],
    ),
    (
        "graphs",
        "0210-course-schedule-ii",
        210,
        "course-schedule-ii",
        ["graphs/0210-course-schedule-2", "graphs/0210-course-schedule-ii"],
    ),
    (
        "stacks-queues",
        "0227-basic-calculator-ii",
        227,
        "basic-calculator-ii",
        ["stacks-queues/0227-calculator", "stacks-queues/0227-calculator-2"],
    ),
    (
        "trees",
        "0230-kth-smallest-element-in-a-bst",
        230,
        "kth-smallest-element-in-a-bst",
        [
            "trees/0230-kth-smallest-element",
            "trees/0230-kth-smallest-element-in-a-bst",
        ],
    ),
    (
        "linked-lists",
        "0234-palindrome-linked-list",
        234,
        "palindrome-linked-list",
        [
            "linked-lists/0234-palindrome-linkedlist",
            "stacks-queues/0234-palindrome-linked-list",
        ],
    ),
    (
        "intervals",
        "0252-meeting-rooms",
        252,
        "meeting-rooms",
        ["intervals/0252-meeting-room1", "intervals/0252-meeting-rooms"],
    ),
    (
        "heaps",
        "0253-meeting-rooms-ii",
        253,
        "meeting-rooms-ii",
        ["heaps/0253-meeting-rooms-2", "intervals/0253-meeting-room-2"],
    ),
    (
        "graphs",
        "0261-graph-valid-tree",
        261,
        "graph-valid-tree",
        ["graphs/0261-validate-graph-is-tree", "trees/0261-graph-valid-tree"],
    ),
    (
        "graphs",
        "0323-number-of-connected-components-in-an-undirected-graph",
        323,
        "number-of-connected-components-in-an-undirected-graph",
        [
            "graphs/0323-number-of-connected-components-in-an-undirected-graph",
            "graphs/0323-number-of-connected-components-in-graph",
        ],
    ),
    (
        "arrays",
        "0350-intersection-of-two-arrays",
        350,
        "intersection-of-two-arrays",
        ["arrays/0350-intersection-of-array", "arrays/0350-intersection-of-arrays"],
    ),
    (
        "design",
        "0380-insert-delete-getrandom-o1",
        380,
        "insert-delete-getrandom-o1",
        ["design/0380-delete-insert-random", "design/0380-insert-delete-random"],
    ),
    (
        "dynamic-programming",
        "0518-coin-change-ii",
        518,
        "coin-change-ii",
        ["dynamic-programming/0518-coin-change-2", "dynamic-programming/0518-coin-change-ii"],
    ),
    (
        "strings",
        "1647-minimum-deletions-to-make-character-frequencies-unique",
        1647,
        "minimum-deletions-to-make-character-frequencies-unique",
        [
            "strings/1647-minimum-deletetions-for-unique",
            "strings/1647-minimumdeletionsforunique",
        ],
    ),
    (
        "prefix-sum",
        "2237-count-positions-on-street-with-required-brightness",
        2237,
        "count-positions-on-street-with-required-brightness",
        ["prefix-sum/2237-count-positions-on-street-with-required-brightness"],
    ),
]


@dataclass
class Entry:
    path: Path
    relative: str
    kind: str
    digest: str
    slug: str = ""
    problem_id: int | None = None
    topic: str = "miscellaneous"
    company: str | None = None
    collection: str | None = None
    difficulty: str = "Unknown"
    url: str | None = None


@dataclass
class Problem:
    slug: str
    entries: list[Entry] = field(default_factory=list)
    problem_id: int | None = None
    primary_topic: str = "miscellaneous"
    topics: list[str] = field(default_factory=list)
    companies: list[str] = field(default_factory=list)
    collections: list[str] = field(default_factory=list)
    difficulty: str = "Unknown"
    url: str | None = None
    destination: Path | None = None
    output_files: list[str] = field(default_factory=list)
    duplicate_count: int = 0


def file_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def kebab(value: str) -> str:
    value = re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", value)
    value = value.lower().replace("&", " and ")
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    return re.sub(r"-+", "-", value)


def normalize_slug(value: str) -> str:
    value = re.sub(r"^\d+\s*[-._ ]+\s*", "", value)
    value = re.sub(r"^imp[-_ ]+", "", value, flags=re.IGNORECASE)
    slug = kebab(value)
    tokens = [TOKEN_FIXES.get(token, token) for token in slug.split("-")]
    slug = "-".join(tokens)
    return SLUG_ALIASES.get(slug, slug)


def descriptor(path: Path) -> tuple[int | None, str]:
    candidates = list(path.parents)
    for parent in candidates:
        if parent == ROOT:
            break
        name = parent.name
        match = re.match(r"^(\d+)\s*[-._ ]+\s*(.+)$", name)
        if match:
            return int(match.group(1)), normalize_slug(match.group(2))

    stem = path.stem
    match = re.match(r"^(\d+)\s*[-._ ]+\s*(.+)$", stem)
    if match:
        return int(match.group(1)), normalize_slug(match.group(2))

    if path.name.lower() in {"readme.md", "notes.md"}:
        stem = path.parent.name
    elif path.parent != ROOT:
        parent_slug = kebab(path.parent.name)
        stem_slug = kebab(path.stem)
        if (
            parent_slug not in CATEGORY_NAMES
            and parent_slug not in COMPANIES
            and parent_slug not in COLLECTIONS
            and (stem_slug == parent_slug or " " in path.parent.name)
        ):
            stem = path.parent.name
    return None, normalize_slug(stem)


def topic_from_path(path: Path, slug: str) -> str:
    parts = [kebab(part) for part in path.parts]
    joined = "/".join(parts)
    checks = [
        (("binary-search", "binarysearch"), "binary-search"),
        (("sliding-window", "slidingwindow"), "sliding-window"),
        (("intervals",), "intervals"),
        (("prefix-sum",), "prefix-sum"),
        (("linkedlist", "linked-list"), "linked-lists"),
        (("trie",), "tries"),
        (("tree",), "trees"),
        (("graph", "dfs", "dijkstra", "topological-sorting", "union-find"), "graphs"),
        (("heaps", "heap"), "heaps"),
        (("stack", "queue"), "stacks-queues"),
        (("dp", "dynamic-programming", "knapsack", "lcs", "subset"), "dynamic-programming"),
        (("recursion", "backtracking"), "backtracking"),
        (("bits", "bit-manipulation"), "bit-manipulation"),
        (("string",), "strings"),
        (("greedy",), "greedy"),
        (("maths", "math"), "math"),
        (("design",), "design"),
        (("array",), "arrays"),
    ]
    for needles, topic in checks:
        if any(f"/{needle}/" in f"/{joined}/" for needle in needles):
            return topic

    slug_tokens = set(slug.split("-"))
    if "bst" in slug_tokens:
        return "trees"

    def has_phrase(phrase: str) -> bool:
        return f"-{phrase}-" in f"-{slug}-"

    keyword_topics = [
        (("tree", "binary-search-tree", "path-sum", "trie", "level-order"), "trees"),
        (("island", "graph", "course-schedule", "alien-dictionary", "network"), "graphs"),
        (("linked-list", "linkedlist", "add-two-numbers"), "linked-lists"),
        (
            ("stack", "parentheses", "histogram", "temperature", "temperatures", "asteroid"),
            "stacks-queues",
        ),
        (("subsequence", "coin-change", "maximal-square"), "dynamic-programming"),
        (("binary-search", "koko", "ship-packages"), "binary-search"),
        (("interval", "intervals", "meeting-room", "meeting-room1"), "intervals"),
        (("brightness",), "prefix-sum"),
        (("sliding-window", "alternating-groups"), "sliding-window"),
        (
            (
                "substring",
                "string",
                "anagram",
                "palindrome",
                "compression",
                "substitution",
                "substitutions",
            ),
            "strings",
        ),
        (("bit", "single-number"), "bit-manipulation"),
        (("heap", "kth-largest", "top-k"), "heaps"),
        (("put-marbles",), "greedy"),
        (
            (
                "sum",
                "3sum",
                "array",
                "arrays",
                "subarrays",
                "matrix",
                "stock",
                "longest-consecutive",
            ),
            "arrays",
        ),
        (("cache", "allocator", "bank-system", "hashmap", "hello-world-function"), "design"),
        (("stepping-numbers",), "backtracking"),
    ]
    for needles, topic in keyword_topics:
        if any(has_phrase(needle) for needle in needles):
            return topic
    return "miscellaneous"


def parse_document_metadata(path: Path) -> tuple[str, str | None]:
    if path.suffix.lower() != ".md":
        return "Unknown", None
    text = path.read_text(encoding="utf-8", errors="replace")
    difficulty_match = re.search(
        r"Difficulty(?:-|:\s*)(Easy|Medium|Hard)", text, flags=re.IGNORECASE
    )
    url_match = re.search(r"https?://(?:www\.)?leetcode\.com/problems/[^\"'<>\s]+", text)
    difficulty = difficulty_match.group(1).title() if difficulty_match else "Unknown"
    return difficulty, url_match.group(0).rstrip("/") if url_match else None


def origin_labels(path: Path) -> tuple[str | None, str | None]:
    first = re.sub(r"[^a-z0-9]", "", path.parts[0].lower()) if path.parts else ""
    return COMPANIES.get(first), COLLECTIONS.get(first)


def read_metadata(path: Path) -> dict[str, object]:
    metadata = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        key, separator, value = line.partition(": ")
        if not separator:
            raise ValueError(f"Invalid metadata line in {path}: {line}")
        metadata[key] = json.loads(value)
    return metadata


def write_metadata(path: Path, metadata: dict[str, object]) -> None:
    path.write_text(
        "\n".join(
            f"{key}: {json.dumps(value, ensure_ascii=True)}"
            for key, value in metadata.items()
        )
        + "\n",
        encoding="utf-8",
    )


def refresh_company_and_collection_indexes() -> None:
    metadata_paths = sorted(ROOT.glob("problems/*/*/metadata.yaml"))
    by_company: dict[str, list[tuple[Path, dict[str, object]]]] = defaultdict(list)
    by_collection: dict[str, list[tuple[Path, dict[str, object]]]] = defaultdict(list)

    for path in metadata_paths:
        metadata = read_metadata(path)
        companies = set(metadata.get("companies", []))
        collections = set(metadata.get("collections", []))
        for original_path in metadata.get("original_paths", []):
            first = str(original_path).split("/", 1)[0]
            key = re.sub(r"[^a-z0-9]", "", first.lower())
            if key in COMPANIES:
                companies.add(COMPANIES[key])
            if key in COLLECTIONS:
                collections.add(COLLECTIONS[key])
        metadata["companies"] = sorted(companies)
        metadata["collections"] = sorted(collections)
        write_metadata(path, metadata)
        for company in metadata["companies"]:
            by_company[company].append((path.parent, metadata))
        for collection in metadata["collections"]:
            by_collection[collection].append((path.parent, metadata))

    def write_index(
        path: Path,
        title: str,
        records: list[tuple[Path, dict[str, object]]],
    ) -> None:
        lines = [f"# {title}", ""]
        for problem_path, metadata in sorted(
            records,
            key=lambda item: (
                item[1].get("id") is None,
                item[1].get("id") or 0,
                item[1]["slug"],
            ),
        ):
            identifier = (
                f"{metadata['id']}. " if metadata.get("id") is not None else ""
            )
            title_text = str(metadata["title"])
            relative = Path(
                re.sub(
                    r"^\.\./",
                    "",
                    str(problem_path.relative_to(ROOT)),
                )
            )
            link = Path("../..") / relative
            languages = ", ".join(metadata.get("languages", [])) or "notes only"
            lines.append(
                f"- [{identifier}{title_text}]({link.as_posix()}/)"
                f" — {metadata['difficulty']}; {languages}"
            )
        lines.append("")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(lines), encoding="utf-8")

    company_root = ROOT / "indexes/by-company"
    collection_root = ROOT / "indexes/collections"
    company_root.mkdir(parents=True, exist_ok=True)
    collection_root.mkdir(parents=True, exist_ok=True)
    for company, records in sorted(by_company.items()):
        write_index(
            company_root / f"{kebab(company)}.md",
            f"{company} interview problems",
            records,
        )
    for collection, records in sorted(by_collection.items()):
        write_index(
            collection_root / f"{kebab(collection)}.md",
            collection,
            records,
        )


def consolidate_problem_aliases() -> None:
    staging_root = ROOT / ".reorganize-staging"
    if staging_root.exists():
        raise FileExistsError(staging_root)
    staging_root.mkdir()

    try:
        for topic, folder, problem_id, slug, source_names in POST_MIGRATION_GROUPS:
            source_dirs = [
                ROOT / "problems" / source_name
                for source_name in source_names
                if (ROOT / "problems" / source_name).exists()
            ]
            if not source_dirs:
                continue

            metadata_records = [
                read_metadata(source / "metadata.yaml") for source in source_dirs
            ]
            solution_paths = [
                path
                for source in source_dirs
                for path in (source / "solutions").glob("*")
                if path.is_file()
            ]
            readme_paths = [
                source / "README.md"
                for source in source_dirs
                if (source / "README.md").is_file()
            ]
            note_paths = [
                path
                for source in source_dirs
                for path in [source / "notes.md", *(source / "notes").glob("*.md")]
                if path.is_file()
            ]

            destination = ROOT / "problems" / topic / folder
            staged = staging_root / folder
            staged.mkdir(parents=True)

            duplicate_count = sum(
                int(record.get("removed_exact_duplicates", 0))
                for record in metadata_records
            )
            unique_solutions, solution_duplicates = unique_paths(solution_paths)
            unique_readmes, readme_duplicates = unique_paths(readme_paths)
            unique_notes, note_duplicates = unique_paths(note_paths)
            duplicate_count += (
                solution_duplicates + readme_duplicates + note_duplicates
            )

            by_extension: dict[str, list[Path]] = defaultdict(list)
            for path in unique_solutions:
                by_extension[path.suffix.lower()].append(path)
            language_names = {".py": "python", ".cpp": "cpp", ".js": "javascript"}
            for extension, paths in sorted(by_extension.items()):
                ordered = sorted(paths, key=lambda path: (-path.stat().st_size, str(path)))
                for index, path in enumerate(ordered, start=1):
                    filename = variant_name(language_names[extension], extension, index)
                    write_exact(path, staged / "solutions" / filename, False)

            ordered_readmes = sorted(
                unique_readmes, key=lambda path: (-path.stat().st_size, str(path))
            )
            if ordered_readmes:
                write_exact(ordered_readmes[0], staged / "README.md", False)
                for index, path in enumerate(ordered_readmes[1:], start=2):
                    write_exact(
                        path,
                        staged / "notes" / f"readme-variant-{index}.md",
                        False,
                    )
            else:
                (staged / "README.md").write_text(
                    f"# {slug.replace('-', ' ').title()}\n", encoding="utf-8"
                )

            ordered_notes = sorted(
                unique_notes, key=lambda path: (-path.stat().st_size, str(path))
            )
            if ordered_notes:
                write_exact(ordered_notes[0], staged / "notes.md", False)
                for index, path in enumerate(ordered_notes[1:], start=2):
                    write_exact(
                        path,
                        staged / "notes" / f"notes-variant-{index}.md",
                        False,
                    )

            difficulties = [
                record["difficulty"]
                for record in metadata_records
                if record.get("difficulty") != "Unknown"
            ]
            urls = [
                record["problem_url"]
                for record in metadata_records
                if record.get("problem_url")
            ]
            topics = {
                item
                for record in metadata_records
                for item in record.get("topics", [])
            }
            topics.add(topic)
            metadata = {
                "id": problem_id,
                "title": slug.replace("-", " ").title(),
                "slug": slug,
                "difficulty": difficulties[0] if difficulties else "Unknown",
                "primary_topic": topic,
                "topics": sorted(topics, key=lambda item: (item != topic, item)),
                "companies": sorted(
                    {
                        item
                        for record in metadata_records
                        for item in record.get("companies", [])
                    }
                ),
                "collections": sorted(
                    {
                        item
                        for record in metadata_records
                        for item in record.get("collections", [])
                    }
                ),
                "languages": sorted(
                    {
                        {".py": "Python", ".cpp": "C++", ".js": "JavaScript"}[
                            path.suffix.lower()
                        ]
                        for path in unique_solutions
                    }
                ),
                "problem_url": urls[0] if urls else None,
                "original_paths": sorted(
                    {
                        item
                        for record in metadata_records
                        for item in record.get("original_paths", [])
                    }
                ),
                "removed_exact_duplicates": duplicate_count,
            }
            write_metadata(staged / "metadata.yaml", metadata)

            for source in source_dirs:
                shutil.rmtree(source)
            destination.parent.mkdir(parents=True, exist_ok=True)
            if destination.exists():
                raise FileExistsError(destination)
            shutil.move(str(staged), str(destination))

        for topic_dir in sorted((ROOT / "problems").iterdir()):
            if topic_dir.is_dir():
                try:
                    topic_dir.rmdir()
                except OSError:
                    pass
    finally:
        if staging_root.exists():
            shutil.rmtree(staging_root)


def unique_paths(paths: list[Path]) -> tuple[list[Path], int]:
    by_hash: dict[str, list[Path]] = defaultdict(list)
    for path in paths:
        by_hash[file_hash(path)].append(path)
    unique = []
    duplicates = 0
    for digest_paths in by_hash.values():
        ordered = sorted(digest_paths, key=lambda path: (-path.stat().st_size, str(path)))
        unique.append(ordered[0])
        duplicates += len(ordered) - 1
    return sorted(unique), duplicates


def refresh_all_indexes() -> None:
    refresh_company_and_collection_indexes()
    records = [
        (path.parent, read_metadata(path))
        for path in sorted(ROOT.glob("problems/*/*/metadata.yaml"))
    ]

    by_topic: dict[str, list[tuple[Path, dict[str, object]]]] = defaultdict(list)
    by_difficulty: dict[str, list[tuple[Path, dict[str, object]]]] = defaultdict(list)
    by_language: dict[str, list[tuple[Path, dict[str, object]]]] = defaultdict(list)
    by_company: dict[str, list[tuple[Path, dict[str, object]]]] = defaultdict(list)
    by_collection: dict[str, list[tuple[Path, dict[str, object]]]] = defaultdict(list)
    for problem_path, metadata in records:
        by_topic[str(metadata["primary_topic"])].append((problem_path, metadata))
        by_difficulty[str(metadata["difficulty"])].append((problem_path, metadata))
        for language in metadata.get("languages", []):
            by_language[str(language)].append((problem_path, metadata))
        for company in metadata.get("companies", []):
            by_company[str(company)].append((problem_path, metadata))
        for collection in metadata.get("collections", []):
            by_collection[str(collection)].append((problem_path, metadata))

    def write_grouped(
        path: Path,
        title: str,
        groups: dict[str, list[tuple[Path, dict[str, object]]]],
    ) -> None:
        lines = [f"# {title}", ""]
        for group, group_records in sorted(groups.items()):
            lines.extend([f"## {group}", ""])
            for problem_path, metadata in sorted(
                group_records,
                key=lambda item: (
                    item[1].get("id") is None,
                    item[1].get("id") or 0,
                    item[1]["slug"],
                ),
            ):
                identifier = (
                    f"{metadata['id']}. " if metadata.get("id") is not None else ""
                )
                link = os.path.relpath(problem_path, path.parent)
                languages = ", ".join(metadata.get("languages", [])) or "notes only"
                lines.append(
                    f"- [{identifier}{metadata['title']}]({link}/)"
                    f" — {metadata['difficulty']}; {languages}"
                )
            lines.append("")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(lines), encoding="utf-8")

    indexes = ROOT / "indexes"
    write_grouped(indexes / "by-topic.md", "Problems by topic", by_topic)
    write_grouped(indexes / "by-difficulty.md", "Problems by difficulty", by_difficulty)
    write_grouped(indexes / "by-language.md", "Problems by language", by_language)

    for directory in [indexes / "by-company", indexes / "collections"]:
        directory.mkdir(parents=True, exist_ok=True)
        for path in directory.glob("*.md"):
            path.unlink()
    for company, company_records in sorted(by_company.items()):
        write_grouped(
            indexes / "by-company" / f"{kebab(company)}.md",
            f"{company} interview problems",
            {company: company_records},
        )
    for collection, collection_records in sorted(by_collection.items()):
        write_grouped(
            indexes / "collections" / f"{kebab(collection)}.md",
            collection,
            {collection: collection_records},
        )

    topic_counts = Counter(str(metadata["primary_topic"]) for _, metadata in records)
    language_counts = Counter(
        path.suffix.lower()
        for problem_path, _ in records
        for path in (problem_path / "solutions").glob("*")
        if path.is_file()
    )
    language_labels = {".py": "Python", ".cpp": "C++", ".js": "JavaScript"}
    readme = [
        "# Data Structures and Algorithms",
        "",
        "A topic-first collection of interview problems, reusable patterns, and "
        "solutions in multiple languages.",
        "",
        "## Browse",
        "",
        "- [By topic](indexes/by-topic.md)",
        "- [By difficulty](indexes/by-difficulty.md)",
        "- [By language](indexes/by-language.md)",
        "- [By company](indexes/by-company/)",
        "- [Curated collections](indexes/collections/)",
        "- [Migration report](indexes/migration-report.md)",
        "",
        "## Repository layout",
        "",
        "- `problems/` — one canonical folder per problem",
        "- `patterns/` — reusable algorithm templates and non-platform exercises",
        "- `system-design/` — low-level design and SOLID examples",
        "- `resources/` — books, references, and interview notes",
        "- `indexes/` — generated ways to browse the collection",
        "- `tools/` — repository maintenance scripts",
        "",
        "## Collection summary",
        "",
        f"- {len(records)} canonical problems",
    ]
    readme.extend(
        f"- {count} {language_labels[extension]} solution files"
        for extension, count in sorted(language_counts.items())
    )
    readme.extend(["", "### Topics", ""])
    readme.extend(
        f"- {topic.replace('-', ' ').title()}: {count}"
        for topic, count in sorted(topic_counts.items())
    )
    readme.extend(
        [
            "",
            "## Problem folder convention",
            "",
            "Each folder contains a statement or overview, `metadata.yaml`, and a "
            "`solutions/` directory. Exact duplicates are collapsed; distinct "
            "implementations are retained as `python-v2.py`, `cpp-v2.cpp`, and so on.",
            "",
        ]
    )
    (ROOT / "README.md").write_text("\n".join(readme), encoding="utf-8")

    report_path = indexes / "migration-report.md"
    if report_path.exists():
        report = report_path.read_text(encoding="utf-8")
        report = re.sub(
            r"- Canonical problems: \d+",
            f"- Canonical problems: {len(records)}",
            report,
        )
        duplicate_count = sum(
            int(metadata.get("removed_exact_duplicates", 0)) for _, metadata in records
        )
        report = re.sub(
            r"- Exact duplicate problem files removed: \d+",
            f"- Exact duplicate problem files removed: {duplicate_count}",
            report,
        )
        report_path.write_text(report, encoding="utf-8")


def classify(path: Path) -> Entry:
    relative = path.relative_to(ROOT)
    company, collection = origin_labels(relative)
    difficulty, url = parse_document_metadata(path)
    problem_id, slug = descriptor(path)
    name = path.name.lower()

    if path.suffix.lower() == ".pdf":
        kind = "book"
    elif "low_level_design" in str(relative).lower() or "low-level-design" in str(
        relative
    ).lower():
        kind = "system-design"
    elif relative.as_posix() == "leetcode/resources.md":
        kind = "resource"
    elif not path.suffix:
        kind = "interview-note"
    elif slug in PATTERN_SLUGS:
        kind = "pattern"
    elif path.suffix.lower() in SOURCE_EXTENSIONS:
        kind = "solution"
    elif name == "readme.md":
        kind = "readme"
    elif name == "notes.md":
        kind = "notes"
    elif path.suffix.lower() in DOCUMENT_EXTENSIONS:
        kind = "notes"
    else:
        kind = "resource"

    return Entry(
        path=path,
        relative=relative.as_posix(),
        kind=kind,
        digest=file_hash(path),
        slug=slug,
        problem_id=problem_id,
        topic=topic_from_path(relative, slug),
        company=company,
        collection=collection,
        difficulty=difficulty,
        url=url,
    )


def choose_topic(entries: list[Entry]) -> tuple[str, list[str]]:
    counts = Counter(entry.topic for entry in entries if entry.topic != "miscellaneous")
    if not counts:
        return "miscellaneous", ["miscellaneous"]
    priority = {topic: index for index, topic in enumerate(TOPIC_PRIORITY)}
    primary = sorted(
        counts,
        key=lambda topic: (-counts[topic], priority.get(topic, len(priority)), topic),
    )[0]
    topics = sorted(counts, key=lambda topic: (priority.get(topic, len(priority)), topic))
    return primary, topics


def choose_problem_id(slug: str, entries: list[Entry]) -> int | None:
    if slug in CANONICAL_ID_OVERRIDES:
        return CANONICAL_ID_OVERRIDES[slug]
    counts = Counter(entry.problem_id for entry in entries if entry.problem_id is not None)
    if not counts:
        return None
    return sorted(counts, key=lambda value: (-counts[value], value))[0]


def group_problems(entries: list[Entry]) -> list[Problem]:
    problem_entries = [
        entry for entry in entries if entry.kind in {"solution", "readme", "notes"}
    ]
    ids_by_slug: dict[str, set[int]] = defaultdict(set)
    for entry in problem_entries:
        if entry.problem_id is not None:
            ids_by_slug[entry.slug].add(entry.problem_id)

    groups: dict[tuple[str, int | None], list[Entry]] = defaultdict(list)
    for entry in problem_entries:
        conflicting_ids = ids_by_slug[entry.slug]
        if len(conflicting_ids) > 1 and entry.slug not in CANONICAL_ID_OVERRIDES:
            group_id = entry.problem_id
        else:
            group_id = None
        groups[(entry.slug, group_id)].append(entry)

    problems = []
    for (slug, _), grouped_entries in sorted(
        groups.items(), key=lambda item: (item[0][0], item[0][1] or 0)
    ):
        primary_topic, topics = choose_topic(grouped_entries)
        problem_id = choose_problem_id(slug, grouped_entries)
        difficulties = Counter(
            entry.difficulty for entry in grouped_entries if entry.difficulty != "Unknown"
        )
        difficulty = difficulties.most_common(1)[0][0] if difficulties else "Unknown"
        urls = [entry.url for entry in grouped_entries if entry.url]
        folder = f"{problem_id:04d}-{slug}" if problem_id is not None else slug
        problems.append(
            Problem(
                slug=slug,
                entries=grouped_entries,
                problem_id=problem_id,
                primary_topic=primary_topic,
                topics=topics,
                companies=sorted(
                    {entry.company for entry in grouped_entries if entry.company}
                ),
                collections=sorted(
                    {entry.collection for entry in grouped_entries if entry.collection}
                ),
                difficulty=difficulty,
                url=urls[0] if urls else None,
                destination=Path("problems") / primary_topic / folder,
            )
        )
    return problems


def unique_entries(entries: list[Entry]) -> tuple[list[Entry], int]:
    by_hash: dict[str, list[Entry]] = defaultdict(list)
    for entry in entries:
        by_hash[entry.digest].append(entry)
    unique = []
    duplicates = 0
    for digest_entries in by_hash.values():
        ordered = sorted(
            digest_entries,
            key=lambda entry: (-entry.path.stat().st_size, entry.relative),
        )
        unique.append(ordered[0])
        duplicates += len(ordered) - 1
    return sorted(unique, key=lambda entry: entry.relative), duplicates


def write_exact(source: Path, destination: Path, dry_run: bool) -> None:
    if dry_run:
        return
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        raise FileExistsError(destination)
    shutil.copy2(source, destination)


def variant_name(base: str, suffix: str, index: int) -> str:
    return f"{base}{suffix}" if index == 1 else f"{base}-v{index}{suffix}"


def migrate_problem(problem: Problem, dry_run: bool) -> None:
    destination = ROOT / problem.destination
    solutions, solution_duplicates = unique_entries(
        [entry for entry in problem.entries if entry.kind == "solution"]
    )
    readmes, readme_duplicates = unique_entries(
        [entry for entry in problem.entries if entry.kind == "readme"]
    )
    notes, note_duplicates = unique_entries(
        [entry for entry in problem.entries if entry.kind == "notes"]
    )
    problem.duplicate_count = (
        solution_duplicates + readme_duplicates + note_duplicates
    )

    by_extension: dict[str, list[Entry]] = defaultdict(list)
    for entry in solutions:
        by_extension[entry.path.suffix.lower()].append(entry)
    language_names = {".py": "python", ".cpp": "cpp", ".js": "javascript"}
    for extension, extension_entries in sorted(by_extension.items()):
        ordered = sorted(
            extension_entries,
            key=lambda entry: (-entry.path.stat().st_size, entry.relative),
        )
        for index, entry in enumerate(ordered, start=1):
            filename = variant_name(language_names[extension], extension, index)
            write_exact(entry.path, destination / "solutions" / filename, dry_run)
            problem.output_files.append(f"solutions/{filename}")

    if readmes:
        ordered = sorted(
            readmes, key=lambda entry: (-entry.path.stat().st_size, entry.relative)
        )
        write_exact(ordered[0].path, destination / "README.md", dry_run)
        problem.output_files.append("README.md")
        for index, entry in enumerate(ordered[1:], start=2):
            filename = f"readme-variant-{index}.md"
            write_exact(entry.path, destination / "notes" / filename, dry_run)
            problem.output_files.append(f"notes/{filename}")
    else:
        title = problem.slug.replace("-", " ").title()
        generated = f"# {title}\n\n"
        if problem.url:
            generated += f"Problem: {problem.url}\n"
        if not dry_run:
            destination.mkdir(parents=True, exist_ok=True)
            (destination / "README.md").write_text(generated, encoding="utf-8")
        problem.output_files.append("README.md")

    if notes:
        ordered = sorted(notes, key=lambda entry: (-entry.path.stat().st_size, entry.relative))
        write_exact(ordered[0].path, destination / "notes.md", dry_run)
        problem.output_files.append("notes.md")
        for index, entry in enumerate(ordered[1:], start=2):
            filename = f"notes-variant-{index}.md"
            write_exact(entry.path, destination / "notes" / filename, dry_run)
            problem.output_files.append(f"notes/{filename}")

    metadata = {
        "id": problem.problem_id,
        "title": problem.slug.replace("-", " ").title(),
        "slug": problem.slug,
        "difficulty": problem.difficulty,
        "primary_topic": problem.primary_topic,
        "topics": problem.topics,
        "companies": problem.companies,
        "collections": problem.collections,
        "languages": sorted(
            {
                {".py": "Python", ".cpp": "C++", ".js": "JavaScript"}[
                    entry.path.suffix.lower()
                ]
                for entry in solutions
            }
        ),
        "problem_url": problem.url,
        "original_paths": sorted(entry.relative for entry in problem.entries),
        "removed_exact_duplicates": problem.duplicate_count,
    }
    if not dry_run:
        destination.mkdir(parents=True, exist_ok=True)
        lines = [
            f"{key}: {json.dumps(value, ensure_ascii=True)}"
            for key, value in metadata.items()
        ]
        (destination / "metadata.yaml").write_text(
            "\n".join(lines) + "\n", encoding="utf-8"
        )
    problem.output_files.append("metadata.yaml")


def migrate_supporting(entries: list[Entry], dry_run: bool) -> list[tuple[Entry, Path]]:
    moved: list[tuple[Entry, Path]] = []
    used: set[Path] = set()
    for entry in sorted(entries, key=lambda item: item.relative):
        if entry.kind == "book":
            destination = Path("resources/books") / f"{normalize_slug(entry.path.stem)}.pdf"
        elif entry.kind == "resource":
            destination = Path("resources") / (
                "leetcode-resources.md"
                if entry.relative == "leetcode/resources.md"
                else entry.path.name
            )
        elif entry.kind == "interview-note":
            source_name = normalize_slug(entry.relative.replace("/", "-"))
            destination = Path("resources/interview-notes") / f"{source_name}.txt"
        elif entry.kind == "system-design":
            relative = entry.path.relative_to(ROOT / "leetcode/LC/Low_level_design")
            normalized_parts = [kebab(part) for part in relative.parts[:-1]]
            filename = entry.path.name
            destination = (
                Path("system-design/low-level-design")
                .joinpath(*normalized_parts)
                .joinpath(filename)
            )
        elif entry.kind == "pattern":
            destination = (
                Path("patterns/dynamic-programming")
                / entry.slug
                / f"{entry.path.stem}{entry.path.suffix.lower()}"
            )
        else:
            continue

        original_destination = destination
        index = 2
        while destination in used:
            destination = original_destination.with_name(
                f"{original_destination.stem}-v{index}{original_destination.suffix}"
            )
            index += 1
        used.add(destination)
        write_exact(entry.path, ROOT / destination, dry_run)
        moved.append((entry, destination))
    return moved


def relative_problem_link(index_path: Path, problem: Problem) -> str:
    depth = len(index_path.parent.parts)
    prefix = "../" * depth
    return f"{prefix}{problem.destination.as_posix()}/"


def write_indexes(
    problems: list[Problem],
    supporting: list[tuple[Entry, Path]],
    original_count: int,
    dry_run: bool,
) -> None:
    if dry_run:
        return

    indexes = ROOT / "indexes"
    indexes.mkdir(parents=True, exist_ok=True)

    def problem_line(index_path: Path, problem: Problem) -> str:
        identifier = f"{problem.problem_id}. " if problem.problem_id is not None else ""
        title = problem.slug.replace("-", " ").title()
        languages = ", ".join(
            sorted(
                {
                    {".py": "Python", ".cpp": "C++", ".js": "JavaScript"}[
                        entry.path.suffix.lower()
                    ]
                    for entry in problem.entries
                    if entry.kind == "solution"
                }
            )
        )
        return (
            f"- [{identifier}{title}]({relative_problem_link(index_path, problem)})"
            f" — {problem.difficulty}; {languages or 'notes only'}"
        )

    by_topic = defaultdict(list)
    by_difficulty = defaultdict(list)
    by_language = defaultdict(list)
    by_company = defaultdict(list)
    by_collection = defaultdict(list)
    for problem in problems:
        by_topic[problem.primary_topic].append(problem)
        by_difficulty[problem.difficulty].append(problem)
        for entry in problem.entries:
            if entry.kind == "solution":
                language = {".py": "Python", ".cpp": "C++", ".js": "JavaScript"}[
                    entry.path.suffix.lower()
                ]
                by_language[language].append(problem)
        for company in problem.companies:
            by_company[company].append(problem)
        for collection in problem.collections:
            by_collection[collection].append(problem)

    def write_grouped(path: Path, title: str, groups: dict[str, list[Problem]]) -> None:
        lines = [f"# {title}", ""]
        for group, group_problems in sorted(groups.items()):
            lines.extend([f"## {group}", ""])
            unique = {problem.destination: problem for problem in group_problems}
            for problem in sorted(
                unique.values(),
                key=lambda item: (item.problem_id is None, item.problem_id or 0, item.slug),
            ):
                lines.append(problem_line(path.relative_to(ROOT), problem))
            lines.append("")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(lines), encoding="utf-8")

    write_grouped(indexes / "by-topic.md", "Problems by topic", by_topic)
    write_grouped(
        indexes / "by-difficulty.md", "Problems by difficulty", by_difficulty
    )
    write_grouped(indexes / "by-language.md", "Problems by language", by_language)
    for company, company_problems in sorted(by_company.items()):
        path = indexes / "by-company" / f"{kebab(company)}.md"
        write_grouped(path, f"{company} interview problems", {company: company_problems})
    for collection, collection_problems in sorted(by_collection.items()):
        path = indexes / "collections" / f"{kebab(collection)}.md"
        write_grouped(path, collection, {collection: collection_problems})

    duplicate_count = sum(problem.duplicate_count for problem in problems)
    report = [
        "# Migration report",
        "",
        f"- Original tracked files/directories considered: {original_count}",
        f"- Canonical problems: {len(problems)}",
        f"- Exact duplicate problem files removed: {duplicate_count}",
        f"- Supporting files moved: {len(supporting)}",
        "- Distinct implementations and documents were retained as variants.",
        "- Four Python syntax errors existed before the migration and are documented below.",
        "",
        "## Pre-existing Python syntax errors",
        "",
        "- `problems/binary-search/cutting-wood/solutions/python.py`",
        "- `problems/stacks-queues/next-largest-number-to-the-right/solutions/python.py`",
        "- `problems/tries/0208-implement-trie/solutions/python.py`",
        "- `problems/tries/0211-design-word-dictionary/solutions/python.py`",
        "",
    ]
    (indexes / "migration-report.md").write_text("\n".join(report), encoding="utf-8")

    topic_counts = Counter(problem.primary_topic for problem in problems)
    language_counts = Counter()
    for problem in problems:
        unique_solutions, _ = unique_entries(
            [entry for entry in problem.entries if entry.kind == "solution"]
        )
        language_counts.update(
            {".py": "Python", ".cpp": "C++", ".js": "JavaScript"}[
                entry.path.suffix.lower()
            ]
            for entry in unique_solutions
        )
    readme = [
        "# Data Structures and Algorithms",
        "",
        "A topic-first collection of interview problems, reusable patterns, and "
        "solutions in multiple languages.",
        "",
        "## Browse",
        "",
        "- [By topic](indexes/by-topic.md)",
        "- [By difficulty](indexes/by-difficulty.md)",
        "- [By language](indexes/by-language.md)",
        "- [By company](indexes/by-company/)",
        "- [Curated collections](indexes/collections/)",
        "- [Migration report](indexes/migration-report.md)",
        "",
        "## Repository layout",
        "",
        "- `problems/` — one canonical folder per problem",
        "- `patterns/` — reusable algorithm templates and non-platform exercises",
        "- `system-design/` — low-level design and SOLID examples",
        "- `resources/` — books, references, and interview notes",
        "- `indexes/` — generated ways to browse the collection",
        "- `tools/` — repository maintenance scripts",
        "",
        "## Collection summary",
        "",
        f"- {len(problems)} canonical problems",
    ]
    readme.extend(
        f"- {count} {language} solution files"
        for language, count in sorted(language_counts.items())
    )
    readme.extend(["", "### Topics", ""])
    readme.extend(
        f"- {topic.replace('-', ' ').title()}: {count}"
        for topic, count in sorted(topic_counts.items())
    )
    readme.extend(
        [
            "",
            "## Problem folder convention",
            "",
            "Each folder contains a statement or overview, `metadata.yaml`, and a "
            "`solutions/` directory. Exact duplicates are collapsed; distinct "
            "implementations are retained as `python-v2.py`, `cpp-v2.cpp`, and so on.",
            "",
        ]
    )
    (ROOT / "README.md").write_text("\n".join(readme), encoding="utf-8")


def remove_sources(entries: list[Entry], dry_run: bool) -> None:
    if dry_run:
        return
    for entry in entries:
        entry.path.unlink()
    protected = {
        ROOT,
        ROOT / ".git",
        ROOT / ".github",
        ROOT / "tools",
        ROOT / "problems",
        ROOT / "patterns",
        ROOT / "resources",
        ROOT / "indexes",
        ROOT / "system-design",
    }
    directories = sorted(
        [path for path in ROOT.rglob("*") if path.is_dir()],
        key=lambda path: len(path.parts),
        reverse=True,
    )
    for directory in directories:
        if directory in protected or ".git" in directory.parts:
            continue
        try:
            directory.rmdir()
        except OSError:
            pass


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--dry-run", action="store_true", help="Print the migration summary only."
    )
    parser.add_argument(
        "--refresh-indexes",
        action="store_true",
        help="Refresh company and collection metadata/indexes after migration.",
    )
    parser.add_argument(
        "--consolidate-aliases",
        action="store_true",
        help="Merge high-confidence post-migration problem aliases.",
    )
    args = parser.parse_args()
    if args.consolidate_aliases:
        consolidate_problem_aliases()
        refresh_all_indexes()
        return 0
    if args.refresh_indexes:
        refresh_all_indexes()
        return 0

    ignored_roots = {
        ".git",
        ".github",
        "tools",
        "problems",
        "patterns",
        "resources",
        "indexes",
        "system-design",
    }
    paths = [
        path
        for path in ROOT.rglob("*")
        if path.is_file()
        and path.relative_to(ROOT).parts[0] not in ignored_roots
        and path.name != ".pre-commit-config.yaml"
    ]
    entries = [classify(path) for path in sorted(paths)]
    problems = group_problems(entries)
    supporting_entries = [
        entry
        for entry in entries
        if entry.kind
        in {"book", "resource", "interview-note", "system-design", "pattern"}
    ]

    classified = sum(len(problem.entries) for problem in problems) + len(
        supporting_entries
    )
    if classified != len(entries):
        classified_paths = {
            entry.relative
            for problem in problems
            for entry in problem.entries
        } | {entry.relative for entry in supporting_entries}
        missing = sorted(entry.relative for entry in entries if entry.relative not in classified_paths)
        raise RuntimeError(f"Unclassified files: {missing}")

    print(f"Input files: {len(entries)}")
    print(f"Canonical problems: {len(problems)}")
    print(f"Supporting files: {len(supporting_entries)}")
    print(
        "Topics: "
        + ", ".join(
            f"{topic}={count}"
            for topic, count in sorted(
                Counter(problem.primary_topic for problem in problems).items()
            )
        )
    )

    for problem in problems:
        migrate_problem(problem, args.dry_run)
    supporting = migrate_supporting(supporting_entries, args.dry_run)
    write_indexes(problems, supporting, len(entries), args.dry_run)
    remove_sources(entries, args.dry_run)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
