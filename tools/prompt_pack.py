#!/usr/bin/env python3
"""List, search, and print prompts from data/prompts.json.

Zero dependencies. Usage:
    python3 tools/prompt_pack.py list
    python3 tools/prompt_pack.py search reel
    python3 tools/prompt_pack.py show hook-writer
    python3 tools/prompt_pack.py random
"""

import argparse
import json
import random
import sys
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "prompts.json"


def load_prompts(path=DATA_FILE):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def search_prompts(prompts, keyword):
    keyword = keyword.lower()
    return [
        p for p in prompts
        if keyword in p["id"].lower()
        or keyword in p["title"].lower()
        or keyword in p["category"].lower()
        or keyword in p["prompt"].lower()
        or any(keyword in tag.lower() for tag in p["tags"])
    ]


def find_prompt(prompts, prompt_id):
    for p in prompts:
        if p["id"] == prompt_id:
            return p
    return None


def format_prompt(p):
    return f"{p['title']}  [{p['category']}]\n\n{p['prompt']}"


def main(argv=None):
    parser = argparse.ArgumentParser(description="AI Creator Starter Kit prompt pack")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list", help="List all prompts")
    search = sub.add_parser("search", help="Search prompts by keyword")
    search.add_argument("keyword")
    show = sub.add_parser("show", help="Print one prompt by id")
    show.add_argument("prompt_id")
    sub.add_parser("random", help="Print a random prompt")

    args = parser.parse_args(argv)
    prompts = load_prompts()

    if args.command == "list":
        for p in prompts:
            print(f"{p['id']:<28} {p['title']}  [{p['category']}]")
    elif args.command == "search":
        results = search_prompts(prompts, args.keyword)
        if not results:
            print(f"No prompts matched '{args.keyword}'.")
            return 1
        for p in results:
            print(f"{p['id']:<28} {p['title']}  [{p['category']}]")
    elif args.command == "show":
        p = find_prompt(prompts, args.prompt_id)
        if p is None:
            print(f"No prompt with id '{args.prompt_id}'. Try: list")
            return 1
        print(format_prompt(p))
    elif args.command == "random":
        print(format_prompt(random.choice(prompts)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
