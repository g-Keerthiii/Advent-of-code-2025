/**
 * Pig Latin
 * Moves leading consonants to the end and appends the usual suffix.
 */
function translatePigLatin(str) {
  if (/^[aeiou]/i.test(str)) {
    return `${str}way`;
  }
  const match = str.match(/^[^aeiou]+/i);
  return `${str.slice(match[0].length)}${match[0].toLowerCase()}ay`;
}

module.exports = { translatePigLatin };
