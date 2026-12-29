import { readFile, writeFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import postcss from 'postcss';
import tailwindcss from 'tailwindcss';
import autoprefixer from 'autoprefixer';
import layoutConfig from '../tailwind.config.js';

const root = fileURLToPath(new URL('../', import.meta.url)).replaceAll('\\', '/');
const source = new URL('../src/styles/global.css', import.meta.url);
const loginExtra = new URL('../src/styles/login-characters.css', import.meta.url);
const output = new URL('../backend/accounts/static/accounts/auth.css', import.meta.url);
const content = [`${root}backend/templates/**/*.html`, `${root}backend/accounts/forms.py`];
const css = await readFile(source, 'utf8');
const extraCss = await readFile(loginExtra, 'utf8');
const result = await postcss([
  tailwindcss({ ...layoutConfig, content }),
  autoprefixer(),
]).process(`${css}\n\n${extraCss}`, { from: fileURLToPath(source), to: fileURLToPath(output) });

await writeFile(output, `/* Generated from src/styles/global.css and tailwind.config.js. */\n${result.css}`);
console.log('Updated backend/accounts/static/accounts/auth.css');
