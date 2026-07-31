/**
 * Spinal Tap Case
 * Converts mixed text into lower-case kebab style.
 */
function spinalCase(str) {
  return str
    .replace(/([a-z])([A-Z])/g, "$1 $2")
                    .replace(/[_\s]+/g, "-")
    .toLowerCase();
}

module.exports = { spinalCase };
