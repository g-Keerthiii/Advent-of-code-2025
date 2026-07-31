/**
 * Truncate a String
 * Cuts long text and appends an ellipsis when needed.
 */
function truncateString(str, num) {
  if (str.length <= num) {
    return str;
  }
  return `${str.slice(0, num > 3 ? num - 3 : num)}...`;
}

module.exports = { truncateString };
