"""char-stand-video 公共函数：项目根与路径、hexid、Cypher 执行、帧文件、预乘 alpha 换算、ffmpeg。

立绘的读图 / 外接框 / YuNet 眼位三个函数（imread_rgba / bbox_alpha / detect_eyes）在文件头从项目根的
.claude/scripts/standing_anchor.py import——锚点（平静立绘 static=1）的度量、状态与合格判据也归那个脚本。

所有脚本都用系统解释器的隔离模式跑：D:/python/python.exe -I <脚本> …
（隔离模式下脚本目录不在 sys.path 里，所以每个脚本开头先把自己的目录插进去再 import common。）
"""
import glob
import hashlib
import json
import os
import re
import subprocess
import sys

import numpy as np
from PIL import Image

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL_NAME = os.path.basename(SKILL_DIR)
# 工作区目录名写死，不从 SKILL_NAME 推：立绘视频分两个 skill（char-stand-video 生成、standing-video-finish
# 抠像并进游戏），下游 skill 复用这里的模块，两边必须落在同一个工作区——着装档案 outfits/、安装报告、
# 验证日志都在里面，按 skill 名各开一个会让下游找不到上游写的东西。
WORK_DIR_NAME = "char-stand-video"
# 立绘的读图 / 外接框 / YuNet 眼位归项目根的 .claude/scripts/standing_anchor.py 一份——锚点的度量与合格判据
# 也在那里（出锚点图的 char-stand-designer 与本 skill 共用）。这里按原名字再导出，下游脚本不用改。
sys.path.insert(0, os.path.normpath(os.path.join(SKILL_DIR, "..", "..", "scripts")))
from standing_anchor import PERSON_H, bbox_alpha, detect_eyes, imread_rgba  # noqa: E402,F401

# 本机环境的默认值；都能用命令行参数覆盖（见各脚本的 --help）
DEFAULTS = {
    "python": "D:/python/python.exe",
    "ffmpeg": "D:/ffmpeg/bin/ffmpeg.exe",
    "godot": "D:/godot/Godot_v4.7.1-stable_win64_console.exe",
    "comfy_root": "D:/comfyui/ComfyUI_windows_portable/ComfyUI",
    "comfy_server": "http://127.0.0.1:8188",
    "unet": "minimax_h3_fl2va_pruned_int8_convrot.safetensors",
    "clip": "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors",
    "vae": "minimax_h3_video_vae_fp16.safetensors",
    "canvas": "1024x1664",       # 生成画幅 = 立绘原画 1024x1536 + 头顶余量
    "top_pad": 128,
    "bg": "00FF00",              # 键色
    "soft": "48,160",            # 原画 alpha 软阈值
    "person_h": PERSON_H,        # 游戏里静态立绘的人物高（process_portrait.py）
    "head_ratio": 7.5,
    "tail_limit": 4.0,           # 末 3 帧平均帧间差超过它 → 加长重出一版
    "raised_ratio": 0.95,        # 眼到脚底 / 同着装中位数 低于它 → 判为举手立绘
    "fade": 0.15,                # 进游戏时每段从当前画面淡入到第 0 帧的秒数
}

STATUS_TEXT = {-1: "作废", 0: "待生成", 10: "待审", 11: "批准"}


def utf8_stdio():
    """Windows 下管道/重定向的默认编码可能是 GBK；统一成 UTF-8，免得中文输出变乱码。
    同时改成按行刷新：输出重定向进日志文件时默认是攒满一块才写，盯不到进度。"""
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)
        except Exception:
            pass


def hold_awake():
    """告诉 Windows「系统需要保持运行」并重置空闲计时（不改任何电源设置，屏幕照常可以关）。
    本机接电源时 4 小时无操作会自动睡眠，几小时的批跑到点就会停，所以监控循环里反复登记它。"""
    if os.name != "nt":
        return False
    import ctypes
    ES_CONTINUOUS, ES_SYSTEM_REQUIRED = 0x80000000, 0x00000001
    try:
        return bool(ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS | ES_SYSTEM_REQUIRED))
    except Exception:
        return False


# ── 路径 ────────────────────────────────────────────────────────
def project_root(cli=None):
    """项目根（Asset/）：--root 参数 > 环境变量 PROXYLOVE_ROOT > 本 skill 目录向上三层（skills/ 与 .claude/）。"""
    root = cli or os.environ.get("PROXYLOVE_ROOT") or os.path.abspath(os.path.join(SKILL_DIR, "..", "..", ".."))
    if not os.path.isdir(os.path.join(root, ".claude", "scripts")):
        raise SystemExit("项目根不对（找不到 .claude/scripts）: %s" % root)
    return os.path.abspath(root)


def work_dir(root):
    return os.path.join(root, ".tmp", WORK_DIR_NAME)


def rel(root, path):
    """绝对路径 → 项目根相对路径（正斜杠），写进图里的路径字段用这个形态。"""
    return os.path.relpath(os.path.abspath(path), os.path.abspath(root)).replace("\\", "/")


def abs_path(root, path):
    return os.path.abspath(path if os.path.isabs(path) else os.path.join(root, path))


def costume_dir_of(image_path):
    """立绘原画路径 06_角色美术/<char>/<ds>/<costume>/立绘/<stand>.png → 着装目录（项目根相对）。"""
    parts = str(image_path).replace("\\", "/").split("/")
    try:
        i = parts.index("立绘")
    except ValueError:
        raise SystemExit("立绘路径里没有「立绘」一段，推不出着装目录: %s" % image_path)
    return "/".join(parts[:i])


# ── hexid / 雪花 id ─────────────────────────────────────────────
def _use_project_scripts():
    """把项目根的 .claude/scripts 放进 sys.path（snowflake_base62 在那里）。用到时才做，免得 import 期就依赖项目根。"""
    d = os.path.join(project_root(), ".claude", "scripts")
    if d not in sys.path:
        sys.path.insert(0, d)


def to_hexid(base62_id):
    _use_project_scripts()
    from snowflake_base62 import to_hexid as _f
    return _f(base62_id.strip())


def from_hexid(hexid):
    _use_project_scripts()
    from snowflake_base62 import from_hexid as _f
    return _f(hexid.strip())


def new_ids(n, root):
    """生成 n 个新的雪花 Base62 id（经 snowflake_base62.py，保持与全项目同一生成器）。"""
    out = run([sys.executable, "-I", os.path.join(root, ".claude", "scripts", "snowflake_base62.py"),
               "-n", str(n), "-q"], cwd=root)
    ids = [x.strip() for x in out.split() if x.strip()]
    if len(ids) != n:
        raise RuntimeError("要 %d 个新 id，只拿到 %d 个" % (n, len(ids)))
    return ids


# ── Cypher（经 .claude/scripts/cypher_exec.py，与全项目同一个入口）────
def q(v):
    """Cypher 字符串字面量：单引号，转义反斜杠与单引号。None → null。"""
    if v is None:
        return "null"
    return "'" + str(v).replace("\\", "\\\\").replace("'", "\\'") + "'"


def cypher(stmt, root):
    """单条查询，返回 JSON 行列表。工作目录必须是项目根（cypher_exec 从那里向上找 settings.json）。"""
    proc = subprocess.run([sys.executable, os.path.join(root, ".claude", "scripts", "cypher_exec.py"),
                           "-c", stmt, "--json"], cwd=root, capture_output=True, text=True, encoding="utf-8",
                          stdin=subprocess.DEVNULL)
    out = proc.stdout or ""
    start, end = out.find("["), out.rfind("]")
    if start == -1 or end == -1:
        raise RuntimeError("cypher_exec 没有返回 JSON（退出码 %s）\nstderr: %s\nstdout: %s"
                           % (proc.returncode, proc.stderr, out))
    return json.loads(out[start:end + 1])


def cypher_multi(statements, root):
    """多语句单事务（每条必须以 ; 结尾——cypher_exec 只按分号切分语句）；任一失败整体回滚。"""
    for s in statements:
        if not s.rstrip().endswith(";"):
            raise RuntimeError("多语句里的每一条都要以 ; 结尾: %r" % s[:80])
    proc = subprocess.run([sys.executable, os.path.join(root, ".claude", "scripts", "cypher_exec.py"),
                           "--stdin", "--multi"], cwd=root, input="\n".join(statements), capture_output=True,
                          text=True, encoding="utf-8")
    if proc.returncode != 0:
        raise RuntimeError("写图失败（退出码 %s）:\n%s" % (proc.returncode, proc.stderr))


# ── 进程 / 文件 ─────────────────────────────────────────────────
def run(cmd, cwd=None, timeout=None):
    """跑子进程并返回 stdout。子进程一律不读标准输入（ffmpeg 会吞调用方的输入）。"""
    r = subprocess.run(cmd, cwd=cwd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                       text=True, encoding="utf-8", errors="replace", timeout=timeout)
    if r.returncode != 0:
        raise RuntimeError("命令失败（退出码 %d）: %s\n%s" % (r.returncode, " ".join(os.path.basename(c) for c in cmd[:4]),
                                                          (r.stderr or "")[-2500:]))
    return r.stdout


def load_json(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_json(path, obj, indent=1):
    """原子写：先写同目录下的临时文件，再 os.replace 顶替。中途被打断（看门狗中断、进程被杀）不会留下截断的 JSON——
    那种半截文件在重跑时会让 load_json 抛 JSONDecodeError，比没有文件更糟。"""
    path = os.path.abspath(path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, ensure_ascii=False, indent=indent)
        f.write("\n")
    os.replace(tmp, path)


def encode_mp4(ffmpeg, raw, name, fps):
    """用原片帧编码可播放的 mp4（raw/<运行名>/<运行名>.mp4）。帧图是无损母版；这个 mp4 是同一批帧的可播放副本
    （H.264，质量档 12，肉眼无损）——dashboard 审批看的就是它。"""
    out = os.path.join(raw, name + ".mp4")
    run([ffmpeg, "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-framerate", "%.6g" % fps, "-start_number", "1",
         "-i", os.path.join(raw, "f_%05d_.png"), "-c:v", "libx264", "-preset", "medium", "-crf", "12",
         "-pix_fmt", "yuv420p", "-movflags", "+faststart", out])
    return out


def approx_key(rgb, bg, lo, hi, amin):
    """numpy 版「多余键色」近似抠像，与 key_frames.key_chain 的 ffmpeg 滤镜链是同一组公式，只是不存帧、不做去溢色。
    生成阶段用它在**键色底原片**上把指标先算一遍（末帧像不像立绘、人物有没有整体漂、结尾还在不在动），
    这样人在 dashboard 批准之前就能看到复查表。rgb 是 uint8 (H, W, 3)，bg 是 (R, G, B) 的键色。
    返回 (alpha uint8 (H, W), 反除背景色之后的 RGB uint8)。

    键色主导通道（2026-11-30 蓝幕支线）：量哪个分量比其余两个高出一截——绿键 00FF00 → G 通道，
    蓝键 0000FF → B 通道；两支公式与 key_chain 的 ffmpeg 表达式逐通道一致。

    两处要和 ffmpeg 对齐，否则边缘像素会对不上（拿 23 段成品帧逐像素比过）：
      - 截断取整（astype(uint8)），不是四舍五入；
      - 过渡带宽和键色写成 ffmpeg 表达式里那个格式的数（"%.6g" / "%.1f"）——0.8 - 0.2 在浮点里是 0.6000000000000001，
        直接拿来算，恰好落在档位边界的两千多个像素会差 1 级。"""
    f = np.asarray(rgb, np.float64)
    kr, kg, kb = (int(v) for v in bg)
    if kg >= kb:        # 绿键（默认）
        kdelta = float("%.1f" % float(kg - max(kr, kb)))
        cov = (kdelta - (f[..., 1] - np.maximum(f[..., 0], f[..., 2]))) / kdelta
    else:               # 蓝键
        kdelta = float("%.1f" % float(kb - max(kr, kg)))
        cov = (kdelta - (f[..., 2] - np.maximum(f[..., 0], f[..., 1]))) / kdelta
    w = float("%.6g" % (hi - lo))
    a8 = (255.0 * np.clip((cov - lo) / w, 0.0, 1.0)).astype(np.uint8)
    af = a8.astype(np.float64) / 255.0
    bgf = np.asarray((kr, kg, kb), np.float64)
    out = np.clip((f - (1.0 - af)[..., None] * bgf) / np.maximum(af, amin)[..., None], 0.0, 255.0).astype(np.uint8)
    return a8, out


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def frame_files(d):
    """目录里的 f_00001_.png … 按帧号排序。帧文件名用程序拼，别手打。"""
    return sorted(glob.glob(os.path.join(d, "f_*.png")),
                  key=lambda p: int(re.search(r"f_(\d+)_", os.path.basename(p)).group(1)))


# ── 图像（中文路径安全）──────────────────────────────────────────
# imread_rgba / bbox_alpha / detect_eyes 在文件头从 .claude/scripts/standing_anchor.py import，这里不再定义。
def imwrite(path, arr):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    Image.fromarray(np.ascontiguousarray(arr)).save(path)


def to_pm(rgba_u8):
    f = rgba_u8.astype(np.float32) / 255.0
    return np.concatenate([f[..., :3] * f[..., 3:4], f[..., 3:4]], axis=-1)


def from_pm(pm):
    a = np.clip(pm[..., 3:4], 1e-4, 1.0)
    out = np.concatenate([np.clip(pm[..., :3] / a, 0, 1), np.clip(pm[..., 3:4], 0, 1)], axis=-1)
    return (out * 255.0 + 0.5).astype(np.uint8)


def phase_shift(a, b):
    """b 相对 a 平移了多少（亚像素）：频域互相关，峰值抛物线插值。a/b 为同尺寸二维亮度。返回 (dy, dx)。"""
    win = np.outer(np.hanning(a.shape[0]), np.hanning(a.shape[1]))
    fa, fb = np.fft.fft2((a - a.mean()) * win), np.fft.fft2((b - b.mean()) * win)
    cps = fa * np.conj(fb)
    cps /= np.abs(cps) + 1e-9
    r = np.real(np.fft.ifft2(cps))
    iy, ix = np.unravel_index(np.argmax(r), r.shape)
    h, w = r.shape
    out = []
    for i, n, axis in ((iy, h, 0), (ix, w, 1)):
        c = r[:, ix] if axis == 0 else r[iy, :]     # y 方向：沿峰所在的列看；x 方向：沿峰所在的行看
        m, p = c[(i - 1) % n], c[(i + 1) % n]
        denom = (m - 2 * c[i] + p)
        sub = 0.5 * (m - p) / denom if abs(denom) > 1e-12 else 0.0
        v = i + float(np.clip(sub, -0.5, 0.5))
        out.append(v - n if v > n / 2 else v)
    return float(out[0]), float(out[1])      # 纯 Python float（numpy 的 bool/float 进不了 json）


def luma_pm(pm):
    return pm[..., 0] * 0.299 + pm[..., 1] * 0.587 + pm[..., 2] * 0.114


def soft_alpha(a, lo, hi):
    """alpha 软阈值（smoothstep）：低于 lo 置 0、高于 hi 置 255。原画没有一个是全不透明的像素，轮廓外还有极淡光晕。"""
    x = np.clip((a.astype(np.float32) - lo) / float(hi - lo), 0.0, 1.0)
    return x * x * (3.0 - 2.0 * x) * 255.0


def over(rgba_u8, alpha_u8, bg):
    """把透明底图合成到纯色底上：输出色 = 原色 × alpha + 底色 × (1 − alpha)。返回 uint8 RGB。"""
    a = alpha_u8.astype(np.float32)[..., None] / 255.0
    comp = rgba_u8[..., :3].astype(np.float32) * a + np.asarray(bg, np.float32)[None, None, :] * (1.0 - a)
    return np.clip(comp + 0.5, 0, 255).astype(np.uint8)


def parse_size(s):
    w, h = (int(v) for v in str(s).lower().split("x"))
    return w, h


def parse_hex(s):
    s = str(s).lstrip("#")
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def cjk_font(size):
    """给图上写中文用（PIL 的默认字体写不了中文，会变成方框）。"""
    from PIL import ImageFont
    for p in ("C:/Windows/Fonts/msyh.ttc", "C:/Windows/Fonts/simhei.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def ffmpeg_path(override=None):
    p = override or os.environ.get("PROXYLOVE_FFMPEG") or DEFAULTS["ffmpeg"]
    if not os.path.exists(p):
        raise SystemExit("找不到 ffmpeg: %s（用 --ffmpeg 指定）" % p)
    return p
