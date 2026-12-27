#!/usr/bin/env python3
"""Generate the README images in assets/. Edit the texts here and re-run;
do not edit the SVG files by hand.

    python3 scripts/build_readme_assets.py
"""
from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

# Design tokens (single place for every colour, size and radius).
INK, PANEL, LINE = "#14201e", "#1d2e2b", "#35504a"
TEXT, MUTED, ACCENT, CALM = "#f3ede1", "#a9bab5", "#e0a458", "#7fc4a9"
FONT = "system-ui,-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif"
R, W = 14, 1200

TRACE = ("M0 {y} h30 l15 -33 l17 66 l16 -58 l17 50 l17 -42 l18 34 l20 -17 h25 l17 -23 l20 46 "
         "l20 -34 l20 22 l23 -11 c35 0 45 -15 75 -15 s50 28 90 28 s60 -22 105 -22 s65 16 115 16 "
         "s70 -11 130 -11 s90 4 370 4")


def wrap(s, n):
    out, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > n:
            out.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    return out + [cur]


def text(x, y, s, size=18, fill=TEXT, weight=400, n=None, anchor="start", lh=1.35):
    lines = wrap(s, n) if n else [s]
    spans = "".join(f'<tspan x="{x}" dy="{0 if i == 0 else size * lh:.0f}">{escape(l)}</tspan>'
                    for i, l in enumerate(lines))
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}">{spans}</text>')


def box(x, y, w, h, fill=PANEL, stroke=LINE, dash=False):
    d = ' stroke-dasharray="7 6"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{R}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"{d}/>'


def svg(h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" '
            f'role="img" aria-label="{escape(title)}" font-family="{FONT}">'
            f'<title>{escape(title)}</title><rect width="{W}" height="{h}" rx="{R}" fill="{INK}"/>{body}</svg>\n')


T = {
    "ru": dict(
        banner_sub="Полиграфологу нужен ассистент, а не AI-детектор лжи",
        banner_kicker="ИССЛЕДОВАНИЕ РЫНКА И ПРОДУКТА · УКРАИНА · 2026",
        chips=["14 продуктовых гипотез", "9 заметок с источниками", "отчёт на русском и английском"],
        rv_title="Рейтинг идей и очередность разработки — разные вещи",
        rank="РЕЙТИНГ САМОСТОЯТЕЛЬНЫХ ИДЕЙ", order="ОЧЕРЕДНОСТЬ РАЗРАБОТКИ",
        place="место", score="баллов из 35", step="Шаг",
        ideas=[("H01", "Ассистент полиграфолога: от беседы до заключения", 25),
               ("H08", "Тренажёр чтения полиграмм для школ", 25),
               ("H14", "Ассистент для служебных расследований", 23)],
        steps=[("1", "H01 — локальный ассистент", "украинская и русская речь"),
               ("2", "H08 — тренажёр, параллельно", "можно начать без реальных дел"),
               ("3", "Модуль качества записи и слепого второго чтения", "H03 + H02; в тройку рейтинга не входит"),
               ("—", "Резервный рынок для ядра H01", "проверяется, когда появится заказчик с бюджетом")],
        vp_title="План проверки на 2–4 недели — не выполнялся",
        week="Неделя",
        weeks=[("Факты и интервью", "Ответы заказчика, пробная выгрузка с прибора, 8 интервью с практиками и 2 с преподавателями"),
               ("Два прототипа", "Ассистент на 4 постановочных беседах, тренажёр на 12 учебных фрагментах"),
               ("Замеры", "Время до готового документа в трёх режимах и ошибки, меняющие смысл"),
               ("Деньги и решение", "Участники платят сами; пороги заданы заранее")],
        crit="КРИТЕРИИ ПРОДОЛЖЕНИЯ",
        c1="H01: трое плательщиков из восьми и медианная экономия больше 10 минут на документ после вычитки",
        c2="H08: экономия времени преподавателя от 25% без роста ошибок, оплаченное первое занятие, решение о повторе с бюджетом",
    ),
    "en": dict(
        banner_sub="A polygraph examiner needs an assistant, not an AI lie detector",
        banner_kicker="MARKET AND PRODUCT RESEARCH · UKRAINE · 2026",
        chips=["14 product hypotheses", "9 sourced notes", "report in Russian and English"],
        rv_title="The ranking of ideas and the order of development differ",
        rank="RANKING OF STANDALONE IDEAS", order="ORDER OF DEVELOPMENT",
        place="place", score="points out of 35", step="Step",
        ideas=[("H01", "Examiner assistant: from interview to conclusion", 25),
               ("H08", "Chart-reading simulator for schools", 25),
               ("H14", "Assistant for internal investigations", 23)],
        steps=[("1", "H01 — a local assistant", "Ukrainian and Russian speech"),
               ("2", "H08 — the simulator, in parallel", "can start without real cases"),
               ("3", "Recording quality and blind second reading module", "H03 + H02; not in the top three of the ranking"),
               ("—", "Reserve market for the H01 core", "tested once a customer with a budget appears")],
        vp_title="Validation plan for 2–4 weeks — not carried out yet",
        week="Week",
        weeks=[("Facts and interviews", "The client's answers, a trial export from the instrument, 8 interviews with practitioners and 2 with instructors"),
               ("Two prototypes", "The assistant on 4 staged interviews, the simulator on 12 training fragments"),
               ("Measurements", "Time to a finished document in three modes, and errors that change the meaning"),
               ("Money and the decision", "The participants are the ones who pay; thresholds are set in advance")],
        crit="CRITERIA FOR CONTINUING",
        c1="H01: three payers out of eight and a median saving of more than 10 minutes per document after proofreading",
        c2="H08: at least 25% of instructor time saved with no more errors, a paid first session, a decision to repeat with a budget",
    ),
}


def banner(t):
    b = f'<path d="{TRACE.format(y=250)}" fill="none" stroke="{CALM}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" opacity=".9"/>'
    b += text(60, 70, t["banner_kicker"], 15, ACCENT, 700)
    b += text(60, 125, "lie-detector-research", 46, TEXT, 700)
    b += text(60, 170, t["banner_sub"], 24, MUTED)
    x = 60
    for c in t["chips"]:
        w = len(c) * 9.2 + 36
        b += f'<rect x="{x}" y="288" width="{w:.0f}" height="34" rx="17" fill="{PANEL}" stroke="{LINE}"/>'
        b += text(x + 18, 310, c, 15, TEXT)
        x += w + 12
    return svg(350, b, "lie-detector-research — " + t["banner_sub"])


def ranking(t):
    b = text(60, 62, t["rv_title"], 28, TEXT, 700)
    b += text(60, 112, t["rank"], 14, ACCENT, 700) + text(660, 112, t["order"], 14, ACCENT, 700)
    ys = [130, 240, 350, 460]
    for (code, name, sc), row in zip(t["ideas"], [0, 1, 3]):
        y = ys[row]
        b += box(60, y, 480, 90)
        b += text(84, y + 38, code, 24, CALM, 700) + text(160, y + 34, name, 17, TEXT, 600, n=30)
        b += text(520, y + 76, f"{sc} {t['score']}", 13, MUTED, anchor="end")
        b += f'<path d="M540 {y+45} H660" stroke="{CALM}" stroke-width="2" fill="none" {"stroke-dasharray=\"7 6\"" if row == 3 else ""}/>'
    for (num, name, note), y in zip(t["steps"], ys):
        res = num == "—"
        b += box(660, y, 480, 90, dash=res)
        if res:
            b += text(684, y + 36, name, 17, TEXT, 600) + text(684, y + 64, note, 14, MUTED)
        else:
            b += f'<circle cx="702" cy="{y+45}" r="20" fill="none" stroke="{ACCENT}" stroke-width="2"/>'
            b += text(702, y + 52, num, 20, ACCENT, 700, anchor="middle")
            b += text(740, y + (28 if len(name) > 36 else 34), name, 17, TEXT, 600, n=36)
            b += text(740, y + (80 if len(name) > 36 else 62), note, 14, MUTED)
    return svg(590, b, t["rv_title"])


def plan(t):
    b = text(60, 62, t["vp_title"], 28, TEXT, 700)
    cw = 258
    for i, (h, d) in enumerate(t["weeks"]):
        x = 60 + i * (cw + 16)
        b += box(x, 96, cw, 210)
        b += text(x + 20, 132, f"{t['week']} {i+1}", 14, ACCENT, 700)
        b += text(x + 20, 164, h, 19, TEXT, 700)
        b += text(x + 20, 196, d, 15, MUTED, n=27)
        if i < 3:
            b += f'<path d="M{x+cw+2} 201 h12" stroke="{CALM}" stroke-width="2"/>'
    b += text(60, 350, t["crit"], 14, ACCENT, 700)
    b += text(60, 382, t["c1"], 16, TEXT, n=118)
    b += text(60, 436, t["c2"], 16, TEXT, n=118)
    return svg(500, b, t["vp_title"])


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for lang, t in T.items():
        for name, fn in (("banner", banner), ("ranking-vs-order", ranking), ("validation-plan", plan)):
            (OUT / f"{name}.{lang}.svg").write_text(fn(t), encoding="utf-8")
    print("written", sorted(p.name for p in OUT.glob("*.svg")))
