/**
 * Reverse String
 * Simple pointer swap solution for a classic warm-up problem.
 */
function reverseString(str) {
  return str.split("").reverse().join("");
}

module.exports = { reverseString };
