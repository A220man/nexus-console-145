#!/usr/bin/env node
/**
 * picture.mjs - Nexus Console 145 Photo Library Utility
 *
 * Provides stand-in images by subject and photo credit information.
 */

import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'fs';
import { join, resolve, dirname } from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);
const ROOT = resolve(__dirname, '..');

/**
 * Photo library with stand-in images by subject.
 * @type {import('./photos.json').PhotosData}
 */
const PHOTOS = {
  subjects: {
    documentation: {
      unsplash: 'https://images.unsplash.com/photo-1528743942619-2d43268caf1b?w=400&h=300&fit=crop',
      placeholder: 'docs-placeholder.svg'
    },
    api: {
      unsplash: 'https://images.unsplash.com/photo-1558655146-9f40f9e75d82?w=400&h=300&fit=crop',
      placeholder: 'api-placeholder.svg'
    },
    design: {
      unsplash: 'https://images.unsplash.com/photo-1558494949-ef010cbdcc3f?w=400&h=300&fit=crop',
      placeholder: 'design-placeholder.svg'
    },
    development: {
      unsplash: 'https://images.unsplash.com/photo-1515876046240-2901582e0fbe?w=400&h=300&fit=crop',
      placeholder: 'dev-placeholder.svg'
    },
    testing: {
      unsplash: 'https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=400&h=300&fit=crop',
      placeholder: 'test-placeholder.svg'
    }
  },

  /**
   * Get the Unsplash photo URL for a given subject.
   * @param {string} subject - The subject name
   * @returns {string|null} The photo URL or null if subject not found
   */
  getPhotoUrl(subject) {
    const s = this.subjects[subject];
    return s ? s.unsplash : null;
  },

  /**
   * Get the placeholder image path for a given subject.
   * @param {string} subject - The subject name
   * @returns {string|null} The placeholder path or null if subject not found
   */
  getPlaceholder(subject) {
    const s = this.subjects[subject];
    return s ? s.placeholder : null;
  },

  /**
   * List all available subjects.
   * @returns {string[]} Array of subject names
   */
  listSubjects() {
    return Object.keys(this.subjects);
  },

  /**
   * Check if a subject has a photo available.
   * @param {string} subject - The subject name
   * @returns {boolean} True if subject has a photo
   */
  hasPhoto(subject) {
    return subject in this.subjects;
  }
};

/**
 * Render a photo HTML element for a given subject.
 * @param {string} subject - The subject name
 * @param {object} [options] - Render options
 * @param {boolean} [options.reducedMotion=false] - Whether to respect reduced motion
 * @returns {string} HTML string for the photo element
 */
function renderPhotoHTML(subject, options = {}) {
  const reducedMotion = options.reducedMotion !== false;
  const photoUrl = PHOTOS.getPhotoUrl(subject);
  const placeholder = PHOTOS.getPlaceholder(subject);
  const subjectName = subject.replace(/\b\w/g, c => c.toUpperCase());

  if (!photoUrl && !placeholder) {
    return `<div class="photo-unavailable" aria-hidden="true">No photo available for: ${subjectName}</div>`;
  }

  const imgSrc = photoUrl || placeholder;
  const alt = `Illustration for ${subjectName}`;
  const playState = reducedMotion ? 'paused' : 'inherit';

  return `<div class="photo-wrapper" aria-label="Photo for ${subjectName}">
    <img src="${imgSrc}" alt="${alt}" style="animation-play-state: ${playState};"
         loading="lazy" width="400" height="300">
    <div class="photo-credit">Credit: Unsplash/${subjectName}</div>
  </div>`;
}

/**
 * Save a photo catalog to a JSON file.
 * @param {string} outputPath - Path to write the catalog
 */
function saveCatalog(outputPath = join(ROOT, 'references', 'photos-catalog.json')) {
  mkdirSync(dirname(outputPath), { recursive: true });
  writeFileSync(outputPath, JSON.stringify(PHOTOS, null, 2));
  console.log(`✅ Photo catalog saved to: ${outputPath}`);
}

/**
 * Load a photo catalog from a JSON file.
 * @param {string} inputPath - Path to read the catalog from
 * @returns {import('./picture.mjs').PhotosData} The loaded photo data
 */
function loadCatalog(inputPath) {
  const data = JSON.parse(readFileSync(inputPath, 'utf-8'));
  PHOTOS.subjects = data.subjects;
  console.log(`✅ Photo catalog loaded from: ${inputPath}`);
  return PHOTOS;
}

export { PHOTOS, renderPhotoHTML, saveCatalog, loadCatalog };
