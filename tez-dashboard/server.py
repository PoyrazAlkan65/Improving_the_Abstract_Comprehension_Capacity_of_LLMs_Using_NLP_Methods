from flask import Flask, jsonify, request, send_from_directory, send_file
import psycopg2
import psycopg2.extras
from decimal import Decimal
from io import BytesIO
import os

app = Flask(__name__)

DB = {
    "host": os.getenv("DB_HOST", "80.93.220.172"),
    "port": int(os.getenv("DB_PORT", "5432")),
    "dbname": os.getenv("DB_NAME", "tez_db"),
    "user": os.getenv("DB_USER", "postgres"),
    "password": os.getenv("DB_PASSWORD", "Poy20raz26!"),
}


def get_conn():
    return psycopg2.connect(**DB)


def to_dict(row):
    return {k: float(v) if isinstance(v, Decimal) else v for k, v in row.items()}


# ── Static files ──────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return send_from_directory(".", "index.html")


@app.route("/src/<path:filename>")
def static_src(filename):
    return send_from_directory("src", filename)


# ── API ───────────────────────────────────────────────────────────────────────

@app.route("/api/dashboard")
def dashboard_data():
    with get_conn() as conn:
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
            cur.execute("""
                SELECT COUNT(*) AS total,
                       SUM(CASE WHEN is_correct THEN 1 ELSE 0 END) AS correct
                FROM model_responses
            """)
            stats = to_dict(cur.fetchone())

            cur.execute("""
                SELECT model, prompt_type,
                       ROUND(100.0 * SUM(CASE WHEN is_correct THEN 1 ELSE 0 END)
                             / COUNT(*), 1) AS pct
                FROM model_responses
                GROUP BY model, prompt_type
                ORDER BY model, prompt_type
            """)
            matrix = [to_dict(r) for r in cur.fetchall()]

            cur.execute("""
                SELECT model, COUNT(*) AS total,
                       SUM(CASE WHEN is_correct THEN 1 ELSE 0 END) AS correct,
                       ROUND(100.0 * SUM(CASE WHEN is_correct THEN 1 ELSE 0 END)
                             / NULLIF(COUNT(*),0), 1) AS pct
                FROM model_responses
                GROUP BY model ORDER BY pct DESC NULLS LAST
            """)
            by_model = [to_dict(r) for r in cur.fetchall()]

            cur.execute("""
                SELECT prompt_type, COUNT(*) AS total,
                       SUM(CASE WHEN is_correct THEN 1 ELSE 0 END) AS correct,
                       ROUND(100.0 * SUM(CASE WHEN is_correct THEN 1 ELSE 0 END)
                             / NULLIF(COUNT(*),0), 1) AS pct
                FROM model_responses
                GROUP BY prompt_type ORDER BY prompt_type
            """)
            by_prompt = [to_dict(r) for r in cur.fetchall()]

    return jsonify({
        "stats": stats,
        "matrix": matrix,
        "by_model": by_model,
        "by_prompt": by_prompt,
    })


@app.route("/api/feed")
def feed():
    model = request.args.get("model", "")
    prompt = request.args.get("prompt", "")
    correct = request.args.get("correct", "")

    conditions = []
    params = []
    if model:
        conditions.append("mr.model = %s")
        params.append(model)
    if prompt:
        conditions.append("mr.prompt_type = %s")
        params.append(prompt)
    if correct:
        conditions.append("mr.is_correct = %s")
        params.append(correct == "true")

    where = ("WHERE " + " AND ".join(conditions)) if conditions else ""

    with get_conn() as conn:
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
            cur.execute(f"""
                SELECT mr.created_at, mr.question_id, mr.prompt_type,
                       mr.model, mr.predicted, mr.is_correct
                FROM model_responses mr
                {where}
                ORDER BY mr.created_at DESC
                LIMIT 30
            """, params)
            rows = cur.fetchall()

    result = []
    for r in rows:
        row = dict(r)
        if row.get("created_at"):
            row["created_at"] = row["created_at"].isoformat()
        result.append(row)

    return jsonify(result)


@app.route("/api/export")
def export_excel():
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

    wb = Workbook()
    bold = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill("solid", fgColor="6C63FF")
    green_fill = PatternFill("solid", fgColor="C8E6C9")
    red_fill = PatternFill("solid", fgColor="FFCDD2")
    thin_border = Border(
        left=Side(style="thin", color="CCCCCC"),
        right=Side(style="thin", color="CCCCCC"),
        top=Side(style="thin", color="CCCCCC"),
        bottom=Side(style="thin", color="CCCCCC"),
    )
    center = Alignment(horizontal="center", vertical="center")

    def style_header(ws, col_count):
        for col in range(1, col_count + 1):
            cell = ws.cell(row=1, column=col)
            cell.font = bold
            cell.fill = header_fill
            cell.alignment = center
            cell.border = thin_border

    with get_conn() as conn:
        with conn.cursor() as cur:
            # ── Sheet 1: Sorular ──────────────────────────────────────────
            ws1 = wb.active
            ws1.title = "Sorular"
            ws1.append(["Soru ID", "Soru Metni", "A", "B", "C", "D", "E",
                         "Dogru Sik", "Dogru Cevap"])
            style_header(ws1, 9)

            cur.execute("""
                SELECT question_id, input, choice_a, choice_b, choice_c,
                       choice_d, choice_e, correct_letter, correct_answer
                FROM questions ORDER BY question_id
            """)
            for row in cur.fetchall():
                ws1.append(list(row))

            ws1.column_dimensions["B"].width = 60
            for col in "CDEFG":
                ws1.column_dimensions[col].width = 30
            ws1.column_dimensions["H"].width = 10
            ws1.column_dimensions["I"].width = 30
            ws1.auto_filter.ref = ws1.dimensions

            # ── Sheet 2: Yanitlar ─────────────────────────────────────────
            ws2 = wb.create_sheet("Yanitlar")
            ws2.append(["Soru ID", "Model", "Prompt Tipi", "Tahmin",
                         "Dogru mu?", "Model Yaniti", "Tarih"])
            style_header(ws2, 7)

            cur.execute("""
                SELECT mr.question_id, mr.model, mr.prompt_type,
                       mr.predicted, mr.is_correct, mr.response, mr.created_at
                FROM model_responses mr
                ORDER BY mr.question_id, mr.model, mr.prompt_type
            """)
            for row in cur.fetchall():
                r = list(row)
                r[4] = "Evet" if r[4] else "Hayir"
                if r[6]:
                    r[6] = r[6].strftime("%Y-%m-%d %H:%M")
                ws2.append(r)

            # renklendirme
            for row_idx in range(2, ws2.max_row + 1):
                cell = ws2.cell(row=row_idx, column=5)
                cell.fill = green_fill if cell.value == "Evet" else red_fill
                cell.alignment = center

            ws2.column_dimensions["A"].width = 10
            ws2.column_dimensions["B"].width = 35
            ws2.column_dimensions["C"].width = 12
            ws2.column_dimensions["D"].width = 8
            ws2.column_dimensions["E"].width = 12
            ws2.column_dimensions["F"].width = 60
            ws2.column_dimensions["G"].width = 18
            ws2.auto_filter.ref = ws2.dimensions

            # ── Sheet 3: Ozet (Model x Prompt matrix) ────────────────────
            ws3 = wb.create_sheet("Ozet")

            cur.execute("""
                SELECT model, prompt_type,
                       COUNT(*) AS total,
                       SUM(CASE WHEN is_correct THEN 1 ELSE 0 END) AS correct,
                       ROUND(100.0 * SUM(CASE WHEN is_correct THEN 1 ELSE 0 END)
                             / COUNT(*), 1) AS pct
                FROM model_responses
                GROUP BY model, prompt_type
                ORDER BY model, prompt_type
            """)
            matrix_rows = cur.fetchall()

    # matrix'i düzenle
    models = list(dict.fromkeys(r[0] for r in matrix_rows))
    prompts = ["original", "ner", "nerw2v"]
    lookup = {(r[0], r[1]): (r[2], r[3], float(r[4])) for r in matrix_rows}

    ws3.append(["Model"] + [f"{p} %" for p in prompts] + ["Ortalama %"])
    style_header(ws3, len(prompts) + 2)

    for m in models:
        short = m.split("/")[1] if "/" in m else m
        vals = [lookup.get((m, p), (0, 0, 0))[2] for p in prompts]
        avg = round(sum(vals) / len(vals), 1) if vals else 0
        ws3.append([short] + vals + [avg])

    ws3.column_dimensions["A"].width = 30
    for col_letter in ["B", "C", "D", "E"]:
        ws3.column_dimensions[col_letter].width = 14

    # yüzde hücrelerini renklendir
    for row_idx in range(2, ws3.max_row + 1):
        for col_idx in range(2, len(prompts) + 3):
            cell = ws3.cell(row=row_idx, column=col_idx)
            cell.alignment = center
            cell.number_format = "0.0"
            if isinstance(cell.value, (int, float)):
                if cell.value >= 90:
                    cell.fill = green_fill
                elif cell.value < 85:
                    cell.fill = red_fill

    buf = BytesIO()
    wb.save(buf)
    buf.seek(0)

    return send_file(
        buf,
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        as_attachment=True,
        download_name="tez_sonuclari.xlsx",
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000, debug=True)
