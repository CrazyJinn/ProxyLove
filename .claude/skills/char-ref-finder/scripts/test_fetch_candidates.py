"""fetch_candidates.py 离线单测（不打外网，不碰图数据库）。"""

from __future__ import annotations

import io
import json
from pathlib import Path
import sys

from PIL import Image
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fetch_candidates as fc  # noqa: E402


def _make_jpeg(w: int, h: int, color=(120, 140, 160)) -> bytes:
    buf = io.BytesIO()
    Image.new("RGB", (w, h), color=color).save(buf, "JPEG", quality=85)
    return buf.getvalue()


def test_parse_pakutaso_and_exclude_ai():
    sample_html = """
    <ul class="masonry">
      <li class="masonry_box"><article class="photoEntries">
        <a href="https://www.pakutaso.com/20260101001post-1001.html">
          <figure><img src="https://cdn.pakutaso.com/shared/img/thumb/aliceDSC_001_TP_V4.jpg?width=500" alt="正面 笑顔 若い女性"></figure>
        </a>
      </article></li>
      <li class="masonry_box"><article class="photoEntries">
        <a href="https://www.pakutaso.com/20260101002post-1002.html">
          <figure><img src="https://cdn.pakutaso.com/shared/img/thumb/ai_002_TP_V4.jpg?width=500" alt="AI生成の若い女性"></figure>
        </a>
      </article></li>
      <li class="masonry_box"><article class="photoEntries">
        <a href="https://www.pakutaso.com/20260101003post-1003.html">
          <figure><img src="https://cdn.pakutaso.com/shared/img/thumb/bobIMG_009_TP_V4.jpg?width=500" alt="スーツ 男性 ポートレート"></figure>
        </a>
      </article></li>
    </ul>
    """
    items = fc.parse_pakutaso_search_html(sample_html)
    assert len(items) == 2
    assert items[0]["series_hint"] == "alicedsc"
    assert items[1]["series_hint"] == "bobimg"
    assert fc.upgrade_pakutaso_thumb(items[0]["thumb_url"]) == (
        "https://www.pakutaso.com/shared/img/thumb/aliceDSC_001_TP_V.jpg"
    )


def test_round_robin_by_series():
    entries = [
        {"source_url": "u1", "series_hint": "a"},
        {"source_url": "u2", "series_hint": "a"},
        {"source_url": "u3", "series_hint": "b"},
        {"source_url": "u4", "series_hint": "c"},
    ]
    out = [e["source_url"] for e in fc.round_robin_by_series(entries)]
    assert out == ["u1", "u3", "u4", "u2"]


def test_extract_pexels_id():
    assert fc.extract_pexels_id("https://www.pexels.com/photo/young-woman-standing-18153968/") == "18153968"
    assert fc.extract_pexels_id("https://images.pexels.com/photos/774909/pexels-photo-774909.jpeg") == "774909"
    assert fc.extract_pexels_id("26733218") == "26733218"
    assert fc.extract_pexels_id("https://example.com/no-id") is None


def test_fetch_and_finalize_end_to_end(tmp_path):
    char_id = "0564d4eda7c00001"
    search_html = """
    <article class="photoEntries">
      <a href="https://www.pakutaso.com/20260101001post-1001.html">
        <img src="https://cdn.pakutaso.com/shared/img/thumb/aaa_001_TP_V4.jpg?width=500" alt="男性A">
      </a>
    </article>
    <article class="photoEntries">
      <a href="https://www.pakutaso.com/20260101002post-1002.html">
        <img src="https://cdn.pakutaso.com/shared/img/thumb/bbb_002_TP_V4.jpg?width=500" alt="小图男性B">
      </a>
    </article>
    """.encode("utf-8")

    big_a = _make_jpeg(1200, 900, (10, 20, 30))
    small_b = _make_jpeg(600, 400, (40, 50, 60))
    big_px = _make_jpeg(1000, 1500, (70, 80, 90))

    def fake_fetcher(url: str) -> bytes:
        if "pakutaso.com/search.html" in url:
            return search_html
        if "aaa_001_TP_V.jpg" in url:
            return big_a
        if "bbb_002_TP_V.jpg" in url:
            return small_b
        if "pexels-photo-123456.jpeg" in url:
            return big_px
        raise RuntimeError(f"unexpected url: {url}")

    r_pk = fc.fetch_pakutaso_candidates(
        char_id, ["正面 男性"], asset_root=tmp_path, fetcher=fake_fetcher
    )
    assert r_pk["downloaded"] == 1
    assert r_pk["skipped"] == 1  # 小图被 min_edge=800 拒绝

    r_px = fc.fetch_pexels_candidates(
        char_id,
        ["https://www.pexels.com/photo/man-standing-123456/"],
        asset_root=tmp_path,
        fetcher=fake_fetcher,
    )
    assert r_px["downloaded"] == 1
    assert r_px["total_in_pool"] == 2

    # 预先放一张旧图，验证 finalize 会清掉旧残留
    cache_dir = tmp_path / ".cache" / "ref-image-candidates" / char_id
    cache_dir.mkdir(parents=True, exist_ok=True)
    (cache_dir / "99.jpg").write_bytes(b"stale")

    spec = {
        "query_note": "中年男性测试",
        "shortfall": "仅测试 2 张",
        "items": [
            {
                "pool_id": "pk_01",
                "model_hint": "模特A",
                "readability": "正面清晰大半身",
                "vibe_fit": "沉稳务实",
                "rating": 5,
                "note": "首选",
            },
            {
                "pool_id": "px_01",
                "model_hint": "模特B",
                "readability": "正面全身清晰",
                "vibe_fit": "偏年轻一点",
                "rating": 4,
                "note": "备选",
            },
        ],
    }
    fin = fc.finalize_candidates(char_id, "林梦爸爸", spec, asset_root=tmp_path)
    assert fin["count"] == 2
    assert not (cache_dir / "99.jpg").exists()
    assert (cache_dir / "01.jpg").is_file()
    assert (cache_dir / "02.jpg").is_file()
    meta = json.loads((cache_dir / "candidates.json").read_text(encoding="utf-8"))
    assert [it["filename"] for it in meta["items"]] == ["01.jpg", "02.jpg"]
    assert meta["items"][0]["rating"] == 5
    md = (cache_dir / "审阅单.md").read_text(encoding="utf-8")
    assert "林梦爸爸" in md and "仅测试 2 张" in md and "01.jpg" in md
    # 默认清理暂存池
    assert not (tmp_path / ".tmp" / "ref-finder" / char_id).exists()


def test_finalize_rejects_over_limit(tmp_path):
    char_id = "0564d4eda7c00001"
    with pytest.raises(ValueError, match="不能超过"):
        fc.finalize_candidates(
            char_id,
            "测试",
            {"items": [{"pool_id": f"pk_{i:02d}"} for i in range(11)]},
            asset_root=tmp_path,
        )


def test_pool_ids_never_restart_and_finalize_reuses_previous_batch(tmp_path):
    """暂存池清空后重新抓图不与上一批重号；续改单张时 reuse 沿用上一批定稿，失败不动旧图。"""
    char_id = "0564d4eda7c00001"
    blobs = {
        "111": _make_jpeg(1200, 900, (10, 20, 30)),
        "222": _make_jpeg(1200, 900, (200, 10, 10)),
        "333": _make_jpeg(1200, 900, (10, 200, 10)),
    }

    def fake_fetcher(url: str) -> bytes:
        photo_id = url.split("pexels-photo-")[1].split(".")[0]
        return blobs[photo_id]

    def fetch(num: str) -> dict:
        return fc.fetch_pexels_candidates(
            char_id, [f"https://www.pexels.com/photo/x-{num}/"],
            asset_root=tmp_path, fetcher=fake_fetcher,
        )

    assert fetch("111")["new_items"][0]["pool_id"] == "px_01"
    assert fetch("222")["new_items"][0]["pool_id"] == "px_02"
    fc.finalize_candidates(
        char_id, "测试",
        {"items": [{"pool_id": "px_01", "rating": 5}, {"pool_id": "px_02", "rating": 4}]},
        asset_root=tmp_path,
    )
    cache_dir = tmp_path / ".cache" / "ref-image-candidates" / char_id
    meta1 = json.loads((cache_dir / "candidates.json").read_text(encoding="utf-8"))
    assert [it["pool_id"] for it in meta1["items"]] == ["px_01", "px_02"]
    assert meta1["pool_seq"] == {"px": 2}
    kept_bytes = (cache_dir / "01.jpg").read_bytes()

    # 暂存池已随定稿清空：再抓图从 px_03 接着排，不与上一批重号
    assert fetch("333")["new_items"][0]["pool_id"] == "px_03"

    # 续改：01 沿用上一批定稿，02 换成新抓的 px_03
    fin = fc.finalize_candidates(
        char_id, "测试",
        {"items": [
            {"pool_id": "px_01", "reuse": True, "rating": 5},
            {"pool_id": "px_03", "rating": 3},
        ]},
        asset_root=tmp_path,
    )
    assert fin["reused"] == 1
    meta2 = json.loads((cache_dir / "candidates.json").read_text(encoding="utf-8"))
    assert [it["pool_id"] for it in meta2["items"]] == ["px_01", "px_03"]
    assert meta2["pool_seq"] == {"px": 3}
    assert (cache_dir / "01.jpg").read_bytes() == kept_bytes  # 沿用的那张原样复制
    assert sorted(p.name for p in cache_dir.glob("*.jpg")) == ["01.jpg", "02.jpg"]
    assert not (cache_dir / ".staging").exists()

    # reuse 指向上一批没有的 pool_id → 报错，且已有候选原封不动
    with pytest.raises(ValueError, match="上一批定稿"):
        fc.finalize_candidates(
            char_id, "测试", {"items": [{"pool_id": "px_09", "reuse": True}]},
            asset_root=tmp_path,
        )
    assert sorted(p.name for p in cache_dir.glob("*.jpg")) == ["01.jpg", "02.jpg"]
    assert json.loads((cache_dir / "candidates.json").read_text(encoding="utf-8"))["items"] == meta2["items"]
