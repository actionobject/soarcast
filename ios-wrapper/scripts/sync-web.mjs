// Copies the current Soarcast web app from ../deploy into www/, which Capacitor
// bundles inside the iOS app. The service worker is left out: inside the native
// app every file is already local, so it is not needed.
import { cpSync, mkdirSync, rmSync, existsSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const src = resolve(here, '..', '..', 'deploy');
const out = resolve(here, '..', 'www');

if (!existsSync(resolve(src, 'index.html'))) {
  console.error('Soarcast source not found at ' + src);
  process.exit(1);
}
rmSync(out, { recursive: true, force: true });
mkdirSync(out, { recursive: true });
for (const f of ['index.html', 'manifest.webmanifest', 'icons']) {
  cpSync(resolve(src, f), resolve(out, f), { recursive: true });
}
console.log('Copied Soarcast web files to ' + out);
