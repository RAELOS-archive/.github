// Draws the gates of the front page and writes their block in profile/README.md.
// When a course is closed out: give it its archive's address in `open`, then run `node source/build.mjs`.
// New names need `python3 source/labels.py` first.
import { mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import './gate.js';
const here = (path) => new URL(path, import.meta.url);
const SITE = 'https://raelos-archive.github.io/gate-tuniOS-2026-fall/';
const RAW = 'https://raw.githubusercontent.com/RAELOS-archive/.github/main/profile/gates/';
const COURSES = [
  { name: 'cybsec', title: 'Cyber Security', accent: '#168f7a', open: SITE + 'cybsec/' },
  { name: 'SWD', title: 'Software Design', accent: '#5b4bd6', open: SITE + 'swd/' },
  { name: 'SWT', title: 'Software Testing', accent: '#c2410c' },
  { name: 'DIP', title: 'Data-Intensive Programming', accent: '#be185d' },
  { name: 'Haskell', title: 'Functional Programming 1', accent: '#4d7c0f' },
  { name: 'OS', title: 'Operating Systems and Concurrency', accent: '#1d4ed8' },
];
const labels = JSON.parse(readFileSync(here('labels.json')));
rmSync(here('../profile/gates/'), { recursive: true, force: true });
mkdirSync(here('../profile/gates/'), { recursive: true });
let opened = 0;
const block = COURSES.map((course) => {
  const file = course.name.toLowerCase();
  const swing = course.open ? { to: LosGate.OPEN, begin: 0.6 + 0.35 * opened++, length: 15 } : null;
  for (const theme of ['light', 'dark']) {
    writeFileSync(here(`../profile/gates/${file}-${theme}.svg`), LosGate.svg({
      accent: course.accent, theme, swing, stars: Boolean(swing), phase: opened * 1.9, title: course.title,
      label: { d: labels[course.name][course.open ? 'bold' : 'medium'], open: Boolean(course.open) },
    }) + '\n');
  }
  const alt = course.open ? `Open the ${course.title} archive` : `${course.title}: still in progress, gate closed`;
  return `<a href="${course.open || '#still-in-progress'}"><picture><source media="(prefers-color-scheme: dark)" srcset="${RAW}${file}-dark.svg">`
    + `<img width="16.6%" alt="${alt}" src="${RAW}${file}-light.svg"></picture></a>`;
}).join('');
const readme = here('../profile/README.md');
const text = readFileSync(readme, 'utf8');
const marked = /<!-- gates -->[\s\S]*<!-- \/gates -->/;
if (!marked.test(text)) throw new Error('README.md has lost its gates markers');
writeFileSync(readme, text.replace(marked, `<!-- gates -->\n<p>${block}</p>\n<!-- /gates -->`));
