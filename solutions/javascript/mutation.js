/**
 * Mutation
 * Confirms every character from the second string appears in the first.
 */
function mutation(arr) {
  const source = arr[0].toLowerCase();
  return arr[1]
    .toLowerCase()
    .split("")
    .every((char) => source.includes(char));
}

module.exports = { mutation };
