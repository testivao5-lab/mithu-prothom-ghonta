import {readFileSync} from 'node:fs';
const gates = JSON.parse(readFileSync(new URL('../production/gates.json', import.meta.url), 'utf8'));
const pending = Object.entries(gates).filter(([, value]) => value !== true).map(([name]) => name);
if (pending.length) {
  console.error('Story production/render blocked. Pending: ' + pending.join(', '));
  process.exit(1);
}
console.log('Declared gates passed; verify approval records and remote QA before final rendering.');
