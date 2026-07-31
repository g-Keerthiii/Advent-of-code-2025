/**
 * Factorialize a Number
 * Iterative multiplication keeps the solution easy to read.
 */
function factorialize(num) {
  let product = 1;
  for (let value = 2; value <= num; value += 1) {
    product *= value;
  }
  return product;
}

module.exports = { factorialize };
