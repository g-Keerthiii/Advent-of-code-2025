/**
 * Boo Who
 * Uses strict type tests to distinguish real booleans from strings.
 */
function booWho(bool) {
  return typeof bool === "boolean";
}

module.exports = { booWho };
