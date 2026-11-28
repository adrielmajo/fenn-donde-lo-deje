"""¿Dónde lo dejé?: remembers what you were doing when you got up from the PC
and, when you come back, opens the notch with it and a button to put it all
back (windows to the front, closed apps reopened, recent files)."""
import datetime as dt
import os
import threading
import time

import sys

import fenn

for _s in (sys.stdin, sys.stdout, sys.stderr):  # Fenn speaks UTF-8 JSON
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass
import i18n
import win

app = fenn.Plugin()
cfg = {"ausencia_min": 5, "abrir_al_volver": True, **(app.load("config", {}) or {})}
OPTS = [2, 5, 10, 15]
EN = {
    "Fuera desde las {h}": "Away since {h}",
    "Lo dejaste en {app}": "You left off in {app}",
    "Vigilando": "Watching",
    "¿Dónde lo dejé?": "Where was I?",
    "Has vuelto tras {m} min (te fuiste a las {h}).": "You're back after {m} min (you left at {h}).",
    "ESTABAS EN": "YOU WERE IN",
    "Volver a dejarlo todo como estaba": "Put everything back the way it was",
    "Olvidar esta pausa": "Forget this break",
    "Cuando te levantes del PC más de {m} min, aquí verás qué estabas haciendo al volver.":
        "When you step away from the PC for more than {m} min, you'll see here what you were doing when you come back.",
    "VENTANAS": "WINDOWS",
    "ir": "go", "reabrir": "reopen",
    "ARCHIVOS QUE USABAS": "FILES YOU WERE USING",
    "PAUSAS RECIENTES": "RECENT BREAKS",
    "Ausencia a partir de": "Away after",
    "Abrir al volver": "Open when I'm back",
}
T = i18n.Lang(app, EN)
RECENT = os.path.join(os.environ.get("APPDATA", ""), r"Microsoft\Windows\Recent")

lock = threading.Lock()
live = {"snap": None}                     # updated while you are at the PC
state = app.load("estado", {"away": False, "left_at": 0, "back_at": 0, "snap": None,
                            "recent": [], "pausas": []})
state["away"] = False
seen = {"unseen": False}


def snapshot():
    wins = win.app_windows()[:7]
    fg = win.foreground()
    fg_d = None
    if fg and fg[4] and fg[3].lower() not in win.SHELL:
        fg_d = {"hwnd": int(fg[0]), "app": fg[3], "title": fg[4], "exe": fg[2]}
    elif wins:
        fg_d = {k: wins[0][k] for k in ("hwnd", "app", "title", "exe")}
    return {"fg": fg_d, "wins": wins, "at": time.time()}


def recent_files(before, span=4 * 3600, n=6):
    out = []
    try:
        for f in os.scandir(RECENT):
            if not f.name.lower().endswith(".lnk"):
                continue
            stem = f.name[:-4]
            if "." not in stem:          # folders and odd shortcuts have no extension
                continue
            m = f.stat().st_mtime
            if before - span <= m <= before + 5:
                out.append({"name": stem, "path": f.path, "at": m})
    except OSError:
        pass
    out.sort(key=lambda r: r["at"], reverse=True)
    return out[:n]


def watcher():
    last_snap = 0
    while True:
        time.sleep(1)
        try:
            idle = win.idle_seconds()
            limit = cfg["ausencia_min"] * 60
            with lock:
                if not state["away"]:
                    if idle < 3 and time.time() - last_snap > 5:
                        s = snapshot()
                        if s["fg"]:
                            live["snap"] = s
                        last_snap = time.time()
                    elif idle >= limit and live["snap"] and not win.fullscreen_foreground():
                        # (a fullscreen video or game without input is not "away")
                        left = time.time() - idle
                        state.update(away=True, left_at=left, back_at=0, snap=live["snap"],
                                     recent=recent_files(left))
                        app.save("estado", state)
                        threading.Thread(target=draw, daemon=True).start()
                elif idle < 2:
                    now = time.time()
                    state.update(away=False, back_at=now)
                    state["pausas"] = ([{"left": state["left_at"], "back": now,
                                         "app": (state["snap"] or {}).get("fg", {}).get("app", "")}]
                                       + state.get("pausas", []))[:12]
                    app.save("estado", state)
                    seen["unseen"] = True
                    if cfg["abrir_al_volver"]:
                        app.show()
                    app.badge_pulse()
                    threading.Thread(target=draw, daemon=True).start()
        except Exception as e:
            app.log(f"watcher: {e}", "error")


def clock(ts):
    return dt.datetime.fromtimestamp(ts).strftime("%H:%M") if ts else "--:--"


def short(s, n=48):
    return s if len(s) <= n else s[: n - 1] + "…"


def restore_one(w):
    if win.window_alive(w["hwnd"]):
        return win.bring_to_front(w["hwnd"])
    # The window is gone: reopen the app if it isn't running at all.
    running = {x["exe"].lower() for x in win.app_windows()}
    if w.get("exe") and w["exe"].lower() not in running and os.path.exists(w["exe"]):
        os.startfile(w["exe"])
        return True
    return False


def restore_all():
    snap = state.get("snap") or {}
    wins = list(snap.get("wins", []))
    for w in reversed(wins):      # bottom first, so the top one ends on top
        restore_one(w)
        time.sleep(0.15)
    fg = snap.get("fg")
    if fg and win.window_alive(fg["hwnd"]):
        win.bring_to_front(fg["hwnd"])


def draw():
    with lock:
        snap = state.get("snap") if not state["away"] else state.get("snap")
        cur = live["snap"]
        away, left, back = state["away"], state["left_at"], state["back_at"]
        recent = list(state.get("recent", []))
        pausas = list(state.get("pausas", []))
    base = snap or cur
    fg = (base or {}).get("fg") or {}

    if away:
        tile_sub = T("Fuera desde las {h}", h=clock(left))
    elif back and snap:
        tile_sub = T("Lo dejaste en {app}", app=fg.get('app', '?'))
    else:
        tile_sub = T("Vigilando")
    app.tile(fenn.row([
        fenn.icon("compass", size=26, color="accent", fill=seen["unseen"]),
        fenn.column([
            fenn.text(T("¿Dónde lo dejé?"), size="small", color="dim", bold=True),
            fenn.text(short(tile_sub, 30), wrap=False),
        ], gap=0),
    ], gap=8, align="center"))

    kids = []
    if back and snap:
        mins = max(1, int((back - left) / 60))
        kids.append(fenn.text(T("Has vuelto tras {m} min (te fuiste a las {h}).", m=mins, h=clock(left)),
                              size="small", color="dim"))
        kids.append(fenn.card([
            fenn.text(T("ESTABAS EN"), size="small", color="dim", bold=True),
            fenn.text(f"{fg.get('app', '?')}", size="title", bold=True, color="accent"),
            fenn.text(short(fg.get("title", ""), 90), wrap=True),
        ], padding=12, gap=2))
        kids.append(fenn.row([
            fenn.button("restaurar", label=T("Volver a dejarlo todo como estaba"),
                        icon="arrow-counter-clockwise", primary=True),
            fenn.spacer(),
            fenn.button("olvidar", icon="x", tooltip=T("Olvidar esta pausa")),
        ], align="center"))
    else:
        kids.append(fenn.text(T("Cuando te levantes del PC más de {m} min, aquí verás qué estabas haciendo al volver.",
                                m=cfg['ausencia_min']),
                              size="small", color="dim", wrap=True))

    wins = (base or {}).get("wins", [])
    if wins:
        kids.append(fenn.text(T("VENTANAS"), size="small", color="dim", bold=True))
        rows = []
        for i, w in enumerate(wins):
            alive = win.window_alive(w["hwnd"])
            rows.append(fenn.item(f"w{i}", w["app"], subtitle=short(w["title"], 70),
                                  icon="app-window" if alive else "arrow-square-out",
                                  trailing=T("ir") if alive else T("reabrir")))
        kids.append(fenn.list_view(rows))
    if recent and back:
        kids.append(fenn.text(T("ARCHIVOS QUE USABAS"), size="small", color="dim", bold=True))
        kids.append(fenn.list_view([
            fenn.item(f"f{i}", short(r["name"], 60), icon="file", trailing=clock(r["at"]))
            for i, r in enumerate(recent)]))
    if pausas:
        kids.append(fenn.text(T("PAUSAS RECIENTES"), size="small", color="dim", bold=True))
        kids.append(fenn.text("   ".join(
            f"{clock(p['left'])}–{clock(p['back'])} ({max(1, int((p['back'] - p['left']) / 60))} min)"
            for p in pausas[:5]), size="small", color="faint", wrap=True))
    kids.append(fenn.divider())
    kids.append(fenn.row([
        fenn.text(T("Ausencia a partir de"), size="small", color="dim"),
        fenn.chips("umbral", [f"{m} min" for m in OPTS],
                   OPTS.index(cfg["ausencia_min"]) if cfg["ausencia_min"] in OPTS else 1),
        fenn.spacer(),
        fenn.toggle("auto", cfg["abrir_al_volver"], label=T("Abrir al volver")),
    ], align="center", gap=8))
    kids.append(fenn.row([fenn.spacer(), T.chips()], align="center"))
    app.page(fenn.column(kids, gap=8, scroll=True))


T.on_change(lambda: draw())


@app.on("restaurar")
def _(e):
    app.close_page()
    threading.Thread(target=restore_all, daemon=True).start()


@app.on("olvidar")
def _(e):
    with lock:
        state.update(back_at=0, snap=None, recent=[])
        app.save("estado", state)
    draw()


@app.on("umbral")
def _(e):
    cfg["ausencia_min"] = OPTS[e["value"]["index"]]
    app.save("config", cfg)
    draw()


@app.on("auto")
def _(e):
    cfg["abrir_al_volver"] = bool(e.get("value"))
    app.save("config", cfg)
    draw()


@app.on_message("event")
def _(e):
    i = str(e.get("id", ""))
    base = (state.get("snap") if state.get("back_at") else None) or live["snap"] or {}
    if i.startswith("w") and i[1:].isdigit():
        wins = base.get("wins", [])
        k = int(i[1:])
        if k < len(wins):
            app.close_page()
            restore_one(wins[k])
    elif i.startswith("f") and i[1:].isdigit():
        k = int(i[1:])
        rec = state.get("recent", [])
        if k < len(rec) and os.path.exists(rec[k]["path"]):
            os.startfile(rec[k]["path"])


@app.on_message("page_open")
def _(m):
    if seen["unseen"]:
        seen["unseen"] = False
        app.clear_badge()
    draw()


app.every(10, lambda: draw() if app.page_open else None)
app.every(60, draw)
threading.Thread(target=watcher, daemon=True).start()
draw()
app.run()
