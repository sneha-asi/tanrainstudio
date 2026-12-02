// Beat outline (treatment) -> .docx
//
// Every scene = a heading + 3–5 sentences of description.
// Optional audit tag under a scene: ⚠ [CAUSALITY] / [VALUE] / [BIBLE] / [PACE] / [INFO DUMP] / [REPEAT]
//
// Usage:
//   1. Copy this file into your working folder.
//   2. Fill the `treatment` array with act("Act I") dividers and
//      ...scene("Heading", "Body", "[optional] audit tag").
//   3. Run:  NODE_PATH=$(npm root -g) node build_treatment.js
//      (needs the `docx` package installed globally: npm install -g docx)
//   4. You get treatment.docx in the same folder.

const fs = require("fs");
const docx = require("docx");
const {
  Document, Packer, Paragraph, TextRun,
  AlignmentType, Header, PageNumber
} = docx;

const FONT = "Calibri";
const SIZE = 22; // 11pt in half-points

let _sceneNum = 0;

function act(title) {
  return new Paragraph({
    spacing: { before: 480, after: 240 },
    alignment: AlignmentType.CENTER,
    children: [new TextRun({ text: title.toUpperCase(), font: FONT, size: 32, bold: true })]
  });
}

function scene(title, body, audit) {
  _sceneNum++;
  const titlePara = new Paragraph({
    spacing: { before: 360, after: 60 },
    children: [
      new TextRun({ text: `Scene ${_sceneNum}. `, font: FONT, size: SIZE, bold: true }),
      new TextRun({ text: title, font: FONT, size: SIZE, bold: true })
    ]
  });
  const bodyPara = new Paragraph({
    spacing: { before: 0, after: 120, line: 280 },
    children: [new TextRun({ text: body, font: FONT, size: SIZE })]
  });
  const out = [titlePara, bodyPara];
  if (audit) {
    out.push(new Paragraph({
      spacing: { before: 0, after: 240, line: 280 },
      children: [new TextRun({ text: `⚠ ${audit}`, font: FONT, size: SIZE - 2, italics: true, color: "C00000" })]
    }));
  }
  return out;
}

// ============ BEAT OUTLINE ============

const treatment = [
  new Paragraph({
    spacing: { after: 240 },
    alignment: AlignmentType.CENTER,
    children: [new TextRun({ text: "PROJECT TITLE", font: FONT, size: 44, bold: true })]
  }),
  new Paragraph({
    spacing: { after: 480 },
    alignment: AlignmentType.CENTER,
    children: [new TextRun({ text: "Beat outline v1", font: FONT, size: 24, italics: true })]
  }),

  act("Act I"),

  ...scene(
    "Location — Time — State",
    "3–5 sentences: what happens, who is present, which value enters, which action happens, which value leaves. Concrete action verbs, no description of emotions."
  ),

  ...scene(
    "Next scene",
    "An audit tag can go under a scene when the structure has a problem.",
    "[CAUSALITY] This scene doesn't follow from the previous one; it needs a bridge."
  ),

  // Add your scenes below.
  // Use act("Act II"), act("Act III") as dividers.
];

// ============ BUILD ============

const doc = new Document({
  creator: "Screenwriter",
  title: "Beat outline",
  styles: { default: { document: { run: { font: FONT, size: SIZE } } } },
  sections: [{
    properties: {
      page: {
        size: { width: 12240, height: 15840 },
        margin: { top: 1440, right: 1440, bottom: 1440, left: 1440 }
      }
    },
    headers: {
      default: new Header({
        children: [new Paragraph({
          alignment: AlignmentType.RIGHT,
          children: [new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 20 })]
        })]
      })
    },
    children: treatment
  }]
});

Packer.toBuffer(doc).then(buf => {
  const out = "./treatment.docx";
  fs.writeFileSync(out, buf);
  console.log(`wrote ${out}`);
}).catch(e => { console.error(e); process.exit(1); });
