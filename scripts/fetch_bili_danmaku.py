#!/usr/bin/env python3
"""抓取 B 站视频弹幕，保留逐字原文、弹幕 ID(dmid)、出现时间与发送日期。

输出：data/bili_danmaku.json
字段来源：x/v1/dm/list.so 的 <d p="time,mode,size,color,ctime,pool,uid,dmid,...">text</d>
赞数未由该接口返回，报告中的个别弹幕赞数由 MCP 抽样补齐。
"""

import json
import urllib.request
import xml.etree.ElementTree as ET
import zlib
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "bili_danmaku.json"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
    "Referer": "https://www.bilibili.com/",
}

BVIDS = [
    "BV1Vf421f7UR", "BV1DfUfY7EEX", "BV1E4uR61EqM", "BV1eTh76nECH",
    "BV1jCdcBME6C", "BV1qFp36HEHB", "BV1Wo4y1W7BG", "BV1eWQtBwEHv",
    "BV1RyKQ6RE8D", "BV1TMHQ6LEFT", "BV1xN4y1b7zU", "BV1TEgk64EMN",
]


def get(url):
    return urllib.request.urlopen(
        urllib.request.Request(url, headers=HEADERS), timeout=20
    ).read()


def fmt(ts):
    return datetime.fromtimestamp(int(ts)).strftime("%Y-%m-%d") if ts else "日期不明"


def main():
    result = {"crawled_at": datetime.now().strftime("%Y-%m-%d"), "videos": []}
    for bvid in BVIDS:
        try:
            view = json.loads(get(f"https://api.bilibili.com/x/web-interface/view?bvid={bvid}"))
            cid = view["data"]["cid"]
            raw = get(f"https://api.bilibili.com/x/v1/dm/list.so?oid={cid}")
            try:
                raw = zlib.decompress(raw, -15)
            except zlib.error:
                pass
            root = ET.fromstring(raw.decode("utf-8"))
            items = []
            for d in root.findall("d"):
                p = d.get("p", "").split(",")
                if len(p) < 8:
                    continue
                items.append({
                    "dmid": p[7],
                    "time_sec": round(float(p[0]), 3),
                    "date": fmt(p[4]),
                    "text": d.text or "",
                    "likes": "未采集（接口不返回）",
                })
            result["videos"].append({
                "bvid": bvid, "cid": cid, "aid": view["data"]["aid"],
                "title": view["data"]["title"],
                "pubdate": fmt(view["data"]["pubdate"]),
                "url": f"https://www.bilibili.com/video/{bvid}/",
                "count": len(items), "danmaku": items,
            })
            print(f"{bvid}: {len(items)} danmaku")
        except Exception as exc:  # noqa: BLE001
            print(f"{bvid}: skipped ({exc})")
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"saved -> {OUT}")


if __name__ == "__main__":
    main()
