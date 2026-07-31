/**
 * Binary Agents
 * Decodes binary chunks into a readable message.
 */
function binaryAgent(str) {
  return str
    .split(" ")
    .map((chunk) => String.fromCharCode(parseInt(chunk, 2)))
    .join("");
}

module.exports = { binaryAgent };
