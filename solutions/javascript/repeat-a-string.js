/**
 * Repeat a String
 * Uses native string repetition for the simplest implementation.
 */
function repeatStringNumTimes(str, num) {
  return str.repeat(Math.max(0, num));
}

module.exports = { repeatStringNumTimes };
