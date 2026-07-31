/**
 * Finder's Keepers
 * Returns the first array item that satisfies the provided predicate.
 */
function findElement(arr, func) {
  return arr.find(func);
}

module.exports = { findElement };
