#!/usr/bin/env node
/**
 * capture.mjs - Nexus Console 145 Screenshot Capturer
 *
 * Takes screenshots of a URL or dev server.
 * Usage: node scripts/capture.mjs <url> [output-path]
 */

import puppeteer from 'puppeteer';
import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'fs';
import { join, resolve, dirname } from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);
const ROOT = resolve(__dirname, '..');

/**
 * Takes a screenshot of the given URL and saves it to the output path.
 * @param {string} url - The URL to capture
 * @param {string} [outputPath] - Optional output path (defaults to ./screenshots/<slug>.png)
 * @returns {Promise<string>} Path to the saved screenshot
 */
async function capture(url, outputPath) {
  // Validate URL
  try {
    new URL(url);
  } catch (e) {
    throw new Error(`Invalid URL: ${url}`);
  }

  // Determine output path
  if (!outputPath) {
    const slug = url.replace(/https?:\/\//, '').replace(/[^a-z0-9]/gi, '-').replace(/-+/g, '-');
    outputPath = join(ROOT, 'screenshots', `${slug}.png`);
    mkdirSync(dirname(outputPath), { recursive: true });
  } else {
    mkdirSync(dirname(outputPath), { recursive: true });
  }

  const browser = await puppeteer.launch({
    args: ['--no-sandbox', '--disable-setuid-sandbox'],
  });

  try {
    const page = await browser.newPage();
    await page.setViewport({ width: 1920, height: 1080 });
    await page.goto(url, { waitUntil: 'networkidle0' });
    await page.screenshot({ path: outputPath, fullPage: true });
    return outputPath;
  } finally {
    await browser.close();
  }
}

// CLI entry point
async function main() {
  const args = process.argv.slice(2);
  const url = args[0];
  const outputPath = args[1];

  if (!url) {
    console.error('Usage: node scripts/capture.mjs <url> [output-path]');
    process.exit(1);
  }

  try {
    const path = await capture(url, outputPath);
    console.log(`✅ Screenshot captured: ${path}`);
    process.exit(0);
  } catch (e) {
    console.error(`❌ Failed to capture: ${e.message}`);
    process.exit(1);
  }
}

main();
