#!/usr/bin/env python3
"""采集 B 站网工/HCIP 相关视频评论，保留逐字原文、rpid、赞数、来源日期。

用法：python3 scripts/fetch_bili_comments.py
输出：data/bili_comments.json
"""

import json
import time
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "bili_comments.json"

BVIDS = [
    "BV1Vf421f7UR",  # 网工基础入门到进阶 333 集
    "BV1DfUfY7EEX",  # HCIP+HCIE 学习备考路线
    "BV1E4uR61EqM",  # 2026 600 集网工入门到精通
    "BV1eTh76nECH",  # 2026 新版 HCIA/HCIP 核心
    "BV1jCdcBME6C",  # eNSP 安装教程
    "BV1qFp36HEHB",  # 华为 Datacom 数通认证教程
    "BV1Wo4y1W7BG",  # 398 集 HCIA/HCIP/HCIE 系统课
    "BV1eWQtBwEHv",  # 00 后在职 2 个月速通 HCIP 经验
    "BV1RyKQ6RE8D",  #  HCIP 自学可以过吗 / 过来人经验
    "BV1TMHQ6LEFT",  #  HCIP 过了但题库几乎一样（争议）
    "BV1xN4y1b7zU",  #  HCIA/HCIP 考试一句话说明
    "BV1TEgk64EMN",  # 备考 Datacom 完整考试流程梳理
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
    "Referer": "https://www.bilibili.com/",
}


def get_json(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fmt(ts):
    return datetime.fromtimestamp(ts).strftime("%Y-%m-%d") if ts else "日期不明"


def main():
    result = {"crawled_at": datetime.now().strftime("%Y-%m-%d"), "videos": []}
    for bvid in BVIDS:
        try:
            view = get_json(f"https://api.bilibili.com/x/web-interface/view?bvid={bvid}")
            if view.get("code") != 0:
                continue
            v = view["data"]
            aid = v["aid"]
            video = {
                "bvid": bvid,
                "aid": aid,
                "title": v["title"],
                "pubdate": fmt(v["pubdate"]),
                "url": f"https://www.bilibili.com/video/{bvid}/",
                "comments": [],
            }
            reply = get_json(
                f"https://api.bilibili.com/x/v2/reply?type=1&oid={aid}&sort=2&ps=20&pn=1"
            )
            roots = (reply.get("data") or {}).get("replies") or []
            for r in roots:
                item = {
                    "rpid": str(r["rpid"]),
                    "parent_rpid": "0",
                    "uname": r["member"]["uname"],
                    "level": r["member"]["level_info"]["current_level"],
                    "like": r.get("like", 0),
                    "date": fmt(r.get("ctime")),
                    "text": r["content"]["message"],
                }
                video["comments"].append(item)
                if r.get("rcount", 0) > 0:
                    sub = get_json(
                        f"https://api.bilibili.com/x/v2/reply/reply?type=1&oid={aid}&root={r['rpid']}&ps=10&pn=1"
                    )
                    for s in ((sub.get("data") or {}).get("replies") or [])[:6]:
                        video["comments"].append(
                            {
                                "rpid": str(s["rpid"]),
                                "parent_rpid": str(r["rpid"]),
                                "uname": s["member"]["uname"],
                                "level": s["member"]["level_info"]["current_level"],
                                "like": s.get("like", 0),
                                "date": fmt(s.get("ctime")),
                                "text": s["content"]["message"],
                            }
                        )
                    time.sleep(0.3)
            result["videos"].append(video)
            print(f"{bvid}: {len(video['comments'])} comments")
        except Exception as exc:  # noqa: BLE001
            print(f"{bvid}: skipped ({exc})")
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"saved -> {OUT}")


if __name__ == "__main__":
    main()
