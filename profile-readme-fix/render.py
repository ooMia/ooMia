# -*- coding: utf-8 -*-
"""BEFORE / AFTER comparison of ooMia/ooMia profile README (PIL)."""
from PIL import Image, ImageDraw, ImageFont

F_REG = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"
F_MONO = "/usr/share/fonts/pickle-hwp/NotoSansMonoCJKkr-Regular.ttf"
_cache = {}
def F(size, mono=False):
    k = (size, mono)
    if k not in _cache:
        _cache[k] = ImageFont.truetype(F_MONO if mono else F_REG, size)
    return _cache[k]

def tw(d, s, size, mono=False):
    return d.textlength(s, font=F(size, mono))

def text(d, xy, s, size, color, bold=False, mono=False, anchor="la"):
    f = F(size, mono)
    x, y = int(round(xy[0])), int(round(xy[1]))
    if bold:
        d.text((x, y), s, font=f, fill=color, stroke_width=1, stroke_fill=color, anchor=anchor)
    else:
        d.text((x, y), s, font=f, fill=color, anchor=anchor)

def rr(d, box, r, fill, outline=None, width=1):
    b = tuple(int(round(v)) for v in box)
    d.rounded_rectangle(b, radius=int(r), fill=fill, outline=outline, width=int(width))

def pill(d, x, y, label, color, size=11.5, h=27, fg="#ffffff"):
    """Draw a shields-like flat pill; returns width."""
    w = int(tw(d, label, size, mono=True) + 26)
    rr(d, (x, y, x + w, y + h), 4, color)
    text(d, (x + 13, y + h / 2), label, size, fg, mono=True, anchor="lm")
    return w

def status_chip(d, x, y, label, ok=True):
    bg, fg, bd = ("#dcfce7", "#15803d", "#86efac") if ok else ("#ffe4e6", "#be123c", "#fda4af")
    w = int(tw(d, label, 10.5) + 16)
    rr(d, (x, y, x + w, y + 20), 10, bg, bd, 1)
    text(d, (x + 8, y + 10), label, 10.5, fg, bold=True, anchor="lm")
    return w

def broken(d, cx, y, pw, title, detail, alt_note):
    h = 54
    box = (cx - pw / 2, y, cx + pw / 2, y + h)
    rr(d, box, 8, "#fff1f2", "#f43f5e", 2)
    # dashed look: inner white line
    rr(d, (box[0] + 4, box[1] + 4, box[2] - 4, box[3] - 4), 5, None, "#fda4af", 1)
    text(d, (cx, y + 16), title, 12.5, "#9f1239", bold=True, anchor="mm")
    text(d, (cx, y + 32), detail, 10.5, "#be123c", mono=True, anchor="mm")
    text(d, (cx, y + 45), alt_note, 9.5, "#e11d48", anchor="mm")
    return h

def streak_card(d, cx, y, pw):
    h = 66
    rr(d, (cx - pw / 2, y, cx + pw / 2, y + h), 10, "#0d1117", "#30363d", 1)
    text(d, (cx, y + 22), "GitHub Streak  ·  oomia  ·  theme=dark", 12.5, "#c9d1d9", bold=True, anchor="mm")
    text(d, (cx, y + 42), "streak-stats.demolab.com  —  HTTP 200 SVG (7143 B)", 10.5, "#8b949e", mono=True, anchor="mm")
    return h

# badge data: (label, color)
B_MAIN_OLD = [("Java", "#ED8B00"), ("Spring Boot", "#6DB33F"), ("docker", "#0db7ed"), ("python", "#3670A0"), ("typescript", "#007ACC")]
B_SUB_OLD = [("Solidity", "#363636"), ("mysql", "#4479A1"), ("Next", "#000000"), ("nestjs", "#E0234E"), ("AWS", "#FF9900"), ("Redis", "#DC382D")]

B_CORE = [("Java", "#ED8B00"), ("Spring Boot", "#6DB33F"), ("typescript", "#007ACC"), ("python", "#3670A0"), ("Nushell", "#4E9A06")]
B_INFRA = [("docker", "#0db7ed"), ("Cloudflare", "#F38020"), ("Terraform", "#7B42BC"), ("Caddy", "#1F88C0"), ("GitHub Actions", "#2088FF"), ("OpenBao", "#1A1A1A")]
B_EARLIER = [("mysql", "#4479A1"), ("Redis", "#DC382D"), ("AWS", "#FF9900"), ("Next", "#000000"), ("nestjs", "#E0234E"), ("Solidity", "#363636")]

LINKS = [
    ("Blog  ·  oomia.github.io", "#2f81f7"),
    ("Portfolio  ·  oomia.github.io/portfolio/", "#6f42c1"),
    ("TIL  ·  Knowledge & Playbooks", "#24292f"),
]

def draw_badges_row(d, x, y, maxw, badges, size=10.5, h=26, gap=5):
    """Flow badges with wrap; returns (new_y, height_used)."""
    cx, cy = x, y
    for label, color in badges:
        w = int(tw(d, label, size, mono=True) + 22)
        if cx + w > x + maxw and cx > x:
            cx = x
            cy += h + gap
        rr(d, (cx, cy, cx + w, cy + h), 4, color)
        text(d, (cx + 11, cy + h / 2), label, size, "#ffffff", mono=True, anchor="lm")
        cx += w + gap
    cy += h
    return cy

W = 1480
M = 32
GAP = 20
PW = (W - 2 * M - GAP) // 2
PH_PAD = 18
CX_OFF = PW // 2
INNER = PW - 2 * PH_PAD - 16

H = 2000
img = Image.new("RGB", (W, H), "#f6f8fc")
d = ImageDraw.Draw(img)

# ---------- header ----------
text(d, (M, 22), "ooMia/ooMia · README.md — 깨진 배지 제거 및 프로필 현행화", 25, "#1f2a44", bold=True)
text(d, (M, 60), "base  main @ 8b4bf7e  →  PR chore/remove-broken-profile-badges   ·   2026-12-29 라이브 요청 실측   ·   README.md 1개 파일만 변경 (+34 / -34 lines)", 12.5, "#566780")
y0 = 96

# ---------- panel headers ----------
def panel_frame(x, title, right, good):
    top = y0
    rr(d, (x, top, x + PW, top + 42), 12, "#eefcf3" if good else "#fff1f2", "#86efac" if good else "#f3a3ad", 1)
    rr(d, (x + 1, top + 34, x + PW - 1, top + 44), 3, "#ffffff")
    text(d, (x + 16, top + 21), title, 13.5, "#166534" if good else "#9f1239", bold=True, anchor="lm")
    text(d, (x + PW - 16, top + 21), right, 11, "#166534" if good else "#9f1239", mono=True, anchor="rm")
    return top + 42

LX = M
RX = M + PW + GAP

# ================= LEFT (BEFORE) =================
y = panel_frame(LX, "BEFORE — main (8b4bf7e)", "README.md · 3415 B", False)
cx = LX + CX_OFF

# hits
yy = y + 20
w = pill(d, int(cx - 60), yy, "hits: 7 / 2221", "#2ea44f")
status_chip(d, int(cx - 60) + w + 6, yy + 3, "200 OK", True)
y = yy + 27 + 14

# ghstats card broken
dh = broken(d, cx, y, int(INNER * 0.92), "GitHub Stats — ghstats.dev/api/card", "HTTP 500 · <title>Error</title> · 616 B", '<img alt="GitHub Stats">')
y += dh + 8

# mini comment note
rr(d, (cx - INNER * 0.46, y, cx + INNER * 0.46, y + 36), 8, "#f8fafc", "#cbd5e1", 1)
text(d, (cx - INNER * 0.46 + 10, y + 18), "<!-- Mini Badges --> ghstats.dev/api/mini × 7 (stars/commits/prs/…)", 10.5, "#64748b", mono=True, anchor="lm")
y += 36 + 4
text(d, (cx, y + 10), "주석 처리된 블록 — 제거", 10.5, "#be123c", bold=True, anchor="mm")
y += 24

# Skills heading
text(d, (cx, y + 16), "🚀 Skills".replace("🚀 ", ""), 19, "#1f2328", bold=True, anchor="mm")
y += 32

dh = broken(d, cx, y, int(INNER * 0.92), "Top Languages — ghstats.dev/api/langs", "HTTP 500 · <title>Error</title> · 616 B", 'alt="Top Languages"')
y += dh + 10

# skills table old (2 rows)
for label, badges in [("Main Skills", B_MAIN_OLD), ("Sub Skills", B_SUB_OLD)]:
    row_h = 26 + 6 + 26 + 12
    rr(d, (LX + PH_PAD + 8, y, LX + PW - PH_PAD - 8, y + row_h), 6, "#ffffff", "#e2e8f0", 1)
    lw = 122
    rr(d, (LX + PH_PAD + 8, y, LX + PH_PAD + 8 + lw, y + row_h), 6, "#f8fafc", "#e2e8f0", 1)
    text(d, (LX + PH_PAD + 8 + lw / 2, y + row_h / 2), label, 12.5, "#1f2328", bold=True, anchor="mm")
    bx = LX + PH_PAD + 8 + lw + 10
    draw_badges_row(d, bx, y + 9, INNER - lw - 22, badges)
    y += row_h + 4

y += 8
text(d, (cx, y + 14), "Activity", 19, "#1f2328", bold=True, anchor="mm")
y += 30
dh = broken(d, cx, y, int(INNER * 0.92), "Activity (90d) — ghstats.dev/api/sparkline", "HTTP 500 · <title>Error</title> · 616 B", 'alt="Activity (90d)"')
y += dh + 10
hh = streak_card(d, cx, y, int(INNER * 0.92))
y += hh + 10
dh = broken(d, cx, y, int(INNER * 0.92), "Solved.ac Profile — github-readme-solvedac", "HTTP 404 · 2 B · link solved.ac/hs1891179 → 403 CF", 'alt="Solved.ac Profile"')
y += dh + 14
left_bottom = y

# ================= RIGHT (AFTER) =================
y = panel_frame(RX, "AFTER — this PR", "README.md · 3441 B", True)
cx = RX + CX_OFF

yy = y + 18
text(d, (cx, yy + 10), "Backend → Multi-agent workflows, IaC & self-hosted ops.", 13.5, "#1f2328", bold=True, anchor="mm")
y = yy + 26

w = pill(d, int(cx - 60), y, "hits: 7 / 2221", "#2ea44f")
status_chip(d, int(cx - 60) + w + 6, y + 3, "200 OK", True)
y += 27 + 12

# link badges
bx = cx - INNER / 2
row1_y = y
for label, color in LINKS[:2]:
    w = int(tw(d, label, 11, mono=True) + 26)
    rr(d, (bx, y, bx + w, y + 27), 4, color)
    text(d, (bx + 13, y + 13), label, 11, "#ffffff", mono=True, anchor="lm")
    bx += w + 6
y += 27 + 6
bx = cx - INNER / 2
label, color = LINKS[2]
w = int(tw(d, label, 11, mono=True) + 26)
rr(d, (bx, y, bx + w, y + 27), 4, color)
text(d, (bx + 13, y + 13), label, 11, "#ffffff", mono=True, anchor="lm")
text(d, (bx + w + 10, y + 13), "links: 200 / 200 / 200", 10.5, "#15803d", mono=True, anchor="lm")
y += 27 + 14

text(d, (cx, y + 14), "Skills", 19, "#1f2328", bold=True, anchor="mm")
y += 30
for label, badges in [("Core", B_CORE), ("Infra & Agent Ops", B_INFRA), ("Earlier", B_EARLIER)]:
    # compute height by simulating wrap
    cxr, nrows = bx0 = RX + PH_PAD + 8 + 118 + 10, 1
    curx = cxr
    for lab, col in badges:
        w = int(tw(d, lab, 10.5, mono=True) + 22)
        if curx + w > RX + PW - PH_PAD - 8 - 10 and curx > cxr:
            curx = cxr
            nrows += 1
        curx += w + 5
    row_h = nrows * 26 + (nrows - 1) * 5 + 18
    rr(d, (RX + PH_PAD + 8, y, RX + PW - PH_PAD - 8, y + row_h), 6, "#ffffff", "#e2e8f0", 1)
    lw = 122
    rr(d, (RX + PH_PAD + 8, y, RX + PH_PAD + 8 + lw, y + row_h), 6, "#f8fafc", "#e2e8f0", 1)
    if label == "Infra & Agent Ops":
        text(d, (RX + PH_PAD + 8 + lw / 2, y + row_h / 2 - 8), "Infra &", 12.5, "#1f2328", bold=True, anchor="mm")
        text(d, (RX + PH_PAD + 8 + lw / 2, y + row_h / 2 + 9), "Agent Ops", 12.5, "#1f2328", bold=True, anchor="mm")
    else:
        text(d, (RX + PH_PAD + 8 + lw / 2, y + row_h / 2), label, 12.5, "#1f2328", bold=True, anchor="mm")
    draw_badges_row(d, RX + PH_PAD + 8 + lw + 10, y + 9, INNER - lw - 22, badges, size=10.5, h=26, gap=5)
    y += row_h + 5

y += 10
text(d, (cx, y + 14), "Activity", 19, "#1f2328", bold=True, anchor="mm")
y += 30
hh = streak_card(d, cx, y, int(INNER * 0.92))
y += hh + 14
# live URL check strip
rr(d, (RX + PH_PAD + 8, y, RX + PW - PH_PAD - 8, y + 36), 8, "#eefcf3", "#86efac", 1)
text(d, (cx, y + 18), "README 내 라이브 URL 25/25 → HTTP 200  ·  깨진 배지 0  ·  ghstats / solved.ac 참조 0", 11.5, "#166534", bold=True, anchor="mm")
y += 36 + 14
right_bottom = y

# ---------- footer ----------
fy = max(left_bottom, right_bottom) + 18
FW = (W - 2 * M - GAP) // 2
# left box
box_h = 108
rr(d, (M, fy, M + FW, fy + box_h), 10, "#fff5f6", "#fda4af", 1)
text(d, (M + 16, fy + 12), "제거 — 2026-12-29 실측 실패", 13.5, "#9f1239", bold=True)
lines_rm = [
    "• ghstats.dev/api/card · langs · sparkline  →  HTTP 500 · <title>Error</title> (각 616 B)",
    "• ghstats.dev/api/mini 주석 블록 7종",
    "• github-readme-solvedac.hyp3rflow.vercel.app  →  HTTP 404 (2 B)",
    "  (solved.ac/hs1891179 링크  →  HTTP 403 Cloudflare challenge)",
]
ly = fy + 36
for s in lines_rm:
    text(d, (M + 16, ly), s, 11, "#7f1d1d", mono=True)
    ly += 17

# right box
rr(d, (M + FW + GAP, fy, W - M, fy + box_h), 10, "#f2fbf6", "#86efac", 1)
text(d, (M + FW + GAP + 16, fy + 12), "유지 · 갱신 — 라이브 URL 25/25 HTTP 200", 13.5, "#166534", bold=True)
lines_keep = [
    "• 유지: hits.oomia.click (200, 1296 B) · streak-stats.demolab.com (200, 7143 B)",
    "• 추가: 블로그 oomia.github.io (200) · 포트폴리오 /portfolio/ (200) · github.com/ooMia/TIL (200)",
    "• Skills 3계층: Core 5 · Infra & Agent Ops 6 · Earlier 6  (shields.io 배지 20종 전부 200)",
    "• 1줄 소개: Backend → Multi-agent workflows, IaC & self-hosted ops.",
]
ly = fy + 36
for s in lines_keep:
    text(d, (M + FW + GAP + 16, ly), s, 11, "#14532d")
    ly += 17

total_h = fy + box_h + 26
img = img.crop((0, 0, W, total_h))
out = "/workspace/work/ooMia-profile-fix-assets/profile-readme-before-after.png"
img.save(out)
print("saved", out, img.size)
