#!/usr/bin/env python3
"""Build the Hub Entry Sheet (.xlsx): the copy-paste workbook the agency uses while entering
the ChatGPT Business Hub profile, plus the trackers that follow it.

Sheets: Read me | Hub fields | (GBP fields, only if "gbp_fields" given) | Photos | Client decisions | Dev tasks | Baseline & review | (Prompt tracker, only if "prompts" given) |
        Open items | Change log

Usage:
  python3 build_entry_sheet.py entry.json --out "Client - Hub Entry Sheet.xlsx"
Then recalculate formulas (LEN / IF) with the xlsx skill's recalc script if available.

entry.json (all lists optional except fields; every value must come from the Fact Sheet,
unknowns as "[MISSING - VERIFY WITH CLIENT]"):
{
  "client": "Primjer d.o.o.",
  "prepared": "2026-11-24",
  "prepared_by": "Name",
  "fields": [
    {"field": "Website", "where": "Contact - website", "value": "https://primjer.hr",
     "limit": null, "source": "Fact Sheet #12 / homepage", "notes": "optional"}
  ],
  "photos": [{"slot": "Cover (photo 1)", "file": "Drive link", "description": "...", "crop_note": "..."}],
  "decisions": [{"decision": "AI phone calls", "options": "Allow / Opt out", "recommendation": "...", "answer": ""}],
  "dev_tasks": [{"id": "DEV-01", "priority": "P1", "title": "Allow OAI-SearchBot in robots.txt", "owner": "Client dev"}],
  "baseline": [{"metric": "Mentions (28 days)", "where": "Hub Overview", "value": "32", "date": "2026-11-24"}],   (optional; default metric list otherwise)
  "prompts": [{"prompt": "...", "type": "category", "lang": "hr"}],   (optional; omit unless the client asked for prompt testing)
  "open_items": [{"item": "...", "needed_for": "...", "owner": "Client", "due": ""}],
  "gbp_fields": [ same shape as "fields" ],   (optional; GBP module: adds a "GBP fields" sheet, limit 750 on the description)
  "hub_sheet_title": "Hub fields",            (optional; sheet name for the ChatGPT fields)
  "readme": ["line", ...]                     (optional; replaces the default "How to use" lines)
}
Set "limit": 300 on the description rows so the sheet shows the live character count.
"notes" (optional) pre-fills the Notes column: category fallbacks, which description variant applies
after which client decision, "leave empty" instructions.
"""
import argparse
import json
import sys

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

FONT = "Arial"
HEAD_FILL = PatternFill("solid", start_color="1F2937")
INPUT_FILL = PatternFill("solid", start_color="FFF2CC")   # yellow = team fills in
EXAMPLE_FILL = PatternFill("solid", start_color="E5E7EB")
RED_FILL = PatternFill("solid", start_color="F8D7DA")
ORANGE_FILL = PatternFill("solid", start_color="FDE2C4")
THIN = Side(style="thin", color="D1D5DB")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def style_header(ws, headers, widths):
    for c, (h, w) in enumerate(zip(headers, widths), 1):
        cell = ws.cell(row=1, column=c, value=h)
        cell.font = Font(name=FONT, bold=True, color="FFFFFF")
        cell.fill = HEAD_FILL
        cell.alignment = Alignment(wrap_text=True, vertical="center")
        cell.border = BORDER
        ws.column_dimensions[get_column_letter(c)].width = w
    ws.freeze_panes = "A2"
    ws.row_dimensions[1].height = 30


def body(cell, wrap=True, fill=None, bold=False):
    cell.font = Font(name=FONT, bold=bold)
    cell.alignment = Alignment(wrap_text=wrap, vertical="top")
    cell.border = BORDER
    if fill:
        cell.fill = fill


def dropdown(ws, options, rng):
    dv = DataValidation(type="list", formula1='"' + ",".join(options) + '"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(rng)


def missing_rule(ws, col, last):
    rng = f"{col}2:{col}{last}"
    ws.conditional_formatting.add(rng, FormulaRule(formula=[f'ISNUMBER(SEARCH("[MISSING",{col}2))'], fill=ORANGE_FILL))


def table(ws, headers, widths, rows, keys, input_cols=(), min_rows=0):
    style_header(ws, headers, widths)
    n = max(len(rows), min_rows)
    for r in range(n):
        item = rows[r] if r < len(rows) else {}
        for c, k in enumerate(keys, 1):
            cell = ws.cell(row=r + 2, column=c, value=item.get(k, "") if k else "")
            body(cell, fill=INPUT_FILL if c in input_cols else None)
    return n + 1


def build(spec, out):
    wb = Workbook()

    # Read me
    ws = wb.active
    ws.title = "Read me"
    lines = [
        (spec.get("title") or f"ChatGPT Business Hub - Entry Sheet: {spec.get('client', '')}", True),
        (f"Prepared {spec.get('prepared', '')} by {spec.get('prepared_by', '')}", False),
        ("", False),
        ("How to use", True),
        ("1. Do not start until every row in 'Client decisions' has an answer and 'Open items' has no blocker.", False),
        ("2. Enter 'Hub fields' (and 'GBP fields' if present) top to bottom, one session per profile. Copy column E exactly. GBP first when the Hub inherits from it. Set time zone before hours.", False),
        ("3. After each Save, reload and read the field back, then set 'Read back OK' to Yes.", False),
        ("4. Photos tab uses Submit (not Save). First photo = cover; photos display as centre-cropped squares.", False),
        ("5. Screenshot the editor and profile preview after the session; log it in 'Change log'.", False),
        ("6. Check the live profile a few days later and compare with column E.", False),
        ("7. Fill 'Baseline & review' (Baseline columns) BEFORE the editing session; fill the Review columns at the ~3-month review.", False),
        ("This sheet is internal. The client receives only the Implementation Pack (.docx).", False),
        ("", False),
        ("Legend", True),
        ("Yellow cells = filled in by the agency team during or after entry.", False),
        ("Orange cells = contain [MISSING - VERIFY WITH CLIENT]; do not enter until resolved.", False),
        ("Red count = over the field's character limit; Business Hub cuts at 300 silently, GBP description stops at 750.", False),
        ("Grey row in 'Change log' = example of the expected format; overwrite or delete it.", False),
    ]
    if spec.get("readme"):
        lines = lines[:3] + [("How to use", True)] + [(t, False) for t in spec["readme"]] + lines[-6:]
    for i, (t, b) in enumerate(lines, 1):
        c = ws.cell(row=i, column=1, value=t)
        c.font = Font(name=FONT, bold=b, size=13 if i == 1 else 11)
    ws.column_dimensions["A"].width = 110

    # Profile fields (ChatGPT Business Hub) and, optionally, GBP fields
    def field_sheet(title, fields, where_label):
        ws = wb.create_sheet(title)
        headers = ["#", "Field", where_label, "Source", "Value to paste", "Chars", "Limit",
                   "Within limit?", "Status", "Entered by", "Date entered", "Read back OK", "Notes"]
        widths = [4, 22, 24, 26, 70, 8, 7, 11, 14, 14, 13, 12, 30]
        style_header(ws, headers, widths)
        for i, f in enumerate(fields, 2):
            vals = [i - 1, f.get("field", ""), f.get("where", ""), f.get("source", ""), f.get("value", "")]
            for c, v in enumerate(vals, 1):
                body(ws.cell(row=i, column=c, value=v))
            body(ws.cell(row=i, column=6, value=f"=LEN(E{i})"))
            lim = f.get("limit")
            body(ws.cell(row=i, column=7, value=lim if lim else ""))
            body(ws.cell(row=i, column=8, value=f'=IF(G{i}="","n/a",IF(F{i}<=G{i},"Yes","NO - shorten"))'))
            for c in range(9, 13):
                body(ws.cell(row=i, column=c), fill=INPUT_FILL)
            # Notes: pre-filled from the spec (fallback category, which variant to use), still editable
            body(ws.cell(row=i, column=13, value=f.get("notes", "")), fill=INPUT_FILL)
        last = len(fields) + 1
        if fields:
            dropdown(ws, ["To do", "Entered", "Live verified", "Blocked"], f"I2:I{last}")
            dropdown(ws, ["Yes", "No"], f"L2:L{last}")
            ws.conditional_formatting.add(f"F2:F{last}", FormulaRule(formula=['AND(G2<>"",F2>G2)'], fill=RED_FILL))
            missing_rule(ws, "E", last)

    field_sheet(spec.get("hub_sheet_title", "Hub fields"), spec.get("fields", []), "Where in Business Hub")
    if spec.get("gbp_fields"):
        field_sheet("GBP fields", spec["gbp_fields"], "Where in Google Business Profile")

    # Photos
    ws = wb.create_sheet("Photos")
    last = table(ws, ["Slot", "File / link", "Description", "Crop note (square, centred)", "Uploaded", "Submitted"],
                 [18, 40, 40, 34, 11, 11], spec.get("photos", []),
                 ["slot", "file", "description", "crop_note", None, None], input_cols=(5, 6))
    if last > 1:
        dropdown(ws, ["Yes", "No"], f"E2:F{last}")
        missing_rule(ws, "B", last)

    # Client decisions
    ws = wb.create_sheet("Client decisions")
    table(ws, ["Decision", "Options", "Agency recommendation", "Client answer", "Confirmed by / date"],
          [30, 30, 50, 24, 22], spec.get("decisions", []),
          ["decision", "options", "recommendation", "answer", None], input_cols=(4, 5))

    # Dev tasks
    ws = wb.create_sheet("Dev tasks")
    last = table(ws, ["ID", "Priority", "Task (details in Developer Brief)", "Owner", "Status", "Verified by agency", "Date"],
                 [9, 9, 60, 16, 14, 18, 12], spec.get("dev_tasks", []),
                 ["id", "priority", "title", "owner", None, None, None], input_cols=(5, 6, 7))
    if last > 1:
        dropdown(ws, ["To do", "In progress", "Done", "Verified", "Won't do"], f"E2:E{last}")

    # Baseline & review: one-time setup snapshot plus the quarterly review (default workflow)
    ws = wb.create_sheet("Baseline & review")
    bh = ["Metric", "Where", "Baseline value", "Baseline date", "Review value (~3 months)", "Review date", "Notes"]
    style_header(ws, bh, [34, 30, 18, 13, 22, 13, 36])
    default_metrics = [
        ("Mentions (28 days)", "Hub Overview - Brand insights"), ("Profile views (28 days)", "Hub Overview"),
        ("Website clicks (28 days)", "Hub Overview"), ("Mentions (7 days)", "Hub Overview - 7D toggle"),
        ("Website access status", "Hub Overview, below the Mentions chart"),
        ("Discovery topics (top 5)", "Hub Overview, below the Mentions chart"),
        ("GA4 AI channel sessions (28 days)", "GA4 - Traffic acquisition"),
        ("GA4 AI channel key events (28 days)", "GA4 - Traffic acquisition"),
        ("Profile still accurate (contact, hours, description, photos)", "Public profile in ChatGPT"),
        ("New platform features (agent, ads, new fields)", "Hub + OpenAI Help Center"),
    ]
    metrics = spec.get("baseline") or [{"metric": m, "where": w} for m, w in default_metrics]
    for i, m in enumerate(metrics, 2):
        body(ws.cell(row=i, column=1, value=m.get("metric", "")))
        body(ws.cell(row=i, column=2, value=m.get("where", "")))
        body(ws.cell(row=i, column=3, value=m.get("value", "")), fill=INPUT_FILL)
        body(ws.cell(row=i, column=4, value=m.get("date", "")), fill=INPUT_FILL)
        for c in range(5, 8):
            body(ws.cell(row=i, column=c), fill=INPUT_FILL)

    # Prompt tracker: only when the spec lists prompts (optional, on request)
    prompts = spec.get("prompts", [])
    if prompts:
        ws = wb.create_sheet("Prompt tracker")
        ph = ["#", "Prompt", "Type", "Lang", "Pre date", "Pre status", "Pre cited URL", "Pre competitors named",
              "Pre accuracy issues", "Post date", "Post status", "Post cited URL", "Post competitors named", "Post accuracy issues"]
        pw = [4, 50, 12, 6, 11, 11, 28, 28, 28, 11, 11, 28, 28, 28]
        style_header(ws, ph, pw)
        for i, p in enumerate(prompts, 2):
            for c, v in enumerate([i - 1, p.get("prompt", ""), p.get("type", ""), p.get("lang", "")], 1):
                body(ws.cell(row=i, column=c, value=v))
            for c in range(5, 15):
                body(ws.cell(row=i, column=c), fill=INPUT_FILL)
        if True:
            last = len(prompts) + 1
            dropdown(ws, ["Cited", "Mentioned", "Absent"], f"F2:F{last}")
            dropdown(ws, ["Cited", "Mentioned", "Absent"], f"K2:K{last}")
        note_row = len(prompts) + 3
        ws.cell(row=note_row, column=2, value="Cited = client website linked as a source. Mentioned = named, no link. "
                "Absent = not named. Fresh session, 3 runs per prompt, record the majority.").font = Font(name=FONT, italic=True)

    # Open items
    ws = wb.create_sheet("Open items")
    last = table(ws, ["Item", "Needed for", "Who provides", "Due", "Resolved"], [50, 30, 18, 12, 11],
                 spec.get("open_items", []), ["item", "needed_for", "owner", "due", None], input_cols=(5,))
    if last > 1:
        dropdown(ws, ["Yes", "No"], f"E2:E{last}")

    # Change log
    ws = wb.create_sheet("Change log")
    ch = ["Date", "Area", "Change", "Old value", "New value", "Who", "Why", "Expected effect"]
    style_header(ws, ch, [12, 16, 34, 28, 28, 14, 28, 28])
    example = ["2026-11-24", "Profile field", "EXAMPLE: description rewritten", "(empty)", "Primjer d.o.o. je ...",
               "Agency", "Profile was empty", "Accurate summary in answers"]
    for c, v in enumerate(example, 1):
        body(ws.cell(row=2, column=c, value=v), fill=EXAMPLE_FILL)
    for r in range(3, 30):
        for c in range(1, 9):
            body(ws.cell(row=r, column=c), fill=INPUT_FILL)
    dropdown(ws, ["Profile field", "Photos", "Website page", "Schema", "Robots/WAF", "Product feed", "GA4", "Other"], "B2:B200")

    wb.save(out)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec")
    ap.add_argument("--out", default="Hub Entry Sheet.xlsx")
    a = ap.parse_args()
    with open(a.spec, encoding="utf-8") as f:
        spec = json.load(f)
    if not spec.get("fields"):
        sys.exit("spec has no 'fields'")
    print("Wrote", build(spec, a.out))


if __name__ == "__main__":
    main()
