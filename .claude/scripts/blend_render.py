# -*- coding: utf-8 -*-
"""blend_render.py —— EEVEE 中性渲染：每个 Scene 一张 render.png（i2i 用）+ 一张 render_slots.png（主审用）。

在 Blender 内运行（经 blend_run.py 拉起）：
    blender -b <loc>.blend --python blend_render.py -- --scene <hexid> [--scene ...]
按相机切换：只留该 Scene 的 lights_<hexid> 与它声明的物件变体，world 取这组灯的环境光
（Blender 的 world 是场景级，室内外同在一个 blend 里必须这样做）。
产物 <loc>/<spot>/<scene>/background/{render.png, render_slots.png}，外加总览 <loc>/preview.png。都不入库。
"""
import sys
import time
from pathlib import Path

import bpy
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from blend_rules import cli_scenes, hex_lin, slot_shapes  # noqa: E402


def _lin(h):
    return np.array(hex_lin(h)[:3], dtype=np.float32)


def slots_overlay(src: Path, dst: Path):
    """在图上叠立绘三槽与对话框，位置同游戏里。形状表在 blend_rules.slot_shapes（驱动给成图叠界面区用的是同一份）。
    Blender 里没有 PIL，用 numpy 画；数组的低行是画幅底部。"""
    img = bpy.data.images.load(str(src))
    w, h = img.size
    px = np.empty(w * h * 4, dtype=np.float32)
    img.pixels.foreach_get(px)
    a = px.reshape(h, w, 4)
    colors = {"39d0ff": _lin("39d0ff"), "ff4fd8": _lin("ff4fd8")}
    for x0, y0, x1, y1, color, alpha in slot_shapes(w, h):
        sl = a[h - y1:h - y0, x0:x1, :3]
        sl[:] = sl * (1 - alpha) + colors[color] * alpha
    out = bpy.data.images.new("render_slots", w, h, alpha=False)
    out.pixels.foreach_set(px)
    out.filepath_raw, out.file_format = str(dst), "PNG"
    out.save()
    bpy.data.images.remove(out)
    bpy.data.images.remove(img)


def stats(path: Path):
    """渲染图的曝光概况：线性亮度均值、过曝与死黑占比。"""
    img = bpy.data.images.load(str(path))
    px = np.empty(img.size[0] * img.size[1] * 4, dtype=np.float32)
    img.pixels.foreach_get(px)
    bpy.data.images.remove(img)
    rgb = px.reshape(-1, 4)[:, :3]
    lum = rgb @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
    return f"亮度均值 {lum.mean():.3f} 过曝 {(rgb.max(axis=1) > 0.99).mean() * 100:.1f}% 死黑 {(lum < 0.005).mean() * 100:.1f}%"


def render(scene, sid):
    cam = bpy.data.objects.get("cam_" + sid)
    if cam is None:
        print(f"RENDER_ERROR {sid} 找不到相机 cam_{sid}")
        return False
    for ob in bpy.data.objects:
        if ob.get("scenes"):
            ob.hide_render = sid not in list(ob["scenes"])
    for col in bpy.data.collections:
        if col.name.startswith("lights_"):
            col.hide_render = col.name != "lights_" + sid
    lc = bpy.data.collections["lights_" + sid]
    bg = next(n for n in scene.world.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs["Color"].default_value, bg.inputs["Strength"].default_value = (*lc["world_color"], 1.0), lc["world_strength"]
    for mat in bpy.data.materials:                      # 发光体强度 = 物件 glow × 这组灯的 emission_boost
        n = mat.node_tree.nodes.get("boost") if mat.node_tree else None
        if n:
            n.outputs[0].default_value = lc["emission_boost"]
    scene.camera = cam
    ims = scene.render.image_settings
    ims.media_type, ims.file_format, ims.color_mode, ims.color_depth = "IMAGE", "PNG", "RGB", "8"
    out = Path(bpy.data.filepath).parent / cam["spot_id"] / sid / "background"     # <loc>/<spot>/<scene>/background
    out.mkdir(parents=True, exist_ok=True)
    scene.render.filepath = str(out / "render.png")
    t = time.time()
    bpy.ops.render.render(write_still=True)
    slots_overlay(out / "render.png", out / "render_slots.png")
    print(f"RENDER_OK {sid} {out / 'render.png'} {time.time() - t:.1f}s {stats(out / 'render.png')}")
    return True


def contact_sheet(paths, dst: Path, cols=3):
    """全部 render_slots.png 拼成一张总览图（半分辨率），一眼看全。"""
    tiles = []
    for p in paths:
        img = bpy.data.images.load(str(p))
        w, h = img.size
        px = np.empty(w * h * 4, dtype=np.float32)
        img.pixels.foreach_get(px)
        bpy.data.images.remove(img)
        tiles.append(px.reshape(h, w, 4)[::2, ::2])       # 数组低行是画幅底部，直接按行拼
    if not tiles:
        return
    th, tw = tiles[0].shape[:2]
    rows = []
    for i in range(0, len(tiles), cols):
        row = tiles[i:i + cols]
        rows.append(np.concatenate(row + [np.zeros((th, tw, 4), dtype=np.float32)] * (cols - len(row)), axis=1))
    sheet = np.concatenate(rows, axis=0)
    out = bpy.data.images.new("contact_sheet", sheet.shape[1], sheet.shape[0], alpha=False)
    out.pixels.foreach_set(sheet.ravel())
    out.filepath_raw, out.file_format = str(dst), "PNG"
    out.save()
    bpy.data.images.remove(out)
    print(f"RENDER_SHEET {dst}")


def main():
    sids = cli_scenes()
    if not sids:
        print("RENDER_ERROR 需要 --scene <hexid>")
        sys.exit(1)
    scene = bpy.context.scene
    ok = all([render(scene, sid) for sid in sids])
    loc_dir = Path(bpy.data.filepath).parent
    contact_sheet([loc_dir / bpy.data.objects["cam_" + s]["spot_id"] / s / "background" / "render_slots.png" for s in sids],
                  loc_dir / "preview.png")
    print(f"RENDER_DONE {len(sids)} {'ok' if ok else 'has_error'}")


main()
