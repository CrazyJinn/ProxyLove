# 批跑：按清单逐段做「首尾帧对齐 → 生成 → 原片自检 → 产物落到视频节点的目录 → 写图（status=10）」，可中断续跑。
#
# 流程到 status=10 为止：抠像、进游戏是批准之后的事，归 standing-video-finish
# （2026-11-29 用户裁定：人在 dashboard 看绿底视频审批，批准 10→11 / 驳回 10→-1）。
#
# 用法（从项目根跑；长批次放后台，输出写文件，别接管道）：
#   python -I batch_run.py check                                    执行前自检（服务、模型、ffmpeg、队列、磁盘）
#   python -I batch_run.py run --plan <plan.json> --motions <motions.tsv> [--only <立绘键,…>] [--frames 39] [--long 73]
#                                   [--no-long] [--no-graph] [--anchor <临时锚点>] [--force]
#                                   [--retry N]      N ≥ 1：运行名带 _rN、种子加 1000×N（换种子重出）
# 每一段：
#   1. 对齐合成两端点（align_endpoints.py），拷进 ComfyUI input 并校验；
#   2. 按 FL2VA 模板拼这一段、这个帧数的提示词；
#   3. h3_run.py 提交并监控（看门狗），成功后自动做原片自检（key_frames.py --raw-only：编码绿底 mp4、
#      在原片上把指标量一遍、出原片拼图。**不抠像**）；
#   4. 产物落进视频节点目录：video.mp4、raw/<运行名>/（原片帧 + 原视频 + endpoints/ + sheet_raw.png + raw_check.json）、
#      prompt.md、run.json、report.json（stage = raw）；上一版的成品帧挪到它那个运行名的 raw/ 下留着，不删；
#   5. 写图：prompt_path + video_path + status=10，frames_path 置空（--no-graph 时不写，产物放 .tmp 的工作区）；
#   6. 末 3 帧平均帧间差仍大于 tail_limit → 再出一版更长的（--long），两版原片都留，采用长的那版。
#
# 续跑与重出——只认 status，不认「文件在不在」（文件在不代表这一版还有效）：
#   - 批跑开始时重新读图取每个视频节点的 status，不信可能已经过期的 plan.json（几小时的批次里人可能已经在 dashboard 批过 / 驳过）；
#   - status = 11（已批准）的段不做：批准过的视频不覆盖，要重做先 graph.py redo；
#   - 盘上已有同一运行名的完整产物时：节点是 10 且图里路径与盘上一致 → 跳过（续跑）；
#     节点是 0 / 没有 status（落盘成功、写图失败的那一次）→ 不重新生成，只补写图；
#     节点是 -1（被驳回 / 被级联作废）→ 照常重新生成并覆盖，旧原片挪成 raw/<运行名>_old<k>/ 留底；
#   - adopt 之前再查一次 status：是 11 就不覆盖节点目录（防长版重出时人刚好批了短版）。
# 锚点（首帧，平静立绘 static=1）的图归 char-stand-designer 出，本 skill 不出任何图：着装档案里 anchor_ok 不是真的段在这里直接拦下（先跑 anchor.py check --plan），
# 且开跑前按锚点节点重查一次 status——档案是快照，中间锚点被驳回就过期了。
# 已有同一运行名完整产物的自动跳过；服务端队列不空或存在 logs/STOP_BATCH 就停。循环里的子进程一律不读标准输入。
import argparse
import datetime
import os
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common  # noqa: E402
import gen_prompts  # noqa: E402
import graph  # noqa: E402
import metrics  # noqa: E402

PY = [sys.executable, "-I"]
# 端点图：喂给模型的首尾帧（键色底）、透明底参照、对齐记录。跟着原片一起存在 raw/<运行名>/endpoints/，
# 这样批准之后「抠像」不依赖 .tmp 工作区里的中间文件
ENDPOINT_FILES = ("first.png", "last.png", "first_rgba.png", "last_rgba.png", "align.json")


def log(msg):
    print("[%s] %s" % (time.strftime("%H:%M:%S"), msg), flush=True)


def call_logged(cmd, log_path, cwd):
    """跑子进程，输出追加进日志文件；返回退出码。子进程不读标准输入。"""
    os.makedirs(os.path.dirname(os.path.abspath(log_path)), exist_ok=True)
    with open(log_path, "a", encoding="utf-8", errors="replace") as lf:
        lf.write("\n===== %s =====\n$ %s\n" % (datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), " ".join(cmd)))
        lf.flush()
        r = subprocess.run(cmd, cwd=cwd, stdin=subprocess.DEVNULL, stdout=lf, stderr=subprocess.STDOUT)
    return r.returncode


def comfy_stats(server):
    import requests
    s = requests.Session()
    s.trust_env = False
    st = s.get(server + "/system_stats", timeout=15).json()
    q = s.get(server + "/queue", timeout=15).json()
    argv = (st.get("system") or {}).get("argv") or []
    out_dir = None
    for i, a in enumerate(argv):
        if a == "--output-directory" and i + 1 < len(argv):
            out_dir = argv[i + 1]
        elif a.startswith("--output-directory="):
            out_dir = a.split("=", 1)[1]
    dev = (st.get("devices") or [{}])[0]
    return {"vram_total": dev.get("vram_total", 0) / 2 ** 30, "vram_free": dev.get("vram_free", 0) / 2 ** 30,
            "queue": len(q.get("queue_running", [])) + len(q.get("queue_pending", [])), "output_dir": out_dir,
            "version": (st.get("system") or {}).get("comfyui_version", "?")}


def find_model(models_dir, name):
    for base, _, files in os.walk(models_dir):
        if name in files:
            return os.path.join(base, name)
    return None


def model_dirs(comfy_root):
    """模型可能放的地方：ComfyUI/models/ 下的各子目录，以及 extra_model_paths.yaml 里登记的外部目录（本机权重放在 D:/model/MiniMax-H3）。
    返回 {"unet": [目录…], "clip": [...], "vae": [...]}。"""
    kinds = {"unet": ("diffusion_models", "unet"), "clip": ("text_encoders", "clip"), "vae": ("vae",)}
    dirs = {k: [os.path.join(comfy_root, "models", s) for s in subs] for k, subs in kinds.items()}
    yml = os.path.join(comfy_root, "extra_model_paths.yaml")
    if os.path.exists(yml):
        import re
        with open(yml, encoding="utf-8") as f:
            text = f.read()
        bases = re.findall(r"^\s*base_path:\s*(\S+)", text, re.M)
        pairs = re.findall(r"^\s*(diffusion_models|text_encoders|vae):\s*(\S+)", text, re.M)
        alias = {"diffusion_models": "unet", "text_encoders": "clip", "vae": "vae"}
        for b in bases:
            for kind_dir, sub in pairs:
                dirs[alias[kind_dir]].append(os.path.join(b, sub.rstrip("/")))
    return dirs


def server_models(server):
    """服务端自己报的可用模型清单（按节点定义里的候选值）。服务没起时返回 None。"""
    import requests
    s = requests.Session()
    s.trust_env = False
    info = s.get(server + "/object_info", timeout=180).json()
    def opts(node, field):
        v = info[node]["input"]["required"][field][0]
        return set(v if isinstance(v, list) else (v or {}).get("options") or [])
    return {"unet": opts("UNETLoader", "unet_name"), "clip": opts("CLIPLoader", "clip_name"),
            "vae": opts("VAELoader", "vae_name")}


def cmd_check(args, root):
    work = args.work or os.path.join(common.work_dir(root), "work")
    want_out = os.path.join(work, "comfy_out")
    ok = True

    def item(good, label, detail=""):
        nonlocal ok
        ok = ok and good
        print("%s %-22s %s" % ("OK  " if good else "FAIL", label, detail))

    srv_models = None
    try:
        st = comfy_stats(args.server)
        item(True, "ComfyUI 服务", "v%s，显存 %.1f/%.1f GB 空闲" % (st["version"], st["vram_free"], st["vram_total"]))
        same = st["output_dir"] and os.path.normcase(os.path.abspath(st["output_dir"])) == os.path.normcase(os.path.abspath(want_out))
        item(bool(same), "服务端输出目录", "%s%s" % (st["output_dir"], "" if same else "  ← 应为 %s（服务要用 --output-directory \"%s\" 启动）" % (want_out, want_out)))
        item(st["queue"] == 0, "服务端队列", "运行中+排队 %d" % st["queue"])
        try:
            srv_models = server_models(args.server)
        except Exception as e:
            print("     （服务端的模型清单没取到：%r，改查磁盘）" % (e,))
    except Exception as e:
        item(False, "ComfyUI 服务", "连不上 %s：%r（起服务的命令见 references/环境与接口.md）" % (args.server, e))
    dirs = model_dirs(args.comfy_root)
    for key, label in (("unet", "扩散模型"), ("clip", "文本编码器"), ("vae", "视频 VAE")):
        name = common.DEFAULTS[key]
        if srv_models is not None:
            item(name in srv_models[key], label, "%s%s" % (name, "" if name in srv_models[key] else "  ← 不在服务端的候选清单里"))
            continue
        hit = [d for d in dirs[key] if os.path.exists(os.path.join(d, name))]
        item(bool(hit), label, hit[0] if hit else "在 %s 下都找不到 %s" % ("；".join(dirs[key]), name))
    p = common.DEFAULTS["ffmpeg"]
    item(os.path.exists(p), "ffmpeg", p)
    yunet = "99_game/tools/face_detection_yunet.onnx"
    item(os.path.exists(common.abs_path(root, yunet)), "YuNet 眼位模型", yunet)
    stop = os.path.join(work, "logs", "STOP_BATCH")
    item(not os.path.exists(stop), "STOP_BATCH", "不存在" if not os.path.exists(stop) else "存在 ← 上次中断留下的，处理完原因后删掉它")
    free = shutil.disk_usage(root).free / 2 ** 30
    item(free >= 20, "磁盘余量", "%.1f GB（项目根所在盘）" % free)
    print("自检%s" % ("通过" if ok else "没过：先处理上面标 FAIL 的项"))
    return 0 if ok else 1


def store_endpoints(src, raw_dir):
    """把这一段的端点图存进原片目录 raw/<运行名>/endpoints/。"""
    dst = os.path.join(raw_dir, "endpoints")
    os.makedirs(dst, exist_ok=True)
    for f in ENDPOINT_FILES:
        if os.path.exists(os.path.join(src, f)):
            shutil.copyfile(os.path.join(src, f), os.path.join(dst, f))
    return dst


def products_complete(od, run):
    """节点目录里这一版（运行名 run）的产物齐不齐：prompt.md / run.json / report.json / video.mp4、原片帧、端点图。
    不看 frames/——那是批准之后才有的。"""
    if not all(os.path.exists(os.path.join(od, f)) for f in ("prompt.md", "run.json", "report.json", "video.mp4")):
        return False
    if not common.frame_files(os.path.join(od, "raw", run)):
        return False
    ep = os.path.join(od, "raw", run, "endpoints")
    return all(os.path.exists(os.path.join(ep, f)) for f in ENDPOINT_FILES)


def live_video(video, root):
    """图里这个视频节点此刻的状态与三个路径字段。批跑每一步要动节点目录或写图之前都以它为准——plan.json 可能已经过期。"""
    rows = common.cypher("MATCH (v:StandingVideo {id:%s}) RETURN v.status AS status, v.prompt_path AS prompt_path, "
                         "v.video_path AS video_path, v.frames_path AS frames_path LIMIT 1" % common.q(video), root)
    return rows[0] if rows else None


def resume_decision(cur, out_dir):
    """盘上已经有这一版的完整产物时，这一段该怎么走——只看图里此刻的 status（cur 是 live_video 的结果）。
    返回 "skip"（什么都不做）/ "resave"（不重新生成，只补写图）/ "regen"（重新生成并覆盖）。
    纯函数，不碰盘也不碰图，方便拿各种 status 核对。"""
    if not cur:
        return "regen"                 # 图里查不到这个视频节点：往下走会在写图那步报错
    st = cur["status"]
    if st == 11:
        return "skip"                  # 已批准：批准过的视频不覆盖
    if st == -1:
        return "regen"                 # 被驳回 / 被级联作废：必须重新生成并覆盖
    consistent = cur["prompt_path"] == out_dir + "/prompt.md" and cur["video_path"] == out_dir + "/video.mp4"
    if st == 10 and consistent:
        return "skip"                  # 待审：这一版已经交上去了（续跑）
    return "resave"                    # 0 / 没有 status / 路径对不上：落盘成功但写图没成，补写图


def adopt(root, work, c, run, frames, out_dir, post, endpoints, rec, no_despill=None):
    """把一次成功生成的产物落进视频节点的目录。返回 (report_dict, run_json_dict)。
    落完之后节点目录里是：prompt.md / run.json / report.json（原片自检版，stage = raw）/ video.mp4（绿底，审批看它）/
    raw/<运行名>/（原片帧 + 原视频 + endpoints/ + sheet_raw.png + raw_check.json）。没有 frames/：抠像是批准之后的事。
    换下来的东西一律挪走留底、不删：上一版的成品帧挪到它那个运行名的 raw/ 下；同名重出的旧原片挪成 <运行名>_old<k>/。"""
    od = os.path.abspath(out_dir) if os.path.isabs(out_dir) else common.abs_path(root, out_dir)
    os.makedirs(od, exist_ok=True)
    prev = common.load_json(os.path.join(od, "run.json"))
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    raw_src, raw_dst = os.path.join(work, "comfy_out", run), os.path.join(od, "raw", run)
    old_dst = None
    if os.path.isdir(raw_dst):
        # 同名重出（驳回 / 作废之后没换种子，或 --force）：旧原片不删——每次生成留一份
        k = 1
        while os.path.isdir("%s_old%d" % (raw_dst, k)):
            k += 1
        old_dst = "%s_old%d" % (raw_dst, k)
        shutil.move(raw_dst, old_dst)
    frames_dir = os.path.join(od, "frames")
    if os.path.isdir(frames_dir):
        if prev and prev.get("run"):
            base = old_dst if (prev["run"] == run and old_dst) else os.path.join(od, "raw", prev["run"])
            keep = os.path.join(base, "frames")
        else:
            keep = os.path.join(od, "raw", "_unknown_%s" % stamp, "frames")
        if os.path.isdir(keep):                       # 那里已经有一份换下来的成品帧了：再换下来的另起一个名字
            keep = keep + "_" + stamp
        shutil.move(frames_dir, keep)                 # 上一版的成品帧跟着它那个运行名留在 raw/ 下
    os.makedirs(os.path.dirname(raw_dst), exist_ok=True)
    shutil.move(raw_src, raw_dst)
    shutil.copyfile(os.path.join(raw_dst, run + ".mp4"), os.path.join(od, "video.mp4"))
    store_endpoints(endpoints, raw_dst)
    for src, dst in ((os.path.join(endpoints, "prompt.txt"), os.path.join(od, "prompt.md")),
                     (os.path.join(post, "sheet_raw.png"), os.path.join(raw_dst, "sheet_raw.png")),
                     (os.path.join(post, "report.json"), os.path.join(raw_dst, "raw_check.json"))):
        shutil.copyfile(src, dst)
    for f in ("preview.gif", "sheet.png", "compare.png"):
        # 上一版抠像之后的预览：成品帧已经挪走，它们跟着作废（批准后抠像时会重新出）
        if os.path.exists(os.path.join(od, f)):
            os.remove(os.path.join(od, f))
    align = common.load_json(os.path.join(endpoints, "align.json")) or {}
    report = metrics.build_node_report(
        "raw", run, common.load_json(os.path.join(post, "report.json"), {}) or {}, align,
        {k: rec.get(k) for k in ("seed", "exec_seconds", "wall_seconds", "mem_peak", "prompt_id", "status")})
    common.save_json(os.path.join(od, "report.json"), report)
    run_json = {"run": run, "frames": frames, "seed": rec.get("seed"), "seconds": round(frames / 24.0, 3),
                "prompt_sha256": common.sha256(os.path.join(od, "prompt.md")),
                "anchor_sha256": (align.get("sha256") or {}).get("anchor"),
                "stand_sha256": (align.get("sha256") or {}).get("stand"),
                "align_mode": align.get("mode"), "align_k": align.get("k"), "canvas": align.get("canvas"),
                "top_pad": align.get("top_pad"), "key_color": align.get("key_color"),
                "no_despill": no_despill,
                "model": {"unet": rec.get("unet"), "clip": rec.get("clip"), "vae": rec.get("vae"), "steps": rec.get("steps")},
                "created": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
    common.save_json(os.path.join(od, "run.json"), run_json)
    return report, run_json


def run_one(c, frames, retry, ctx):
    """做一段。返回 {"status": …, …}；status ∈ skip / done / fail / stop。"""
    root, work, args = ctx["root"], ctx["work"], ctx["args"]
    key = c["key"]
    run = "%s_L%d%s" % (c["stand"], frames, "_r%d" % retry if retry else "")
    out_dir = c["out_dir"] if not args.no_graph else os.path.join(work, "test", key)
    od = common.abs_path(root, out_dir)
    tag = "%s %s（%s）" % (c["who"], c["variant"], key)
    if os.path.exists(os.path.join(work, "logs", "STOP_BATCH")):
        log("停：存在 logs/STOP_BATCH")
        return {"status": "stop"}
    common.hold_awake()
    prev = common.load_json(os.path.join(od, "run.json"))
    if prev and prev.get("run") == run and not args.force and products_complete(od, run):
        # 盘上已有这一版的完整产物。要不要重做只看图里的 status（见文件头「续跑与重出」）
        if args.no_graph:
            log("跳过 %s：%s 已有完整产物" % (tag, run))
            return {"status": "skip", "run": run}
        cur = live_video(c["video"], root)
        decision = resume_decision(cur, out_dir)
        st = cur["status"] if cur else None
        if decision == "skip":
            log("跳过 %s：%s 已有完整产物，节点是%s" % (tag, run, "已批准" if st == 11 else "待审（10）"))
            return {"status": "skip", "run": run}
        if decision == "resave":
            # 节点是 0 / 没有 status、或图里的路径跟盘上对不上：上一次落盘成功但写图没成（或没写完）——不重新生成，只补写图
            consistent = bool(cur) and cur["prompt_path"] == out_dir + "/prompt.md" and cur["video_path"] == out_dir + "/video.mp4"
            log("%s 盘上已有 %s 的完整产物，图里是 status=%s、路径%s → 不重新生成，只补写图" % (
                tag, run, st, "一致" if consistent else "不一致"))
            ep_log = os.path.join(work, "logs", run + ".log")
            rc = call_logged(PY + [os.path.join(HERE, "graph.py"), "save", "--stand", c["stand"], "--video", c["video"],
                                   "--out-dir", out_dir], ep_log, root)
            if rc != 0:
                log("失败 %s：补写图没成功（见 %s）" % (tag, ep_log))
                return {"status": "fail", "why": "补写图失败", "log": ep_log}
            rep = common.load_json(os.path.join(od, "report.json"), {}) or {}
            return {"status": "done", "run": run, "frames": frames, "reused": True,
                    "flags": list(rep.get("flags") or []), "tail": (rep.get("motion") or {}).get("tail_mean") or 0.0,
                    "seconds": 0, "out_dir": out_dir}
        log("%s %s 的产物还在，但节点是 -1（被驳回 / 作废）→ 重新生成并覆盖，旧原片留底" % (tag, run))
    for i in range(args.queue_wait):
        if comfy_stats(args.server)["queue"] == 0:
            break
        log("  服务端队列不空，等 30 秒")
        time.sleep(30)
    else:
        log("停：服务端队列一直不空")
        return {"status": "stop"}

    prof = common.load_json(os.path.join(ctx["outfits"], c["illus_hexid"] + ".json"))
    motion = ctx["motions"].get(key.lower())
    if not prof or not motion:
        log("失败 %s：缺着装档案或动作表里的这一行" % tag)
        return {"status": "fail", "why": "缺着装档案 / 动作表"}
    if not args.anchor and not prof.get("anchor_ok"):
        # 着装档案里记着这套着装的锚点缺或不是「已批准且合格」（anchor.py check 写的快照）。锚点图归
        # char-stand-designer 出、本 skill 不出图；在这里拦下，不把十几分钟的生成花在没有合格首帧的段上
        if prof.get("anchor_state") == "待审":
            log("失败 %s：这套着装的锚点还在待审——先去 dashboard 批准（10→11）再跑" % tag)
        else:
            log("失败 %s：这套着装的锚点缺或不是已批准——出图：char-stand-designer %s；出好后重跑 anchor.py check --plan"
                % (tag, c.get("anchor_id") or ("<锚点立绘 id，查 standing_anchor.py check --illus %s>" % c["illus"])))
        return {"status": "fail", "why": "锚点缺或不是已批准"}
    if not args.anchor:
        # 档案是第 2 步的快照，中间锚点可能被驳回 / 作废——开跑前按节点重查一次（一条只读查询）
        a_rows = common.cypher("MATCH (il:IllusDesign {id:%s})-[:expands_to]->(a:StandingIllustration) "
                               "WHERE coalesce(a.static, 0) = 1 RETURN a.status AS s LIMIT 5"
                               % common.q(c["illus"]), root)
        a_st = a_rows[0]["s"] if a_rows else None
        if a_st != 11:
            log("失败 %s：锚点节点不是已批准（status=%s；10=待审，先去 dashboard 批；0/-1=要重出）" % (tag, a_st))
            return {"status": "fail", "why": "锚点不是已批准"}
    anchor = args.anchor or c["anchor"]
    if not anchor or not os.path.exists(common.abs_path(root, anchor)):
        log("失败 %s：缺锚点 %s（图归 char-stand-designer 出，本 skill 不出锚点）" % (tag, anchor))
        return {"status": "fail", "why": "缺锚点"}
    if not c["static_exists"]:
        log("失败 %s：游戏里没有这张立绘的静态图 %s" % (tag, c["static"]))
        return {"status": "fail", "why": "缺游戏静态立绘"}
    endpoints = os.path.join(work, "endpoints", c["video_hexid"] or key, run)
    key_color = (prof.get("key") or {}).get("color", common.DEFAULTS["bg"])
    w, h0 = common.parse_size(args.size)
    pad, height = common.DEFAULTS["top_pad"], h0 + common.DEFAULTS["top_pad"]
    seed = ctx["seed_base"] + c["_idx"] + 1000 * retry

    # 1. 对齐合成
    ep_log = os.path.join(work, "logs", run + ".log")
    cmd = PY + [os.path.join(HERE, "align_endpoints.py"), "--anchor", anchor, "--stand", c["image"], "--static", c["static"],
                "--out", endpoints, "--run", run, "--outfit", os.path.join(ctx["outfits"], c["illus_hexid"] + ".json"),
                "--mode", args.mode, "--size", args.size, "--top-pad", str(pad), "--bg", key_color]
    if args.no_comfy_copy:
        cmd.append("--no-comfy-copy")
    log("%s 对齐合成 → %s" % (tag, run))
    if call_logged(cmd, ep_log, root) != 0:
        log("失败 %s：对齐合成出错，见 %s" % (tag, ep_log))
        return {"status": "fail", "why": "对齐合成出错", "log": ep_log}
    # 2. 提示词（这一段、这个帧数）
    os.makedirs(endpoints, exist_ok=True)
    text = gen_prompts.build(prof, motion, frames, key_color)
    with open(os.path.join(endpoints, "prompt.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # 3. 生成 + 原片自检
    post = os.path.join(work, "out", run)
    cmd = PY + [os.path.join(HERE, "h3_run.py"), "--name", run, "--length", str(frames), "--prompt",
                os.path.join(endpoints, "prompt.txt"), "--first-frame", "char-stand-video/%s/first.png" % run,
                "--last-frame", "char-stand-video/%s/last.png" % run, "--seed", str(seed), "--width", str(w),
                "--height", str(height), "--outdir", os.path.join(work, "comfy_out"), "--logdir", os.path.join(work, "logs"),
                "--postdir", os.path.join(work, "out"), "--timeout", "10800",
                "--first-file", os.path.join(endpoints, "first.png"), "--last-file", os.path.join(endpoints, "last.png"),
                "--ref-first", os.path.join(endpoints, "first_rgba.png"), "--ref-last", os.path.join(endpoints, "last_rgba.png")]
    log("%s 提交生成 %s（%d 帧，seed %d）…日志 %s" % (tag, run, frames, seed, ep_log))
    t0 = time.time()
    if call_logged(cmd, ep_log, root) != 0 or not os.path.exists(os.path.join(post, "report.json")):
        log("失败 %s：生成或原片自检没成功，见 %s" % (tag, ep_log))
        return {"status": "fail", "why": "生成或原片自检失败", "log": ep_log}
    rec = common.load_json(os.path.join(work, "logs", run + ".json"), {}) or {}
    if os.path.exists(os.path.join(work, "logs", "STOP_BATCH")):
        log("停：看门狗留下了 STOP_BATCH")
        return {"status": "stop"}
    # 4. 落产物（动节点目录之前再看一眼图：生成期间被批准的不覆盖）
    if not args.no_graph:
        cur = live_video(c["video"], root)
        if cur and cur["status"] == 11:
            log("跳过 %s：生成期间这个视频节点已被批准（11），不覆盖节点目录；这次的原片留在 %s" % (
                tag, os.path.join(work, "comfy_out", run)))
            return {"status": "skip", "run": run, "why": "生成期间已被批准"}
    report, run_json = adopt(root, work, c, run, frames, out_dir, post, endpoints, rec,
                             no_despill=(prof.get("key") or {}).get("no_despill"))
    # 5. 写图
    if not args.no_graph:
        rc = call_logged(PY + [os.path.join(HERE, "graph.py"), "save", "--stand", c["stand"], "--video", c["video"],
                               "--out-dir", out_dir], ep_log, root)
        if rc != 0:
            log("失败 %s：产物已落盘，但写图没成功（见 %s）——重跑同一条命令会补写图，不会重新生成" % (tag, ep_log))
            return {"status": "fail", "why": "写图失败", "log": ep_log}
    fid, flags = report.get("fidelity") or {}, list(report.get("flags") or [])
    log("完成 %s %s：%d 帧，服务端 %s 秒；末帧与立绘的差距（估计）%s；首帧残余错位 %s px；节点 status=10，等 dashboard 审批" % (
        tag, run, frames, rec.get("exec_seconds"), (fid.get("last") or {}).get("rgb_mean"),
        (report.get("shift") or {}).get("residual_px")))
    for f in flags:
        log("  注意 %s：%s" % (tag, f))
    tail = (report.get("motion") or {}).get("tail_mean") or 0.0
    if tail > common.DEFAULTS["tail_limit"]:
        flags.append("末 3 帧平均帧间差 %.2f > %.1f：结尾还在动" % (tail, common.DEFAULTS["tail_limit"]))
    return {"status": "done", "run": run, "frames": frames, "flags": flags, "tail": tail, "seconds": round(time.time() - t0),
            "exec_seconds": rec.get("exec_seconds"), "out_dir": out_dir}


def cmd_run(args, root):
    work = args.work or os.path.join(common.work_dir(root), "work")
    plan = common.load_json(args.plan)
    if not plan:
        raise SystemExit("读不到清单 %s" % args.plan)
    motions = gen_prompts.read_motions(common.abs_path(root, args.motions))
    outfits = args.outfits or os.path.join(common.work_dir(root), "outfits")
    only = set(x.strip().lower() for x in args.only.split(",")) if args.only else None
    # 重新读图：plan.json 可能是几小时前写的，期间视频节点的 status 也许已经变了（人在 dashboard 批过 / 驳过）
    fresh, anomalies = graph.fetch_clips([c["stand"] for c in plan["clips"]], {}, root) if not args.no_graph else ([], [])
    by_stand = {c["stand"]: c for c in fresh}
    if anomalies:
        for a in anomalies:
            log("!! %s: %s" % (a["stand"], a["why"]))
    clips = []
    for i, c in enumerate(plan["clips"], 1):
        c["_idx"] = i
        if only and c["key"].lower() not in only:
            continue
        if c["status"] != 11:
            log("跳过 %s %s：立绘 %s" % (c["who"], c["variant"], common.STATUS_TEXT.get(c["status"], c["status"])))
            continue
        if not args.no_graph:
            f = by_stand.get(c["stand"])
            if f:
                c.update(f)                      # 视频 id / status / 产物目录都以图里此刻的为准
            if c.get("v_status") == 11:
                log("跳过 %s %s：视频已批准（11），不重做；要重做先 graph.py redo --ids %s" % (c["who"], c["variant"], c["video"]))
                continue
            if not c.get("out_dir"):
                log("跳过 %s %s：还没有视频节点（先 graph.py create）" % (c["who"], c["variant"]))
                continue
        clips.append(c)
    if not clips:
        print("没有要做的段")
        return 0
    ctx = {"root": root, "work": work, "args": args, "motions": motions, "outfits": outfits, "seed_base": args.seed_base}
    status_path = os.path.join(work, "batch_status.json")
    status = common.load_json(status_path, {}) or {}
    log("开始：%d 段，先出 %d 帧%s" % (len(clips), args.frames, "，第 %d 次重试（运行名带 _r%d，种子 +%d）" % (args.retry, args.retry, 1000 * args.retry) if args.retry else ""))
    results, todo_long = [], []
    for c in clips:
        r = run_one(c, args.frames, args.retry, ctx)
        status[c["key"] + ("_r%d" % args.retry if args.retry else "")] = r
        common.save_json(status_path, status)
        results.append((c, r))
        if r["status"] == "stop":
            break
    if not args.no_long:
        for c, r in results:
            if r["status"] == "done" and not r.get("reused") and any("结尾还在动" in f for f in r.get("flags", [])) and args.frames < args.long:
                todo_long.append(c)
    for c in todo_long:
        log("%s %s 加长到 %d 帧重出一版" % (c["who"], c["variant"], args.long))
        r = run_one(c, args.long, 0, ctx)
        status[c["key"] + "_long"] = r
        common.save_json(status_path, status)
    n_done = sum(1 for _, r in results if r["status"] == "done")
    n_fail = sum(1 for _, r in results if r["status"] == "fail")
    log("结束：完成 %d，失败 %d，跳过 %d；明细 %s" % (n_done, n_fail, sum(1 for _, r in results if r["status"] == "skip"), status_path))
    if not args.no_graph and n_done:
        log("节点现在是 10（待审）：跑 review.py 出复查表，请用户去 dashboard 看绿底视频审批；批准之后跑 standing-video-finish")
    return 1 if n_fail else 0


def main():
    common.utf8_stdio()
    ap = argparse.ArgumentParser(description="立绘视频批跑（生成到 status=10 为止）")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("check", help="执行前自检")
    p.add_argument("--server", default=common.DEFAULTS["comfy_server"])
    p.add_argument("--comfy-root", default=common.DEFAULTS["comfy_root"])
    p.add_argument("--work", default=None)
    p.add_argument("--root", default=None)
    p.set_defaults(fn=cmd_check)
    p = sub.add_parser("run", help="按清单批跑")
    p.add_argument("--plan", required=True)
    p.add_argument("--motions", required=True, help="动作表 TSV（立绘键 / 末帧姿势 / 中间过程）")
    p.add_argument("--only", default=None, help="只做这些立绘键，逗号分隔")
    p.add_argument("--frames", type=int, default=39)
    p.add_argument("--long", type=int, default=73)
    p.add_argument("--no-long", action="store_true", help="结尾还在动也不加长重出")
    p.add_argument("--no-graph", action="store_true", help="不写图；产物放 .tmp 工作区（技术验证用）")
    p.add_argument("--anchor", default=None, help="临时锚点（覆盖清单里各着装的锚点；技术验证用）")
    p.add_argument("--mode", default="auto", choices=("auto", "bbox", "eye"))
    p.add_argument("--force", action="store_true",
                   help="盘上已有同一运行名的完整产物也重新生成（旧原片挪成 raw/<运行名>_old<k>/ 留底；换种子重出请用 --retry）")
    p.add_argument("--retry", type=int, default=0,
                   help="第几次重试：运行名带 _r<N>、种子加 1000×N。每段原片都保留，所以重出要用新的运行名")
    p.add_argument("--outfits", default=None)
    p.add_argument("--work", default=None, help="工作目录，默认 .tmp/char-stand-video/work")
    p.add_argument("--server", default=common.DEFAULTS["comfy_server"])
    p.add_argument("--queue-wait", type=int, default=20, help="开跑前等服务端队列清空，最多等这么多个 30 秒")
    p.add_argument("--seed-base", type=int, default=20261400, help="种子 = 这个数 + 清单序号（重试再 +1000×次数）")
    p.add_argument("--size", default="1024x1536")
    p.add_argument("--no-comfy-copy", action="store_true")
    p.add_argument("--root", default=None)
    p.set_defaults(fn=cmd_run)
    args = ap.parse_args()
    root = common.project_root(args.root)
    if getattr(args, "anchor", None) and not getattr(args, "no_graph", False):
        # 临时锚点是技术验证用的：不带 --no-graph 会把验证产物写进图（status=10 绕过了 dashboard 审批）
        print("--anchor 临时锚点只能和 --no-graph 同用（技术验证不写图）；正式生成用清单里着装自己的锚点节点")
        return 2
    return args.fn(args, root)


if __name__ == "__main__":
    sys.exit(main())
