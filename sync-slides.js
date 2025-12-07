#!/usr/bin/env node

/**
 * Sync slides.md content into index.html
 * 
 * Usage: node sync-slides.js
 * Or: npm run sync (if added to package.json)
 */

const fs = require('fs');
const path = require('path');

const SLIDES_FILE = 'slides.md';
const HTML_FILE = 'index.html';

function syncSlides() {
    try {
        // Read slides.md
        console.log('📖 Reading slides.md...');
        const slidesContent = fs.readFileSync(SLIDES_FILE, 'utf8');

        // Read index.html
        console.log('📖 Reading index.html...');
        const htmlContent = fs.readFileSync(HTML_FILE, 'utf8');

        // Find and replace the EMBEDDED_MARKDOWN content
        const embeddedMarkdownPattern = /(const EMBEDDED_MARKDOWN = `)([^`]*)`/s;

        if (!embeddedMarkdownPattern.test(htmlContent)) {
            console.error('❌ Error: Could not find EMBEDDED_MARKDOWN in index.html');
            process.exit(1);
        }

        // Escape backticks in slides content
        const escapedContent = slidesContent.replace(/`/g, '\\`');

        // Replace the embedded markdown
        const updatedHtml = htmlContent.replace(
            embeddedMarkdownPattern,
            `$1${escapedContent}\``
        );

        // Write back to index.html
        console.log('💾 Updating index.html...');
        fs.writeFileSync(HTML_FILE, updatedHtml, 'utf8');

        console.log('✅ Success! slides.md content synced to index.html');
        console.log(`📊 Synced ${slidesContent.length} characters`);

    } catch (error) {
        console.error('❌ Error:', error.message);
        process.exit(1);
    }
}

// Run the sync
syncSlides();
