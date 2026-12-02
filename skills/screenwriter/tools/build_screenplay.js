// Hollywood-format screenplay -> .docx
//
// Usage:
//   1. Copy this file into your working folder and rename it (e.g. build_my_scene.js).
//   2. Write your scenes inside the `screenplay` array with the helpers
//      (slug / action / character / paren / dial / trans).
//   3. Run:  NODE_PATH=$(npm root -g) node build_my_scene.js
//      (needs the `docx` package installed globally: npm install -g docx)
//   4. You get screenplay.docx in the same folder.
//
// Hollywood format:
//   Page 8.5" x 11" (US Letter)
//   Margins: top 1", bottom 1", left 1.5", right 1"
//   Courier New 12pt (monospaced, so 1 page ≈ 1 minute of screen for mixed dialogue and action)
//   Slug line: ALL CAPS bold, left margin
//   Action: left margin, present tense
//   Character cue: indent 2.2" (3168 DXA)
//   Parenthetical: indent 1.6" (2304 DXA)
//   Dialogue: indent 1" left + 1.5" right (1440 / 2160 DXA)
//   Transition: right margin, ALL CAPS

const fs = require("fs");
const docx = require("docx");
const {
  Document, Packer, Paragraph, TextRun,
  AlignmentType, Header, PageNumber, PageBreak
} = docx;

const FONT = "Courier New";
const SIZE = 24; // 12pt in half-points

// ============ HELPERS ============

// Automatic scene numbering. Set the start number if this block doesn't begin at scene 1.
const ENABLE_SCENE_NUMBERS = true;
const START_SCENE_NUMBER = 1;
let _sceneNum = START_SCENE_NUMBER - 1;

function slug(t) {
  let text = t.toUpperCase();
  if (ENABLE_SCENE_NUMBERS) {
    _sceneNum++;
    text = `${_sceneNum}  ${text}`;
  }
  return new Paragraph({
    spacing: { before: 360, after: 240, line: 240 },
    keepNext: true,
    children: [new TextRun({ text, font: FONT, size: SIZE, bold: true })]
  });
}

function action(t) {
  return new Paragraph({
    spacing: { before: 0, after: 240, line: 240 },
    children: [new TextRun({ text: t, font: FONT, size: SIZE })]
  });
}

function character(name, ext) {
  const txt = ext ? `${name.toUpperCase()} (${ext})` : name.toUpperCase();
  return new Paragraph({
    spacing: { before: 240, after: 0, line: 240 },
    indent: { left: 3168 }, // 2.2"
    keepNext: true,
    children: [new TextRun({ text: txt, font: FONT, size: SIZE })]
  });
}

function paren(t) {
  return new Paragraph({
    spacing: { before: 0, after: 0, line: 240 },
    indent: { left: 2304, right: 2880 }, // 1.6" left, ~2.0" right
    keepNext: true,
    children: [new TextRun({ text: t.startsWith("(") ? t : `(${t})`, font: FONT, size: SIZE })]
  });
}

function dial(t) {
  return new Paragraph({
    spacing: { before: 0, after: 0, line: 240 },
    indent: { left: 1440, right: 2160 }, // 1" left, 1.5" right
    children: [new TextRun({ text: t, font: FONT, size: SIZE })]
  });
}

function trans(t) {
  return new Paragraph({
    spacing: { before: 240, after: 240, line: 240 },
    alignment: AlignmentType.RIGHT,
    children: [new TextRun({ text: t.toUpperCase(), font: FONT, size: SIZE, bold: true })]
  });
}

function pageBreak() { return new Paragraph({ children: [new PageBreak()] }); }
function blank() { return new Paragraph({ spacing: { before: 0, after: 0, line: 240 }, children: [new TextRun({ text: "", font: FONT, size: SIZE })] }); }

function center(t, opts = {}) {
  return new Paragraph({
    spacing: { before: opts.before ?? 240, after: opts.after ?? 240, line: 240 },
    alignment: AlignmentType.CENTER,
    children: [new TextRun({ text: t, font: FONT, size: opts.size || SIZE, bold: !!opts.bold })]
  });
}

// ============ YOUR SCENES ============

const screenplay = [
  blank(), blank(),
  center("MY PROJECT", { bold: true, size: 32 }),
  center("Scene Block — Working Title"),
  blank(),

  // Example scene: replace with your own.
  slug("EXT. LOCATION — TIME OF DAY"),
  action("What the camera sees. Action verbs only."),
  action("A second action, if needed."),

  character("HERO"),
  dial("The hero's line."),

  character("SECOND CHARACTER"),
  paren("quietly"),
  dial("The second character's line."),

  trans("CUT TO:"),

  // Add your scenes below.
];

// ============ BUILD ============

const doc = new Document({
  creator: "Screenwriter",
  title: "Screenplay",
  styles: { default: { document: { run: { font: FONT, size: SIZE } } } },
  sections: [{
    properties: {
      page: {
        size: { width: 12240, height: 15840 }, // 8.5" x 11"
        margin: { top: 1440, right: 1440, bottom: 1440, left: 2160 } // 1.5" left, 1" elsewhere
      }
    },
    headers: {
      default: new Header({
        children: [new Paragraph({
          alignment: AlignmentType.RIGHT,
          children: [new TextRun({ children: [PageNumber.CURRENT, "."], font: FONT, size: 22 })]
        })]
      })
    },
    children: screenplay
  }]
});

Packer.toBuffer(doc).then(buf => {
  const out = "./screenplay.docx";
  fs.writeFileSync(out, buf);
  console.log(`wrote ${out}`);
}).catch(e => { console.error(e); process.exit(1); });
