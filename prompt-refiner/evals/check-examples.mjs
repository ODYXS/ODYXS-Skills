// Deterministic checks for skills/ODYXS-Prompt-Engineer/refine/reference/examples.md. Usage: node evals/check-examples.mjs [--json]
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

const file = fileURLToPath(new URL('../skills/ODYXS-Prompt-Engineer/refine/reference/examples.md', import.meta.url));
const text = readFileSync(file, 'utf8').replace(/\r\n/g, '\n');
const asJson = process.argv.includes('--json');

const fenced = (label, body) => {
  const m = body.match(new RegExp(`^(?:${label}:|\\*\\*${label}\\*\\*)[^\\n]*\\n+\`\`\`[^\\n]*\\n([\\s\\S]*?)\\n\`\`\``, 'm'));
  return m ? m[1].trim() : null;
};

const examples = text.split(/^## /m).slice(1).map(block => {
  const title = block.split('\n')[0].trim();
  return { title, before: fenced('Before', block), after: fenced('After', block) };
});

const words = s => s.split(/\s+/).filter(Boolean).length;
const markers = s => s.match(/\((?:Image|Video) \d+\)/g) || [];
const frozen = s => [
  ...(s.match(/`[^`\n]+`/g) || []).map(t => t.slice(1, -1)),
  ...(s.match(/https?:\/\/[^\s)"'`]+/g) || []),
  ...(s.match(/(?:[\w.-]+\/)+[\w.-]+|\b[\w-]+\.(?:js|mjs|ts|tsx|jsx|json|md|css|html|py|sql|yml|yaml)\b/g) || []),
  ...(s.match(/(?<![\w-])--[a-z][\w-]*/g) || []),
];

const results = examples.map(({ title, before, after }) => {
  const v = [];
  if (before === null || after === null) {
    v.push('could not parse Before/After blocks');
  } else {
    const mb = markers(before), ma = markers(after);
    const pass = after.includes('<<PASS>>');
    // each marker of the Before must appear in the After, in order; the Visual references line may repeat them
    let at = 0;
    const inOrder = !pass && mb.every(m => (at = ma.indexOf(m, at) + 1) > 0);
    if (!pass && !inOrder) v.push(`media markers lost or reordered: before [${mb}] after [${ma}]`);
    if (pass && after !== '<<PASS>>') v.push('<<PASS>> After must be exactly "<<PASS>>"');
    if (!pass && words(before) <= 40 && words(after.replace(/^Skills: .*$/m, '')) > 130) v.push(`short Before but After has ${words(after)} words (max 130)`);
    if (!pass) for (const t of new Set(frozen(before))) if (!after.includes(t)) v.push(`frozen token missing in After: ${t}`);
    if (/\bthe (author|user)\b/i.test(after)) v.push('After uses "the author" or "the user"');
    if (/do not add dependencies|do not add libraries|no new dependencies/i.test(after) && !/dependenc|librar/i.test(before)) v.push('invented dependency constraint');
    if (/refactor|bug|erreur|error|stack trace|rename|fix/i.test(before) && /^Design style/m.test(after)) v.push('Design style line on a non-design request');
  }
  return { title, violations: v };
});

const total = results.reduce((n, r) => n + r.violations.length, 0);
if (asJson) {
  console.log(JSON.stringify({ examples: results.length, violations: total, results }, null, 2));
} else {
  for (const r of results) {
    if (!r.violations.length) console.log(`ok   ${r.title}`);
    else for (const m of r.violations) console.log(`FAIL ${r.title}: ${m}`);
  }
  console.log(`${results.length} examples, ${total} violations`);
}
process.exit(total ? 1 : 0);
