"""Offline and live command-line entry points for the example."""

from __future__ import annotations

import argparse
import asyncio
import json
from collections.abc import Sequence
from dataclasses import asdict
from pathlib import Path
from tempfile import TemporaryDirectory

from .agent import run_live
from .memory import AppContext, build_demo_context, forget_demo_memory, recall_for_agent


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="python -m trueheart_agents_example")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--dry-run", action="store_true")
    mode.add_argument("--question", metavar="TEXT")
    mode.add_argument("--forget", action="store_true")
    return parser


def _projection_json(context: AppContext) -> str:
    projections = recall_for_agent(context)
    return json.dumps(
        [asdict(projection) for projection in projections],
        ensure_ascii=False,
        separators=(",", ":"),
        sort_keys=True,
    )


def main(argv: Sequence[str] | None = None) -> int:
    """Run one explicitly selected mode."""

    parser = _parser()
    arguments = parser.parse_args(argv)
    with TemporaryDirectory() as temporary_directory:
        context = build_demo_context(Path(temporary_directory) / "memory.db")
        if arguments.dry_run:
            print(_projection_json(context))
            return 0
        if arguments.forget:
            before = [asdict(item) for item in recall_for_agent(context)]
            forget_demo_memory(context)
            after = [asdict(item) for item in recall_for_agent(context)]
            print(
                json.dumps(
                    {"after_forget": after, "before_forget": before},
                    ensure_ascii=False,
                    separators=(",", ":"),
                    sort_keys=True,
                )
            )
            return 0
        try:
            output = asyncio.run(run_live(arguments.question, context))
        except RuntimeError as error:
            parser.error(str(error))
        print(output)
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
