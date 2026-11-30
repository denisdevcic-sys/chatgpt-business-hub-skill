#!/usr/bin/env node
/*
 * build_docx.js - renders a client-ready Word document from a JSON spec.
 *
 * Usage: node build_docx.js spec.json out.docx
 *
 * Built for the Implementation Pack, the Developer Brief and the team guide.
 * Branding comes from the spec's "brand" block, else from ../brand.json, else neutral defaults
 * (Arial, black headings, yellow action colour). Client action points are shaded in the action
 * colour so the client can scan for them; the legend sentence at the top explains this.
 *
 * Spec:
 * {
 *   "title": "...", "subtitle": "...", "meta": "Prepared YYYY-MM-DD | [Agency]",
 *   "brand": {"agency": "Agency", "headingFont": "Arial", "bodyFont": "Arial", "action": "F4F857",
 *             "logo": "/path/logo.png", "logoWidth": 120, "logoHeight": 21},              (optional)
 *   "logo": "/path/logo.png",                                                              (optional, overrides brand.logo)
 *   "legend": "Yellow = your action ...",                                                  (optional, in the Pack's language)
 *   "footer": "[Agency] | [Client]",                                                       (optional)
 *   "blocks": [
 *     {"h1": "Heading"}, {"h2": "Sub-heading"}, {"h3": "Minor heading"},
 *     {"p": "Paragraph with **bold** and [links](https://...)", "action": false},
 *     {"bullets": ["text", {"text": "client task", "action": true}]},
 *     {"numbers": ["step one", "step two"]},          restarts at 1; add "continue": true to carry on the previous list
 *     {"callout": "Text in a box", "action": true},        action=true -> yellow box, false -> light gray box
 *     {"code": "monospace\nblock"},
 *     {"table": {"widths": [20, 40, 40], "header": ["A","B","C"], "rows": [["..","..",".."]],
 *                "actionRows": [0], "actionCols": [2], "actionCells": [[1,2]], "fontSize": 9}},
 *     {"pagebreak": true}
 *   ]
 * }
 * Widths are percentages of the text width. Row/column indices are 0-based (header excluded).
 */
const fs = require('fs');
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType,
  AlignmentType, BorderStyle, LevelFormat, ImageRun, Header, Footer, PageNumber,
  ExternalHyperlink, HeadingLevel, TableLayoutType
} = require('docx');

const [, , specPath, outPath] = process.argv;
if (!specPath || !outPath) { console.error('Usage: node build_docx.js spec.json out.docx'); process.exit(1); }
const spec = JSON.parse(fs.readFileSync(specPath, 'utf8'));

const path = require('path');
let fileBrand = {};
try { fileBrand = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'brand.json'), 'utf8')); } catch (e) { fileBrand = {}; }
const BRAND = Object.assign({ agency: '', headingFont: 'Arial', bodyFont: 'Arial', action: 'F4F857', logo: '', logoWidth: 120, logoHeight: 21 }, fileBrand, spec.brand || {});
const YELLOW = BRAND.action, BLACK = '000000', DARK = '5D6260', LIGHT = 'EAEAEA', WHITE = 'FFFFFF';
const HEAD = BRAND.headingFont, BODY = BRAND.bodyFont;
if (!spec.logo && BRAND.logo) spec.logo = BRAND.logo;
const PAGE_W = 11906, MARGIN = 1134;            // A4, 2 cm margins
const TEXT_W = PAGE_W - 2 * MARGIN;             // 9638 DXA

// Inline markup: **bold**, `code`, [text](url)
function runs(text, opts = {}) {
  const out = [];
  const re = /(\*\*[^*]+\*\*|`[^`]+`|\[[^\]]+\]\([^)]+\))/g;
  let last = 0, m;
  const size = opts.size || 20;
  const base = { font: BODY, size, color: opts.color || BLACK };
  while ((m = re.exec(text)) !== null) {
    if (m.index > last) out.push(new TextRun({ ...base, text: text.slice(last, m.index), bold: opts.bold }));
    const t = m[0];
    if (t.startsWith('**')) out.push(new TextRun({ ...base, text: t.slice(2, -2), bold: true }));
    else if (t.startsWith('`')) out.push(new TextRun({ ...base, text: t.slice(1, -1), font: 'Consolas' }));
    else {
      const lm = /\[([^\]]+)\]\(([^)]+)\)/.exec(t);
      out.push(new ExternalHyperlink({ link: lm[2], children: [new TextRun({ ...base, text: lm[1], color: '1F4E79', underline: {} })] }));
    }
    last = m.index + t.length;
  }
  if (last < text.length) out.push(new TextRun({ ...base, text: text.slice(last), bold: opts.bold }));
  return out;
}

const thin = { style: BorderStyle.SINGLE, size: 4, color: 'A1ACAC' };
const borders = { top: thin, bottom: thin, left: thin, right: thin };

function cell(text, widthDxa, { fill, header, size } = {}) {
  const lines = String(text ?? '').split('\n');
  return new TableCell({
    width: { size: widthDxa, type: WidthType.DXA },
    borders,
    shading: fill ? { type: ShadingType.CLEAR, color: 'auto', fill } : undefined,
    margins: { top: 60, bottom: 60, left: 90, right: 90 },
    children: lines.map(l => new Paragraph({
      spacing: { before: 0, after: 40 },
      children: header
        ? [new TextRun({ text: l, font: HEAD, bold: true, size: size || 18, color: WHITE })]
        : runs(l, { size: size || 18 })
    }))
  });
}

function table(t) {
  const widths = t.widths.map(p => Math.floor(TEXT_W * p / 100));
  widths[widths.length - 1] += TEXT_W - widths.reduce((a, b) => a + b, 0);
  const size = (t.fontSize || 9) * 2;
  const aRows = new Set(t.actionRows || []), aCols = new Set(t.actionCols || []);
  const aCells = new Set((t.actionCells || []).map(([r, c]) => `${r}:${c}`));
  const rows = [];
  if (t.header) rows.push(new TableRow({ tableHeader: true, children: t.header.map((h, i) => cell(h, widths[i], { fill: BLACK, header: true, size })) }));
  t.rows.forEach((r, ri) => rows.push(new TableRow({
    cantSplit: true,
    children: r.map((c, ci) => cell(c, widths[ci], {
      fill: (aRows.has(ri) || aCols.has(ci) || aCells.has(`${ri}:${ci}`)) ? YELLOW : undefined, size
    }))
  })));
  return [new Table({ width: { size: TEXT_W, type: WidthType.DXA }, columnWidths: widths, layout: TableLayoutType.FIXED, rows }),
          new Paragraph({ spacing: { before: 0, after: 120 }, children: [] })];
}

function boxed(text, fill) {
  return [new Table({
    width: { size: TEXT_W, type: WidthType.DXA }, columnWidths: [TEXT_W],
    rows: [new TableRow({ children: [new TableCell({
      width: { size: TEXT_W, type: WidthType.DXA },
      borders: { top: { style: BorderStyle.NONE, size: 0, color: WHITE }, bottom: { style: BorderStyle.NONE, size: 0, color: WHITE },
                 left: { style: BorderStyle.SINGLE, size: 24, color: fill === YELLOW ? BLACK : DARK }, right: { style: BorderStyle.NONE, size: 0, color: WHITE } },
      shading: { type: ShadingType.CLEAR, color: 'auto', fill },
      margins: { top: 100, bottom: 100, left: 160, right: 160 },
      children: String(text).split('\n').map(l => new Paragraph({ spacing: { before: 0, after: 60 }, children: runs(l, { size: 20 }) }))
    })] })]
  }), new Paragraph({ spacing: { before: 0, after: 120 }, children: [] })];
}

const children = [];
let numInstance = 0;   // each "numbers" block restarts at 1 unless it has "continue": true
if (spec.logo && fs.existsSync(spec.logo)) {
  children.push(new Paragraph({ spacing: { after: 360 }, children: [new ImageRun({ type: 'png', data: fs.readFileSync(spec.logo), transformation: { width: BRAND.logoWidth, height: BRAND.logoHeight } })] }));
}
children.push(new Paragraph({ heading: HeadingLevel.TITLE, children: [new TextRun({ text: spec.title, font: HEAD, bold: true, size: 44 })] }));
if (spec.subtitle) children.push(new Paragraph({ spacing: { after: 60 }, children: [new TextRun({ text: spec.subtitle, font: HEAD, size: 28, color: DARK })] }));
if (spec.meta) children.push(new Paragraph({ spacing: { after: 240 }, children: [new TextRun({ text: spec.meta, font: BODY, size: 18, color: DARK })] }));
if (spec.legend) children.push(...boxed(spec.legend, YELLOW));

for (const b of spec.blocks) {
  if (b.h1) children.push(new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun({ text: b.h1, font: HEAD, bold: true })] }));
  else if (b.h2) children.push(new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun({ text: b.h2, font: HEAD, bold: true })] }));
  else if (b.h3) children.push(new Paragraph({ heading: HeadingLevel.HEADING_3, children: [new TextRun({ text: b.h3, font: HEAD })] }));
  else if (b.p !== undefined) {
    if (b.action) children.push(...boxed(b.p, YELLOW));
    else children.push(new Paragraph({ spacing: { after: 120 }, children: runs(b.p) }));
  }
  else if (b.bullets || b.numbers) {
    const items = b.bullets || b.numbers;
    if (b.numbers && !b.continue) numInstance += 1;
    for (const it of items) {
      const o = typeof it === 'string' ? { text: it } : it;
      children.push(new Paragraph({
        numbering: b.bullets ? { reference: 'bul', level: 0 } : { reference: 'num', level: 0, instance: numInstance },
        spacing: { after: 60 },
        shading: o.action ? { type: ShadingType.CLEAR, color: 'auto', fill: YELLOW } : undefined,
        children: runs(o.text)
      }));
    }
    children.push(new Paragraph({ spacing: { after: 60 }, children: [] }));
  }
  else if (b.callout !== undefined) children.push(...boxed(b.callout, b.action ? YELLOW : LIGHT));
  else if (b.code !== undefined) {
    children.push(new Table({
      width: { size: TEXT_W, type: WidthType.DXA }, columnWidths: [TEXT_W],
      rows: [new TableRow({ children: [new TableCell({
        width: { size: TEXT_W, type: WidthType.DXA }, borders,
        shading: { type: ShadingType.CLEAR, color: 'auto', fill: 'F5F5F5' },
        margins: { top: 80, bottom: 80, left: 120, right: 120 },
        children: b.code.split('\n').map(l => new Paragraph({ spacing: { before: 0, after: 0 }, children: [new TextRun({ text: l || ' ', font: 'Consolas', size: 17 })] }))
      })] })]
    }), new Paragraph({ spacing: { after: 120 }, children: [] }));
  }
  else if (b.table) children.push(...table(b.table));
  else if (b.pagebreak) children.push(new Paragraph({ pageBreakBefore: true, children: [] }));
}

const doc = new Document({
  creator: BRAND.agency || 'Agency', title: spec.title,
  styles: {
    default: { document: { run: { font: BODY, size: 20 } } },
    paragraphStyles: [
      { id: 'Title', name: 'Title', basedOn: 'Normal', run: { font: HEAD, size: 44, bold: true }, paragraph: { spacing: { before: 0, after: 120 }, keepNext: true } },
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: HEAD, size: 30, bold: true, color: BLACK }, paragraph: { spacing: { before: 360, after: 120 }, keepNext: true, outlineLevel: 0 } },
      { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: HEAD, size: 24, bold: true, color: BLACK }, paragraph: { spacing: { before: 240, after: 100 }, keepNext: true, outlineLevel: 1 } },
      { id: 'Heading3', name: 'Heading 3', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: HEAD, size: 21, color: DARK }, paragraph: { spacing: { before: 180, after: 80 }, keepNext: true, outlineLevel: 2 } }
    ]
  },
  numbering: { config: [
    { reference: 'bul', levels: [{ level: 0, format: LevelFormat.BULLET, text: '\u2022', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 360, hanging: 240 } } } }] },
    { reference: 'num', levels: [{ level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 360, hanging: 300 } } } }] }
  ] },
  sections: [{
    properties: { page: { size: { width: PAGE_W, height: 16838 }, margin: { top: MARGIN, bottom: MARGIN, left: MARGIN, right: MARGIN } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, children: [
      new TextRun({ text: (spec.footer || BRAND.agency || '') + '  |  ', font: BODY, size: 16, color: DARK }),
      new TextRun({ children: [PageNumber.CURRENT], font: BODY, size: 16, color: DARK })
    ] })] }) },
    children
  }]
});

Packer.toBuffer(doc).then(buf => { fs.writeFileSync(outPath, buf); console.log('Wrote ' + outPath); });
