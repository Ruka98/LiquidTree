const fs = require('fs');
const path = require('path');
const jsdom = require("jsdom");
const { JSDOM } = jsdom;

const htmlContent = fs.readFileSync('scroll.html', 'utf8');

// Use JSDOM to parse the HTML
const dom = new JSDOM(htmlContent, { runScripts: "dangerously" });
const { window } = dom;
const { document } = window;

// Mock CSSStyleDeclaration support (limited in JSDOM for some properties)
// But we can check text content and structure.

console.log("--- Verification Report ---");

// 1. Verify Fe CSS Size
// We can't easily check computed style in JSDOM without loading it fully,
// but we can check the <style> block content using regex.
const styleContent = document.querySelector('style').textContent;
const feWidthMatch = styleContent.match(/\.fe\s*\{[^}]*width:\s*(\d+)px/);
if (feWidthMatch && feWidthMatch[1] === '30') {
    console.log("PASS: .fe width is 30px (Tiny).");
} else {
    console.log("FAIL: .fe width match failed. Found:", feWidthMatch ? feWidthMatch[1] : "null");
}

// 2. Verify Fe Generation Logic
// Since the script runs on load, we can check if Fe elements exist in the DOM?
// JSDOM 'runScripts: "dangerously"' should execute the script if it's not inside an event listener that waits for something JSDOM doesn't trigger.
// The script runs createSceneElements() immediately (IIFE).
// So we should see .fe elements in scene-inner.

const feElements = document.querySelectorAll('.fe');
console.log(`INFO: Found ${feElements.length} .fe elements.`);

if (feElements.length === 12) {
    console.log("PASS: 12 Fe elements generated.");
} else {
    console.log(`FAIL: Expected 12 Fe elements, found ${feElements.length}.`);
}

// 3. Verify Main Fe
const mainFe = document.getElementById('fe-main');
if (mainFe) {
    console.log("PASS: #fe-main element exists.");
    if (mainFe.classList.contains('fe-6')) {
        console.log("PASS: #fe-main is the 6th element (index 5 + 1).");
    } else {
        console.log("INFO: #fe-main class list:", mainFe.className);
    }
} else {
    console.log("FAIL: #fe-main element missing.");
}

// 4. Verify Nutrients Initial State Logic (Static Check)
// We can check if the script contains the logic to hide nutrients at start.
const scriptContent = document.querySelector('script').textContent;
if (scriptContent.includes('if (travel <= 0.001)')) {
    console.log("PASS: Found opacity check logic for nutrients.");
} else {
    console.log("FAIL: Opacity check logic missing in script.");
}

// 5. Verify Zoom Logic (Static Check)
if (scriptContent.includes('transform-origin: 50% 40%')) {
   // Note: this is in CSS, not JS.
}

if (styleContent.includes('transform-origin: 50% 40%')) {
    console.log("PASS: transform-origin set to 50% 40% in CSS.");
} else {
    console.log("FAIL: transform-origin not found in CSS.");
}
