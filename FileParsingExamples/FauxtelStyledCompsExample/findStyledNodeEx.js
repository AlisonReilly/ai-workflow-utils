const fs = require('fs');
const path = require('path');

// Root directory to search
const ROOT_DIR = path.join(__dirname, 'fauxtel-frontend', 'src');
// Output file
const OUTPUT_FILE = path.join(__dirname, 'found_components.json');

// Array to store results
const foundFiles = [];

// Helper function to recursively walk directories
function walkDir(dir) {
    const files = fs.readdirSync(dir, { withFileTypes: true });
    files.forEach((file) => {
        const fullPath = path.join(dir, file.name);
        if (file.isDirectory()) {
            walkDir(fullPath);
        } else if (/\.(js|jsx|ts|tsx)$/.test(file.name)) {
            try {
                const content = fs.readFileSync(fullPath, 'utf-8');
                if (content.includes("import styled from 'styled-components';")) {
                    foundFiles.push({ sourceCode: fullPath });
                }
            } catch (err) {
                console.error(`Error reading ${fullPath}:`, err);
            }
        }
    });
}

// Start walking from root
walkDir(ROOT_DIR);

// Write results to JSON file
fs.writeFileSync(OUTPUT_FILE, JSON.stringify(foundFiles, null, 4), 'utf-8');

console.log(`Found ${foundFiles.length} files using styled-components.`);
console.log(`Results saved to ${OUTPUT_FILE}`);
