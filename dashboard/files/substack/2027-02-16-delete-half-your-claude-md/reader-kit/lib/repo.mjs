// What the repo itself already tells an agent: scripts, dependencies, formatter and linter configs, real paths.
import fs from 'node:fs'; import path from 'node:path';
export function readRepo(root) {
  const has = (p) => fs.existsSync(path.join(root, p));
  let pkg = {}; try { pkg = JSON.parse(fs.readFileSync(path.join(root, 'package.json'), 'utf8')); } catch {}
  const deps = { ...(pkg.dependencies || {}), ...(pkg.devDependencies || {}) };
  const scripts = pkg.scripts || {};
  const lock = has('pnpm-lock.yaml') ? 'pnpm' : has('yarn.lock') ? 'yarn' : has('bun.lockb') || has('bun.lock') ? 'bun' : has('package-lock.json') ? 'npm' : (pkg.packageManager || '').split('@')[0] || null;
  const formatter = ['.prettierrc', '.prettierrc.json', '.prettierrc.js', 'prettier.config.js', 'prettier.config.mjs', 'biome.json', '.editorconfig', 'dprint.json', 'rustfmt.toml', 'pyproject.toml'].filter(has);
  if (deps.prettier && !formatter.includes('prettier (package.json)')) formatter.push('prettier (package.json)');
  const linter = ['.eslintrc', '.eslintrc.json', '.eslintrc.js', '.eslintrc.cjs', 'eslint.config.js', 'eslint.config.mjs', 'biome.json', 'ruff.toml', '.golangci.yml'].filter(has);
  const make = has('Makefile') ? [...fs.readFileSync(path.join(root, 'Makefile'), 'utf8').matchAll(/^([\w.-]+):/gm)].map((m) => m[1]) : [];
  return { root, pkg, deps, scripts, lock, formatter, linter, make, has, exists: (p) => { try { return fs.existsSync(path.join(root, p.replace(/^\.\//, ''))); } catch { return false; } } };
}
