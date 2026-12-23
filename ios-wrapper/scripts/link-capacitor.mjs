// Recreates the Capacitor iOS SPM symlink after npm install.
// The symlink is gitignored because GitHub Pages cannot archive a checkout
// where it points at the uninstalled node_modules/@capacitor/ios package.
import { existsSync, lstatSync, mkdirSync, symlinkSync, unlinkSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const root = resolve(here, '..');
const target = resolve(root, 'node_modules', '@capacitor', 'ios');
const linkDir = resolve(root, 'ios', 'App', 'CapApp-SPM', 'symlinks');
const linkPath = resolve(linkDir, 'capacitor-ios');
const relativeTarget = '../../../../node_modules/@capacitor/ios';

if (!existsSync(target)) {
  console.error('Capacitor iOS package not found at ' + target + '. Run npm install first.');
  process.exit(1);
}

mkdirSync(linkDir, { recursive: true });

if (existsSync(linkPath) || isSymlink(linkPath)) {
  unlinkSync(linkPath);
}

symlinkSync(relativeTarget, linkPath);
console.log('Linked ' + linkPath + ' -> ' + relativeTarget);

function isSymlink(path) {
  try {
    return lstatSync(path).isSymbolicLink();
  } catch {
    return false;
  }
}
