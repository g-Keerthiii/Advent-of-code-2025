/**
 * Slice and Splice
 * Copies both arrays and inserts one into the other.
 */
function frankenSplice(arr1, arr2, n) {
  const copy = arr2.slice();
  copy.splice(n, 0, ...arr1);
  return copy;
}

module.exports = { frankenSplice };
