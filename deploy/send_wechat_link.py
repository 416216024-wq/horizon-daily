#!/usr/bin/env python3
"""Send a short WeChat notification that links to the hosted digest."""

from __future__ import annotations

import argparse
import asyncio
import re
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

PATTERN = re.compile(r"horizon-(\d{4}-\d{2}-\d{2})-zh\.md$")


def latest_digest() -> tuple[str, Path]:
    files = sorted(
        p for p in (ROOT / "data" / "summaries").glob("horizon-*-zh.md") if PATTERN.search(p.name)
    )
    if not files:
        raise SystemExit("no zh digest found in data/summaries")
    path = files[-1]
    return PATTERN.search(path.name).group(1), path


def wait_for_page(url: str, retries: int, delay: float) -> bool:
    for attempt in range(1, retries + 1):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "horizon-link-check"})
            with urllib.request.urlopen(request, timeout=15) as response:
                if response.status == 200:
                    return True
        except Exception as exc:  # noqa: BLE001 - GitHub Pages may take a moment to go live
            print(f"waiting for page ({attempt}/{retries}): {exc}", file=sys.stderr)
        time.sleep(delay)
    return False


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--page-url", required=True, help="Base URL of the hosted site")
    parser.add_argument("--retries", type=int, default=24)
    parser.add_argument("--delay", type=float, default=5.0)
    parser.add_argument("--skip-wait", action="store_true")
    args = parser.parse_args()

    date, path = latest_digest()
    text = path.read_text(encoding="utf-8")
    title_match = re.search(r"^#\s+(.+)$", text, flags=re.MULTILINE)
    title = title_match.group(1).strip() if title_match else f"Horizon 每日速递 {date}"
    # Strip a leading markdown heading marker if one slipped into the title.
    title = re.sub(r"^#+\s*", "", title)
    url = args.page_url.rstrip("/") + f"/{date}-zh.html"

    live = True if args.skip_wait else wait_for_page(url, args.retries, args.delay)
    print(f"page_url={url} live={live}", flush=True)

    from dotenv import load_dotenv

    load_dotenv(ROOT / ".env")

    from src.services.wechat import WeChatNotifier
    from src.storage.manager import StorageManager

    storage = StorageManager(data_dir=str(ROOT / "data"))
    config = storage.load_config()
    wechat_config = config.wechat.model_copy(update={"enabled": True, "languages": ["zh"]})
    notifier = WeChatNotifier(wechat_config, storage)

    message = (
        f"🌅 Horizon 每日速递 {date} 已更新\n"
        f"{title}\n\n"
        f"点开查看完整中文简报：\n{url}"
    )
    result = asyncio.run(notifier.send_text(message, "zh"))
    print(f"wechat_result={result}", flush=True)
    if not result.sent:
        raise SystemExit("WeChat link notification failed")


if __name__ == "__main__":
    main()
