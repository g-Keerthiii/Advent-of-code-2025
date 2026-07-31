/**
 * Destroyer
 * Filters out every value listed after the first array argument.
 */
function destroyer(arr, ...values) {
  return arr.filter((item) => !values.includes(item));
}

module.exports = { destroyer };
