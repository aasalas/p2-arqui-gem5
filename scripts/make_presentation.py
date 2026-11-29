"""Genera la presentación 16:9 del video de conclusiones (E1–E6).

Construye ``report/presentacion_p2_gem5.pptx`` con 12 diapositivas a partir de
las vistas previas ``report/figures/e*_preview.png`` y copia en las notas del
orador el guion de ``report/guion_video_p2_gem5.md`` (bloques
``<!-- notas:N -->`` … ``<!-- /notas -->``) sin las indicaciones entre
corchetes.

Uso:
    python3 scripts/plot_results.py --all      # regenera las vistas previas
    python3 scripts/make_presentation.py       # escribe el .pptx
    python3 scripts/make_presentation.py --timing   # solo cronometra el guion
"""

from __future__ import annotations

import argparse
import re
from collections import defaultdict
from pathlib import Path

from lxml import etree
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

ROOT_DIR = Path(__file__).resolve().parent.parent
FIGURES_DIR = ROOT_DIR / "report" / "figures"
SCRIPT_MD = ROOT_DIR / "report" / "guion_video_p2_gem5.md"
OUTPUT = ROOT_DIR / "report" / "presentacion_p2_gem5.pptx"

SLIDE_W = 13.333
SLIDE_H = 7.5
MARGIN = 0.7
CONTENT_TOP = 1.75
CONTENT_BOTTOM = 6.85
WPM = 135
PAUSE_SECONDS = 1.5

FONT = "Calibri"

# Paleta: diapositivas oscuras (1 y 12) y claras (2–11)
DARK_BG = RGBColor(0x0F, 0x17, 0x2A)
DARK_TEXT = RGBColor(0xF8, 0xFA, 0xFC)
DARK_MUTED = RGBColor(0x94, 0xA3, 0xB8)
DARK_ACCENT = RGBColor(0x38, 0xBD, 0xF8)
DARK_CARD = RGBColor(0x1E, 0x29, 0x3B)
DARK_BORDER = RGBColor(0x33, 0x41, 0x55)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
CARD = RGBColor(0xF1, 0xF5, 0xF9)
BORDER = RGBColor(0xCB, 0xD5, 0xE1)
TEXT = RGBColor(0x0F, 0x17, 0x2A)
MUTED = RGBColor(0x47, 0x55, 0x69)
ACCENT = RGBColor(0x02, 0x84, 0xC7)
GOOD = RGBColor(0x0D, 0x94, 0x88)
BAD = RGBColor(0xDC, 0x26, 0x26)

SPEAKERS = {
    "Aarón": "Aarón Salas",
    "Franco": "Franco Román Vargas",
    "Jesús": "Jesús Solís",
}


# ---------------------------------------------------------------------------
# Guion: lectura, limpieza y cronometraje
# ---------------------------------------------------------------------------


def read_script_blocks(path: Path = SCRIPT_MD) -> dict[int, str]:
    """Devuelve el texto bruto de cada bloque ``<!-- notas:N -->`` del guion."""
    text = path.read_text(encoding="utf-8")
    pattern = re.compile(r"<!-- notas:(\d+) -->\s*(.*?)\s*<!-- /notas -->", re.DOTALL)
    return {int(n): body.strip() for n, body in pattern.findall(text)}


def clean_notes(raw: str) -> str:
    """Quita las indicaciones ``[...]`` y el formato Markdown del guion."""
    text = re.sub(r"\[[^\]]*\]", "", raw)
    text = text.replace("**", "")
    lines = [re.sub(r"[ \t]{2,}", " ", ln).strip() for ln in text.splitlines()]
    out = "\n".join(lines)
    out = re.sub(r" ([.,;:])", r"\1", out)
    return re.sub(r"\n{3,}", "\n\n", out).strip()


def split_by_speaker(raw: str) -> list[tuple[str, str]]:
    """Separa un bloque en tramos ``(expositor, texto)`` según ``**Nombre:**``."""
    parts = re.split(r"\*\*(\w+):\*\*", raw)
    return [(parts[i], parts[i + 1].strip()) for i in range(1, len(parts), 2)]


def spoken_words(text: str) -> int:
    """Cuenta las palabras habladas (sin marcadores entre corchetes)."""
    return len(re.findall(r"[\wÁÉÍÓÚÑáéíóúñü.%]+", re.sub(r"\[[^\]]*\]", "", text)))


def seconds_for(text: str) -> float:
    """Duración estimada: 135 palabras/min más 1.5 s por cada ``[PAUSA]``."""
    return spoken_words(text) * 60 / WPM + PAUSE_SECONDS * text.count("[PAUSA]")


def timing_report(blocks: dict[int, str]) -> str:
    """Tabla de palabras y tiempo por diapositiva y por expositor."""

    def mmss(sec: float) -> str:
        total = round(sec)
        return f"{total // 60}:{total % 60:02d}"

    per_speaker: dict[str, list[float]] = defaultdict(lambda: [0, 0.0])
    lines = ["Diap  Palabras  Tiempo  Expositores"]
    total_w, total_s = 0, 0.0
    for n in sorted(blocks):
        segs = split_by_speaker(blocks[n])
        w = sum(spoken_words(t) for _, t in segs)
        s = sum(seconds_for(t) for _, t in segs)
        for who, t in segs:
            per_speaker[who][0] += spoken_words(t)
            per_speaker[who][1] += seconds_for(t)
        total_w += w
        total_s += s
        names = ", ".join(dict.fromkeys(who for who, _ in segs))
        lines.append(f"{n:>4}  {w:>8}  {mmss(s):>6}  {names}")
    lines.append(f"Total {total_w:>8}  {mmss(total_s):>6}")
    lines.append("")
    for who, (w, s) in per_speaker.items():
        lines.append(f"{SPEAKERS.get(who, who):<22} {int(w):>5} palabras  {mmss(s)}")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Primitivas de dibujo
# ---------------------------------------------------------------------------


def set_background(slide, color: RGBColor) -> None:
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_box(slide, x, y, w, h, fill: RGBColor, line: RGBColor | None = None):
    """Rectángulo redondeado con borde fino uniforme (o sin borde)."""
    shp = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    shp.adjustments[0] = 0.06
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line
        shp.line.width = Pt(0.75)
    shp.shadow.inherit = False
    shp.text_frame.text = ""
    return shp


def add_rect(slide, x, y, w, h, fill: RGBColor, line: RGBColor | None = None):
    """Rectángulo recto (barras y celdas de esquemas)."""
    shp = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line
        shp.line.width = Pt(0.75)
    shp.shadow.inherit = False
    return shp


def _bullet(paragraph, color: RGBColor) -> None:
    """Viñeta real de PowerPoint con sangría francesa."""
    p_pr = paragraph._p.get_or_add_pPr()
    p_pr.set("marL", str(Emu(Inches(0.24))))
    p_pr.set("indent", str(-Emu(Inches(0.24))))
    for tag in ("a:buNone", "a:buChar", "a:buClr"):
        for old in p_pr.findall(qn(tag)):
            p_pr.remove(old)
    bu_clr = etree.SubElement(p_pr, qn("a:buClr"))
    clr = etree.SubElement(bu_clr, qn("a:srgbClr"))
    clr.set("val", str(color))
    bu = etree.SubElement(p_pr, qn("a:buChar"))
    bu.set("char", "•")


def add_text(
    slide,
    x,
    y,
    w,
    h,
    paras,
    *,
    anchor=MSO_ANCHOR.TOP,
    align=PP_ALIGN.LEFT,
    space_after=6,
    bullet_color: RGBColor | None = None,
):
    """Caja de texto. ``paras`` es una lista de párrafos; cada párrafo es una
    lista de *runs* ``(texto, tamaño, negrita, color)`` o un dict con las
    claves ``runs`` y, opcionalmente, ``bullet``, ``align`` y ``after``."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    tf.vertical_anchor = anchor
    for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, side, Inches(0.0))
    for i, para in enumerate(paras):
        spec = para if isinstance(para, dict) else {"runs": para}
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = spec.get("align", align)
        p.space_after = Pt(spec.get("after", space_after))
        p.line_spacing = 1.05
        for text, size, bold, color in spec["runs"]:
            r = p.add_run()
            r.text = text
            r.font.name = FONT
            r.font.size = Pt(size)
            r.font.bold = bold
            r.font.color.rgb = color
        if spec.get("bullet"):
            _bullet(p, bullet_color or ACCENT)
    return tb


def img_fit(slide, path: Path, x, y, max_w, max_h, *, center=True):
    """Inserta una imagen escalada con ``min(max_w/iw, max_h/ih)``, sin deformarla."""
    with Image.open(path) as im:
        iw, ih = im.size
    ratio = min(max_w / iw, max_h / ih)
    w, h = iw * ratio, ih * ratio
    if center:
        x += (max_w - w) / 2
        y += (max_h - h) / 2
    return slide.shapes.add_picture(
        str(path), Inches(x), Inches(y), Inches(w), Inches(h)
    )


def header(slide, kicker: str, title: str) -> None:
    """Kicker y título en la misma posición en todas las diapositivas claras."""
    add_text(
        slide,
        MARGIN,
        0.5,
        SLIDE_W - 2 * MARGIN,
        0.3,
        [[(kicker.upper(), 10.5, True, ACCENT)]],
    )
    add_text(
        slide, MARGIN, 0.8, SLIDE_W - 2 * MARGIN, 0.75, [[(title, 28, True, TEXT)]]
    )


def footer(slide, n: int, dark: bool = False) -> None:
    color = DARK_MUTED if dark else MUTED
    add_text(
        slide,
        MARGIN,
        7.0,
        8.0,
        0.3,
        [
            [
                (
                    "EL4314 Arquitectura de Computadores · Proyecto 2 · GEMM en gem5",
                    10,
                    False,
                    color,
                )
            ]
        ],
    )
    add_text(
        slide,
        SLIDE_W - MARGIN - 1.0,
        7.0,
        1.0,
        0.3,
        [[(str(n), 10, False, color)]],
        align=PP_ALIGN.RIGHT,
    )


def kpi_card(
    slide, x, y, w, h, value: str, label: str, color: RGBColor = ACCENT
) -> None:
    add_box(slide, x, y, w, h, CARD, BORDER)
    add_text(
        slide,
        x + 0.25,
        y + 0.15,
        w - 0.5,
        h - 0.3,
        [
            {"runs": [(value, 36, True, color)], "after": 2},
            [(label, 13, False, MUTED)],
        ],
        anchor=MSO_ANCHOR.MIDDLE,
    )


def bullet_card(
    slide, x, y, w, h, title: str, bullets: list, *, title_color=TEXT, size=14
):
    """Tarjeta con subtítulo y viñetas. Cada viñeta es texto o lista de runs."""
    add_box(slide, x, y, w, h, CARD, BORDER)
    paras: list = [{"runs": [(title, 15, True, title_color)], "after": 8}]
    for b in bullets:
        runs = [(b, size, False, TEXT)] if isinstance(b, str) else b
        paras.append({"runs": runs, "bullet": True, "after": 6})
    add_text(slide, x + 0.25, y + 0.2, w - 0.5, h - 0.4, paras)


def chart_slide(prs, n: int, kicker: str, title: str, figure: str):
    """Diapositiva clara con la gráfica a la izquierda; devuelve la columna derecha."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide, WHITE)
    header(slide, kicker, title)
    img_fit(slide, FIGURES_DIR / figure, MARGIN, CONTENT_TOP + 0.05, 7.3, 4.95)
    footer(slide, n)
    col_x = MARGIN + 7.3 + 0.35
    return slide, col_x, SLIDE_W - MARGIN - col_x


# ---------------------------------------------------------------------------
# Diapositivas
# ---------------------------------------------------------------------------


def slide_01_cover(prs) -> None:
    s = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(s, DARK_BG)
    add_text(
        s,
        MARGIN,
        1.2,
        11.5,
        0.35,
        [
            [
                (
                    "EL4314 ARQUITECTURA DE COMPUTADORES · PROYECTO 2 · II-2026",
                    12,
                    True,
                    DARK_ACCENT,
                )
            ]
        ],
    )
    add_text(
        s,
        MARGIN,
        1.7,
        11.5,
        1.9,
        [[("Diseño de un procesador paralelo para GEMM en gem5", 44, True, DARK_TEXT)]],
    )
    add_text(
        s,
        MARGIN,
        3.55,
        11.0,
        0.5,
        [
            [
                (
                    "Núcleos superescalares, vectores SVE y multiprocesadores bajo un presupuesto de hardware",
                    18,
                    False,
                    DARK_MUTED,
                )
            ]
        ],
    )
    add_box(s, MARGIN, 4.45, 6.2, 1.15, DARK_CARD, DARK_BORDER)
    add_text(
        s,
        MARGIN + 0.3,
        4.55,
        5.8,
        0.95,
        [
            {"runs": [("MODELO DE COSTO", 10.5, True, DARK_ACCENT)], "after": 4},
            [
                ("Costo = N", 22, True, DARK_TEXT),
                ("núc", 14, True, DARK_TEXT),
                (" × (W/2 + VL/128) ≤ 32", 22, True, DARK_TEXT),
            ],
        ],
        anchor=MSO_ANCHOR.MIDDLE,
    )
    add_text(
        s,
        MARGIN,
        5.95,
        11.5,
        0.4,
        [
            [
                (
                    "Aarón Salas  ·  Franco Román Vargas  ·  Jesús Solís",
                    18,
                    True,
                    DARK_TEXT,
                )
            ]
        ],
    )
    add_text(
        s,
        MARGIN,
        6.4,
        11.5,
        0.35,
        [
            [
                (
                    "Escuela de Ingeniería Electrónica · Tecnológico de Costa Rica · noviembre 2026",
                    13,
                    False,
                    DARK_MUTED,
                )
            ]
        ],
    )


def slide_02_problem(prs) -> None:
    s = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(s, WHITE)
    header(s, "El reto", "Acelerar matrices bajo un presupuesto de hardware")
    footer(s, 2)

    axes = [
        (
            "ILP · entre instrucciones",
            "Ancho de emisión W",
            "Núcleo O3 fuera de orden con W de 1 a 8",
        ),
        (
            "SIMD · de datos",
            "Longitud vectorial VL",
            "SVE de 128 a 1024 bits por registro",
        ),
        (
            "MIMD · de hilos",
            "Número de núcleos",
            "1 a 8 núcleos que se reparten las filas",
        ),
    ]
    col_w, gap, y, h = 3.78, 0.3, CONTENT_TOP + 0.05, 1.65
    for i, (kick, name, desc) in enumerate(axes):
        x = MARGIN + i * (col_w + gap)
        add_box(s, x, y, col_w, h, CARD, BORDER)
        add_text(
            s,
            x + 0.25,
            y + 0.2,
            col_w - 0.5,
            h - 0.4,
            [
                {"runs": [(kick.upper(), 10.5, True, ACCENT)], "after": 4},
                {"runs": [(name, 18, True, TEXT)], "after": 4},
                [(desc, 14, False, MUTED)],
            ],
        )

    y2 = y + h + 0.3
    h2 = CONTENT_BOTTOM - y2
    add_box(s, MARGIN, y2, 4.6, h2, CARD, BORDER)
    add_text(
        s,
        MARGIN + 0.25,
        y2 + 0.2,
        4.1,
        h2 - 0.4,
        [
            {"runs": [("PRESUPUESTO", 10.5, True, ACCENT)], "after": 6},
            {
                "runs": [
                    ("Costo = N", 22, True, TEXT),
                    ("núc", 13, True, TEXT),
                    (" × (W/2 + VL/128)", 22, True, TEXT),
                ],
                "after": 6,
            },
            {
                "runs": [
                    ("Límite: ", 14, False, MUTED),
                    ("≤ 32 unidades", 14, True, TEXT),
                ],
                "after": 4,
            },
            [
                (
                    "Pocos núcleos grandes o muchos pequeños: cada eje compite por el mismo presupuesto",
                    14,
                    False,
                    MUTED,
                )
            ],
        ],
    )
    bx = MARGIN + 4.6 + 0.3
    bullet_card(
        s,
        bx,
        y2,
        SLIDE_W - MARGIN - bx,
        h2,
        "Metodología: software primero, medición limpia",
        [
            [
                ("Orden ", 14, False, TEXT),
                ("ikj", 14, True, ACCENT),
                (" en lugar de ", 14, False, TEXT),
                ("ijk", 14, True, BAD),
                (" del laboratorio de la semana 6", 14, False, TEXT),
            ],
            "El bucle interno recorre filas: aprovecha cada línea de 64 B",
            "Solo la multiplicación dentro de la región de interés (ROI)",
            "Barreras antes y después: sin inicialización ni verificación",
        ],
    )


def slide_03_e1(prs) -> None:
    s, cx, cw = chart_slide(
        prs,
        3,
        "E1 · Línea base de un núcleo",
        "Ejecución fuera de orden y capacidad de la caché L1",
        "e1_ipc_baseline_preview.png",
    )
    kpi_card(
        s,
        cx,
        CONTENT_TOP + 0.05,
        cw,
        1.45,
        "2.7×",
        "O3 frente a Minor con N = 128 (IPC 1.37 vs 0.50)",
        GOOD,
    )
    bullet_card(
        s,
        cx,
        CONTENT_TOP + 1.75,
        cw,
        CONTENT_BOTTOM - CONTENT_TOP - 1.75,
        "Mismo binario, otra microarquitectura",
        [
            "O3 adelanta multiplicaciones mientras una carga espera",
            "El renombrado de registros quita dependencias falsas",
            [
                ("N = 64: B ocupa 16 kB y ", 14, False, TEXT),
                ("cabe", 14, True, GOOD),
                (" en la L1D de 32 kB", 14, False, TEXT),
            ],
            [
                ("N = 128: B ocupa 64 kB; los fallos de L1D crecen ", 14, False, TEXT),
                ("~270×", 14, True, BAD),
                (" por capacidad", 14, False, TEXT),
            ],
        ],
    )


def slide_04_e2(prs) -> None:
    s, cx, cw = chart_slide(
        prs,
        4,
        "E2 · Paralelismo entre instrucciones",
        "¿Por qué más carriles no dan más velocidad?",
        "e2_superscalar_ipc_preview.png",
    )
    kpi_card(
        s,
        cx,
        CONTENT_TOP + 0.05,
        cw,
        1.45,
        "IPC ≈ 1.37",
        "Techo desde W = 2; con W = 4 u 8 no sube",
        ACCENT,
    )
    bullet_card(
        s,
        cx,
        CONTENT_TOP + 1.75,
        cw,
        CONTENT_BOTTOM - CONTENT_TOP - 1.75,
        "El cuello de botella se mueve",
        [
            [
                ("ROB 32: ", 14, True, BAD),
                ("el ROB se llena millones de veces", 14, False, TEXT),
            ],
            [
                ("ROB 192: ", 14, True, BAD),
                (
                    "la cola de cargas de 32 entradas se llena 6.1 M veces",
                    14,
                    False,
                    TEXT,
                ),
            ],
            "27 % de cargas: la ventana efectiva queda en ~120 instrucciones",
            [
                ("W = 2 basta: ", 14, True, GOOD),
                ("más ancho cuesta área sin dar velocidad", 14, False, TEXT),
            ],
        ],
    )


def slide_05_e3(prs) -> None:
    s, cx, cw = chart_slide(
        prs,
        5,
        "E3 · Paralelismo de datos con SVE",
        "Vectores SVE y el techo de la memoria caché",
        "e3_sve_speedup_preview.png",
    )
    half = (cw - 0.25) / 2
    kpi_card(
        s, cx, CONTENT_TOP + 0.05, half, 1.45, "21.1×", "N = 64, cabe en L1D", GOOD
    )
    kpi_card(
        s,
        cx + half + 0.25,
        CONTENT_TOP + 0.05,
        half,
        1.45,
        "9.5×",
        "N = 128, no cabe",
        BAD,
    )
    bullet_card(
        s,
        cx,
        CONTENT_TOP + 1.75,
        cw,
        CONTENT_BOTTOM - CONTENT_TOP - 1.75,
        "Del procesador a la memoria",
        [
            "Una instrucción opera de 4 a 32 números (como AVX2 del Proyecto 1)",
            "Con N = 64 además descongestiona la cola de cargas",
            "Desde 512 bits cada carga vectorial ya es una línea de 64 B",
            [
                ("La L1D atiende 4 fallos a la vez: espera ", 14, False, TEXT),
                ("74 %", 14, True, BAD),
                (" de los ciclos", 14, False, TEXT),
            ],
        ],
    )


def slide_06_e4(prs) -> None:
    s, cx, cw = chart_slide(
        prs,
        6,
        "E4 · Multiprocesador",
        "Ocho núcleos y la ley de Amdahl en acción",
        "e4_multicore_speedup_preview.png",
    )
    kpi_card(
        s,
        cx,
        CONTENT_TOP + 0.05,
        cw,
        1.45,
        "S(8) = 7.97×",
        "Eficiencia 99.6 %, fracción serial 0.0006 (N = 128)",
        GOOD,
    )
    bullet_card(
        s,
        cx,
        CONTENT_TOP + 1.75,
        cw,
        CONTENT_BOTTOM - CONTENT_TOP - 1.75,
        "Las tres causas de pérdida, ausentes",
        [
            [
                ("Sin desbalance: ", 14, True, GOOD),
                ("8 divide a 128 filas", 14, False, TEXT),
            ],
            [
                ("Sin comunicación: ", 14, True, GOOD),
                ("cada núcleo escribe sus filas de C", 14, False, TEXT),
            ],
            [
                ("Sincronización mínima: ", 14, True, GOOD),
                ("dos barreras en la ROI", 14, False, TEXT),
            ],
            "La hipótesis de pérdida con 8 núcleos quedó refutada",
        ],
    )


def _cache_line(slide, x, y, w, label: str, padded: bool) -> None:
    """Esquema de 8 contadores: juntos en una línea de 64 B o uno por línea."""
    color = GOOD if padded else BAD
    add_text(slide, x, y, w, 0.3, [[(label, 13, True, color)]])
    y += 0.38
    if not padded:
        add_rect(slide, x, y, w, 0.5, WHITE, BAD)
        cell = (w - 0.16) / 8
        for i in range(8):
            add_rect(
                slide, x + 0.08 + i * cell + 0.02, y + 0.08, cell - 0.04, 0.34, BAD
            )
        add_text(
            slide,
            x,
            y + 0.58,
            w,
            0.3,
            [[("1 línea de 64 B para los 8 núcleos", 12, False, MUTED)]],
        )
    else:
        cell = w / 8
        for i in range(8):
            add_rect(slide, x + i * cell + 0.03, y, cell - 0.06, 0.5, WHITE, GOOD)
            add_rect(
                slide,
                x + i * cell + 0.08,
                y + 0.08,
                (cell - 0.16) / 8 * 1.6,
                0.34,
                GOOD,
            )
        add_text(
            slide,
            x,
            y + 0.58,
            w,
            0.3,
            [[("8 líneas de 64 B, una por núcleo", 12, False, MUTED)]],
        )


def slide_07_e5_false_sharing(prs) -> None:
    s, cx, cw = chart_slide(
        prs,
        7,
        "E5 · Coherencia de caché",
        "El costo real del falso compartido",
        "e5_coherence_false_sharing_preview.png",
    )
    top = CONTENT_TOP + 0.05
    add_box(s, cx, top, cw, 2.75, CARD, BORDER)
    _cache_line(
        s,
        cx + 0.25,
        top + 0.2,
        cw - 0.5,
        "Sin relleno: 11× más lento (MESI)",
        padded=False,
    )
    _cache_line(
        s,
        cx + 0.25,
        top + 1.45,
        cw - 0.5,
        "Con relleno: 0.40 ms constantes",
        padded=True,
    )
    bullet_card(
        s,
        cx,
        top + 3.0,
        cw,
        CONTENT_BOTTOM - top - 3.0,
        "Contadores independientes, línea compartida",
        [
            [
                ("400 052", 14, True, BAD),
                (" invalidaciones con 8 núcleos: una por incremento", 14, False, TEXT),
            ],
            "Mismo efecto que el laboratorio 12 del curso",
        ],
    )


def _hbar(slide, x, y, max_w, value, vmax, color, label, value_txt) -> None:
    add_text(
        slide, x, y, 1.75, 0.45, [[(label, 14, True, TEXT)]], anchor=MSO_ANCHOR.MIDDLE
    )
    bx = x + 1.8
    bar_w = max(0.06, (max_w - 1.8 - 1.2) * value / vmax)
    add_rect(slide, bx, y + 0.05, bar_w, 0.35, color)
    add_text(
        slide,
        bx + bar_w + 0.12,
        y,
        1.2,
        0.45,
        [[(value_txt, 15, True, color)]],
        anchor=MSO_ANCHOR.MIDDLE,
    )


def slide_08_e5_protocol(prs) -> None:
    s = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(s, WHITE)
    header(
        s,
        "E5 · Coherencia de caché",
        "¿Importa el protocolo cuando no hay falso compartido?",
    )
    footer(s, 8)
    col_w = (SLIDE_W - 2 * MARGIN - 0.4) / 2
    top, h = CONTENT_TOP + 0.05, CONTENT_BOTTOM - CONTENT_TOP - 0.05

    # Izquierda: falso compartido
    x = MARGIN
    add_box(s, x, top, col_w, h, CARD, BORDER)
    add_text(
        s,
        x + 0.3,
        top + 0.25,
        col_w - 0.6,
        0.9,
        [
            {
                "runs": [("CON FALSO COMPARTIDO · 8 NÚCLEOS", 10.5, True, ACCENT)],
                "after": 4,
            },
            [("Tiempo relativo a la versión con relleno", 15, True, TEXT)],
        ],
    )
    by = top + 1.3
    _hbar(s, x + 0.3, by, col_w - 0.6, 11.0, 11.0, BAD, "MESI", "11.0×")
    _hbar(s, x + 0.3, by + 0.6, col_w - 0.6, 8.8, 11.0, ACCENT, "MOESI", "8.8×")
    _hbar(s, x + 0.3, by + 1.2, col_w - 0.6, 1.0, 11.0, GOOD, "Relleno", "1.0×")
    add_text(
        s,
        x + 0.3,
        by + 2.05,
        col_w - 0.6,
        h - 3.4,
        [
            {
                "runs": [
                    (
                        "MOESI retiene la línea unos ciclos: 20 % menos de castigo",
                        14,
                        False,
                        TEXT,
                    )
                ],
                "bullet": True,
            },
            {
                "runs": [("Menos fallos, pero cada uno espera más", 14, False, TEXT)],
                "bullet": True,
            },
            {
                "runs": [("Solo el relleno elimina el problema", 14, True, GOOD)],
                "bullet": True,
            },
        ],
    )

    # Derecha: GEMM
    x = MARGIN + col_w + 0.4
    add_box(s, x, top, col_w, h, CARD, BORDER)
    add_text(
        s,
        x + 0.3,
        top + 0.25,
        col_w - 0.6,
        0.9,
        [
            {"runs": [("GEMM · 8 NÚCLEOS · N = 64", 10.5, True, ACCENT)], "after": 4},
            [("Tiempo de la ROI", 15, True, TEXT)],
        ],
    )
    _hbar(s, x + 0.3, by, col_w - 0.6, 0.0685, 0.0688, ACCENT, "MESI", "0.069 ms")
    _hbar(
        s, x + 0.3, by + 0.6, col_w - 0.6, 0.0688, 0.0688, ACCENT, "MOESI", "0.069 ms"
    )
    add_text(
        s,
        x + 0.3,
        by + 2.05,
        col_w - 0.6,
        h - 3.4,
        [
            {
                "runs": [("Cada hilo escribe solo sus filas de C", 14, False, TEXT)],
                "bullet": True,
            },
            {
                "runs": [
                    ("Sin escrituras compartidas en una misma línea", 14, False, TEXT)
                ],
                "bullet": True,
            },
            {
                "runs": [("Empate: E6 usa la caché más simple", 14, True, GOOD)],
                "bullet": True,
            },
        ],
    )


def slide_09_e6(prs) -> None:
    s, cx, cw = chart_slide(
        prs,
        9,
        "E6 · Integración bajo costo ≤ 32",
        "Frontera de Pareto y arquitectura recomendada",
        "e6_pareto_cost_time_preview.png",
    )
    top = CONTENT_TOP + 0.05
    h1 = 2.45
    add_box(s, cx, top, cw, h1, CARD, GOOD)
    add_text(
        s,
        cx + 0.25,
        top + 0.2,
        cw - 0.5,
        h1 - 0.4,
        [
            {"runs": [("RECOMENDADA", 10.5, True, GOOD)], "after": 2},
            {"runs": [("C9", 40, True, GOOD)], "after": 2},
            {"runs": [("8 núcleos · W = 2 · VL 256 bits", 16, True, TEXT)], "after": 4},
            [("Costo 24 · 0.151 ms con N = 128", 15, False, MUTED)],
        ],
    )
    bullet_card(
        s,
        cx,
        top + h1 + 0.25,
        cw,
        CONTENT_BOTTOM - top - h1 - 0.25,
        "Por qué C9 y no C10",
        [
            "C10 (costo 32) tarda 0.150 ms: solo 0.5 % menos",
            [
                ("C9 ahorra ", 14, False, TEXT),
                ("25 %", 14, True, GOOD),
                (" del presupuesto y está en la frontera", 14, False, TEXT),
            ],
            [
                ("C1 y C2, pocos núcleos enormes, quedan ", 14, False, TEXT),
                ("dominadas", 14, True, BAD),
            ],
        ],
    )


def slide_10_sensitivity(prs) -> None:
    s = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(s, WHITE)
    header(
        s,
        "E6 · Análisis de sensibilidad",
        "¿Qué pasa con menos presupuesto o matrices grandes?",
    )
    footer(s, 10)
    col_w = (SLIDE_W - 2 * MARGIN - 0.4) / 2
    top, h = CONTENT_TOP + 0.05, CONTENT_BOTTOM - CONTENT_TOP - 0.05
    cols = [
        (
            "PRESUPUESTO 16",
            "Gana C3",
            "4 núcleos · W = 4 · VL 256 bits",
            [
                ("327.1", 36, True, GOOD),
                ("  rendimiento/costo, el mejor de las 10", 14, False, MUTED),
            ],
            [
                [("C3: ", 14, True, GOOD), ("0.191 ms", 14, False, TEXT)],
                [("C8: 0.245 ms · C6: 0.413 ms · C1: 0.450 ms", 14, False, TEXT)],
                "Con menos presupuesto conviene recortar núcleos antes que vector",
            ],
        ),
        (
            "MATRICES QUE DESBORDAN LA L2",
            "C9 sigue ganando",
            "N = 256: 768 kB frente a una L2 de 256 kB",
            [
                ("22 %", 36, True, GOOD),
                ("  más rápida que C4 con N = 256", 14, False, MUTED),
            ],
            [
                [
                    ("Fallos de L2: de < 1 % a ", 14, False, TEXT),
                    ("19–22 %", 14, True, BAD),
                ],
                "N = 1024 (12 MB, estimado): domina la memoria principal",
                [
                    ("Siguiente paso en software: ", 14, False, TEXT),
                    ("bloqueo de caché (tiling)", 14, True, ACCENT),
                ],
            ],
        ),
    ]
    for i, (kick, head, sub, kpi, bullets) in enumerate(cols):
        x = MARGIN + i * (col_w + 0.4)
        add_box(s, x, top, col_w, h, CARD, BORDER)
        paras = [
            {"runs": [(kick, 10.5, True, ACCENT)], "after": 4},
            {"runs": [(head, 24, True, TEXT)], "after": 2},
            {"runs": [(sub, 15, False, MUTED)], "after": 14},
            {"runs": kpi, "after": 14},
        ]
        for b in bullets:
            runs = [(b, 14, False, TEXT)] if isinstance(b, str) else b
            paras.append({"runs": runs, "bullet": True, "after": 6})
        add_text(s, x + 0.3, top + 0.25, col_w - 0.6, h - 0.5, paras)


def slide_11_learning(prs) -> None:
    s = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(s, WHITE)
    header(s, "Aprendizaje continuo", "De la brecha técnica a la simulación verificada")
    footer(s, 11)
    people = [
        (
            "Aarón Salas",
            "Vectores SVE de longitud variable",
            "Especificación de ARM, prototipos validados con make check e IA auditada",
            "Hilos con enlace estático fallaban: se reprodujo y aisló antes de corregir",
        ),
        (
            "Franco Román Vargas",
            "Medir solo la región de interés",
            "Lectura de estadísticas automatizada y revisada contra cada corrida",
            "El analizador leía el bloque equivocado: S(8) pasó de 5.74 a 7.96",
        ),
        (
            "Jesús Solís",
            "Coherencia MESI y MOESI en gem5",
            "Experimentos diferenciales con y sin relleno, contrastados con el curso",
            "Invalidaciones mal contadas y un fallo de MOESI con N = 128, documentados",
        ),
    ]
    col_w, gap = 3.78, 0.3
    top, h = CONTENT_TOP + 0.05, CONTENT_BOTTOM - CONTENT_TOP - 0.05
    for i, (name, gap_txt, how, fix) in enumerate(people):
        x = MARGIN + i * (col_w + gap)
        add_box(s, x, top, col_w, h, CARD, BORDER)
        add_text(
            s,
            x + 0.25,
            top + 0.22,
            col_w - 0.5,
            h - 0.44,
            [
                {"runs": [(name, 20, True, TEXT)], "after": 22},
                {"runs": [("BRECHA INICIAL", 11, True, BAD)], "after": 4},
                {"runs": [(gap_txt, 16, False, TEXT)], "after": 22},
                {"runs": [("CÓMO LA CERRAMOS", 11, True, ACCENT)], "after": 4},
                {"runs": [(how, 16, False, TEXT)], "after": 22},
                {"runs": [("ERROR REAL CORREGIDO", 11, True, GOOD)], "after": 4},
                [(fix, 16, False, TEXT)],
            ],
        )


def slide_12_conclusions(prs) -> None:
    s = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(s, DARK_BG)
    add_text(s, MARGIN, 0.5, 11.9, 0.3, [[("CONCLUSIONES", 10.5, True, DARK_ACCENT)]])
    add_text(
        s,
        MARGIN,
        0.8,
        11.9,
        0.75,
        [[("Recomendación final de ingeniería", 28, True, DARK_TEXT)]],
    )
    footer(s, 12, dark=True)
    lessons = [
        (
            "ILP",
            "Fuera de orden casi triplica el IPC; el techo es la cola de cargas, no el ancho. W = 2 basta.",
        ),
        (
            "SIMD",
            "SVE rinde hasta 21× si los datos caben en L1D; si no, la memoria fija el piso.",
        ),
        (
            "MIMD",
            "GEMM escala casi ideal a 8 núcleos: la fracción serial es del programa.",
        ),
        (
            "Coherencia",
            "El falso compartido cuesta hasta 11×; solo separar los datos lo elimina.",
        ),
    ]
    top = CONTENT_TOP + 0.05
    lw = 7.25
    row_h = (CONTENT_BOTTOM - top - 3 * 0.2) / 4
    for i, (tag, txt) in enumerate(lessons):
        y = top + i * (row_h + 0.2)
        add_box(s, MARGIN, y, lw, row_h, DARK_CARD, DARK_BORDER)
        add_text(
            s,
            MARGIN + 0.25,
            y,
            1.5,
            row_h,
            [[(tag, 16, True, DARK_ACCENT)]],
            anchor=MSO_ANCHOR.MIDDLE,
        )
        add_text(
            s,
            MARGIN + 1.8,
            y,
            lw - 2.05,
            row_h,
            [[(txt, 14, False, DARK_TEXT)]],
            anchor=MSO_ANCHOR.MIDDLE,
        )

    cx = MARGIN + lw + 0.35
    cw = SLIDE_W - MARGIN - cx
    add_box(s, cx, top, cw, CONTENT_BOTTOM - top, DARK_CARD, DARK_ACCENT)
    add_text(
        s,
        cx + 0.3,
        top + 0.3,
        cw - 0.6,
        CONTENT_BOTTOM - top - 0.6,
        [
            {
                "runs": [("ARQUITECTURA RECOMENDADA", 10.5, True, DARK_ACCENT)],
                "after": 4,
            },
            {"runs": [("C9", 48, True, DARK_TEXT)], "after": 6},
            {
                "runs": [("8 núcleos · W = 2 · VL 256 bits", 16, True, DARK_TEXT)],
                "after": 10,
            },
            {
                "runs": [("Costo 24 de 32", 15, False, DARK_TEXT)],
                "bullet": True,
                "after": 4,
            },
            {
                "runs": [("0.151 ms con N = 128", 15, False, DARK_TEXT)],
                "bullet": True,
                "after": 4,
            },
            {
                "runs": [("En la frontera de Pareto", 15, False, DARK_TEXT)],
                "bullet": True,
                "after": 4,
            },
            {
                "runs": [("Presupuesto 16: C3", 15, False, DARK_TEXT)],
                "bullet": True,
                "after": 4,
            },
            {
                "runs": [("Matrices grandes: bloqueo de caché", 15, False, DARK_TEXT)],
                "bullet": True,
                "after": 4,
            },
        ],
        bullet_color=DARK_ACCENT,
    )


BUILDERS = [
    slide_01_cover,
    slide_02_problem,
    slide_03_e1,
    slide_04_e2,
    slide_05_e3,
    slide_06_e4,
    slide_07_e5_false_sharing,
    slide_08_e5_protocol,
    slide_09_e6,
    slide_10_sensitivity,
    slide_11_learning,
    slide_12_conclusions,
]


def build(output: Path = OUTPUT) -> Path:
    """Construye el deck completo e inyecta las notas del orador."""
    missing = [
        f
        for f in (
            "e1_ipc_baseline",
            "e2_superscalar_ipc",
            "e3_sve_speedup",
            "e4_multicore_speedup",
            "e5_coherence_false_sharing",
            "e6_pareto_cost_time",
        )
        if not (FIGURES_DIR / f"{f}_preview.png").is_file()
    ]
    if missing:
        raise SystemExit(
            f"Faltan vistas previas ({', '.join(missing)}). Ejecute: python3 scripts/plot_results.py --all"
        )

    prs = Presentation()
    prs.slide_width = Inches(SLIDE_W)
    prs.slide_height = Inches(SLIDE_H)
    for builder in BUILDERS:
        builder(prs)

    blocks = read_script_blocks()
    for n, slide in enumerate(prs.slides, start=1):
        if n not in blocks:
            raise SystemExit(f"El guion no tiene bloque <!-- notas:{n} -->")
        slide.notes_slide.notes_text_frame.text = clean_notes(blocks[n])

    output.parent.mkdir(parents=True, exist_ok=True)
    prs.save(output)
    return output


def main() -> int:
    """Punto de entrada de línea de comandos."""
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "--timing", action="store_true", help="Solo cronometrar el guion."
    )
    parser.add_argument("--output", type=Path, default=OUTPUT, help="Ruta del .pptx.")
    args = parser.parse_args()

    print(timing_report(read_script_blocks()))
    if not args.timing:
        print(f"[PPTX] {build(args.output)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
