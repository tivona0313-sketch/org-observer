#!/usr/bin/env python3
"""Translate the current published feed and extract article bodies on demand."""
import argparse
import json
from pathlib import Path

from translate_feed import ROOT, prepare_bilingual, write_snapshots
from update_content import update_content


def refresh_translations(directory, *, retranslate=False, retranslate_provider=None):
    feed_path = directory / "feed.json"
    payload = json.loads(feed_path.read_text(encoding="utf-8"))

    # A provider-specific retry only needs to revisit cached bodies. Keep the
    # already published list translation snapshot untouched.
    if not retranslate_provider:
        bilingual = prepare_bilingual(
            payload["articles"], directory, retranslate=retranslate
        )
        write_snapshots(feed_path, payload, bilingual)

    return update_content(
        directory,
        payload["articles"],
        retranslate=retranslate,
        retranslate_provider=retranslate_provider,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, default=ROOT / "org-news-public")
    parser.add_argument("--retranslate", action="store_true")
    parser.add_argument("--retranslate-provider")
    args = parser.parse_args()
    refresh_translations(
        args.directory.resolve(),
        retranslate=args.retranslate,
        retranslate_provider=args.retranslate_provider,
    )
