/**
 * Arguments Optional
 * Returns either a calculator function or an immediate sum.
 */
function addTogether() {
  const [first, second] = arguments;
  if (typeof first !== "number" || (arguments.length === 2 && typeof second !== "number")) {
    return undefined;
  }
  if (arguments.length === 1) {
    return (value) => (typeof value === "number" ? first + value : undefined);
  }
  return first + second;
}

module.exports = { addTogether };
