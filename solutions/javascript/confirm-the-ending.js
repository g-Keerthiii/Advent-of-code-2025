/**
 * Confirm the Ending
 * Checks whether a string ends with the requested suffix.
 */
function confirmEnding(str, target) {
  return str.slice(-target.length) === target;
}

module.exports = { confirmEnding };
