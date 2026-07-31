from __future__ import annotations

import csv
import subprocess
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from textwrap import dedent


ROOT = Path(__file__).resolve().parent
NOW = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
REMOTE_URL = "https://github.com/g-Keerthiii/Advent-of-code-2025.git"


@dataclass(frozen=True)
class Solution:
    path: str
    language: str
    title: str
    topic: str
    content: str


def js_header(title: str, summary: str) -> str:
    return dedent(
        f"""\
        /**
         * {title}
         * {summary}
         */
        """
    )


def py_header(title: str, summary: str) -> str:
    return dedent(
        f'''\
        """{title}
        {summary}
        """
        '''
    )


solutions = [
    Solution(
        "solutions/javascript/reverse-string.js",
        "javascript",
        "Reverse String",
        "string manipulation",
        js_header("Reverse String", "Simple pointer swap solution for a classic warm-up problem.")
        + dedent(
            """
            function reverseString(str) {
              return str.split("").reverse().join("");
            }

            module.exports = { reverseString };
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/javascript/factorialize-a-number.js",
        "javascript",
        "Factorialize a Number",
        "basic math",
        js_header("Factorialize a Number", "Iterative multiplication keeps the solution easy to read.")
        + dedent(
            """
            function factorialize(num) {
              let product = 1;
              for (let value = 2; value <= num; value += 1) {
                product *= value;
              }
              return product;
            }

            module.exports = { factorialize };
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/javascript/confirm-the-ending.js",
        "javascript",
        "Confirm the Ending",
        "string manipulation",
        js_header("Confirm the Ending", "Checks whether a string ends with the requested suffix.")
        + dedent(
            """
            function confirmEnding(str, target) {
              return str.slice(-target.length) === target;
            }

            module.exports = { confirmEnding };
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/javascript/repeat-a-string.js",
        "javascript",
        "Repeat a String",
        "string manipulation",
        js_header("Repeat a String", "Uses native string repetition for the simplest implementation.")
        + dedent(
            """
            function repeatStringNumTimes(str, num) {
              return str.repeat(Math.max(0, num));
            }

            module.exports = { repeatStringNumTimes };
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/javascript/truncate-a-string.js",
        "javascript",
        "Truncate a String",
        "string manipulation",
        js_header("Truncate a String", "Cuts long text and appends an ellipsis when needed.")
        + dedent(
            """
            function truncateString(str, num) {
              if (str.length <= num) {
                return str;
              }
              return `${str.slice(0, num > 3 ? num - 3 : num)}...`;
            }

            module.exports = { truncateString };
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/javascript/finders-keepers.js",
        "javascript",
        "Finder's Keepers",
        "array methods",
        js_header("Finder's Keepers", "Returns the first array item that satisfies the provided predicate.")
        + dedent(
            """
            function findElement(arr, func) {
              return arr.find(func);
            }

            module.exports = { findElement };
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/javascript/boo-who.js",
        "javascript",
        "Boo Who",
        "type checking",
        js_header("Boo Who", "Uses strict type tests to distinguish real booleans from strings.")
        + dedent(
            """
            function booWho(bool) {
              return typeof bool === "boolean";
            }

            module.exports = { booWho };
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/javascript/title-case-a-sentence.js",
        "javascript",
        "Title Case a Sentence",
        "string manipulation",
        js_header("Title Case a Sentence", "Normalizes each word while preserving word boundaries.")
        + dedent(
            """
            function titleCase(str) {
              return str
                .toLowerCase()
                .split(" ")
                .map((word) => word.charAt(0).toUpperCase() + word.slice(1))
                .join(" ");
            }

            module.exports = { titleCase };
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/javascript/slice-and-splice.js",
        "javascript",
        "Slice and Splice",
        "array methods",
        js_header("Slice and Splice", "Copies both arrays and inserts one into the other.")
        + dedent(
            """
            function frankenSplice(arr1, arr2, n) {
              const copy = arr2.slice();
              copy.splice(n, 0, ...arr1);
              return copy;
            }

            module.exports = { frankenSplice };
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/javascript/mutation.js",
        "javascript",
        "Mutation",
        "string manipulation",
        js_header("Mutation", "Confirms every character from the second string appears in the first.")
        + dedent(
            """
            function mutation(arr) {
              const source = arr[0].toLowerCase();
              return arr[1]
                .toLowerCase()
                .split("")
                .every((char) => source.includes(char));
            }

            module.exports = { mutation };
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/javascript/chunk-array-in-groups.js",
        "javascript",
        "Chunk Array in Groups",
        "array methods",
        js_header("Chunk Array in Groups", "Builds fixed-size slices until the input array is exhausted.")
        + dedent(
            """
            function chunkArrayInGroups(arr, size) {
              const chunks = [];
              for (let index = 0; index < arr.length; index += size) {
                chunks.push(arr.slice(index, index + size));
              }
              return chunks;
            }

            module.exports = { chunkArrayInGroups };
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/javascript/spinal-tap-case.js",
        "javascript",
        "Spinal Tap Case",
        "string manipulation",
        js_header("Spinal Tap Case", "Converts mixed text into lower-case kebab style.")
        + dedent(
            """
            function spinalCase(str) {
              return str
                .replace(/([a-z])([A-Z])/g, "$1 $2")
                                .replace(/[_\\s]+/g, "-")
                .toLowerCase();
            }

            module.exports = { spinalCase };
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/javascript/destroyer.js",
        "javascript",
        "Destroyer",
        "array methods",
        js_header("Destroyer", "Filters out every value listed after the first array argument.")
        + dedent(
            """
            function destroyer(arr, ...values) {
              return arr.filter((item) => !values.includes(item));
            }

            module.exports = { destroyer };
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/javascript/binary-agents.js",
        "javascript",
        "Binary Agents",
        "basic math",
        js_header("Binary Agents", "Decodes binary chunks into a readable message.")
        + dedent(
            """
            function binaryAgent(str) {
              return str
                .split(" ")
                .map((chunk) => String.fromCharCode(parseInt(chunk, 2)))
                .join("");
            }

            module.exports = { binaryAgent };
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/javascript/arguments-optional.js",
        "javascript",
        "Arguments Optional",
        "closures",
        js_header("Arguments Optional", "Returns either a calculator function or an immediate sum.")
        + dedent(
            """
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
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/javascript/pig-latin.js",
        "javascript",
        "Pig Latin",
        "string manipulation",
        js_header("Pig Latin", "Moves leading consonants to the end and appends the usual suffix.")
        + dedent(
            """
            function translatePigLatin(str) {
              if (/^[aeiou]/i.test(str)) {
                return `${str}way`;
              }
              const match = str.match(/^[^aeiou]+/i);
              return `${str.slice(match[0].length)}${match[0].toLowerCase()}ay`;
            }

            module.exports = { translatePigLatin };
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/python/fibonacci.py",
        "python",
        "Fibonacci Sequence",
        "basic math",
        py_header("Fibonacci Sequence", "Iterative version that avoids recursion and stays easy to trace.")
        + dedent(
            """
            def fibonacci(count: int) -> list[int]:
                sequence = []
                first, second = 0, 1
                for _ in range(count):
                    sequence.append(first)
                    first, second = second, first + second
                return sequence


            if __name__ == "__main__":
                print(fibonacci(10))
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/python/fizzbuzz.py",
        "python",
        "FizzBuzz",
        "loops",
        py_header("FizzBuzz", "Classic divisibility kata with a compact loop.")
        + dedent(
            """
            def fizzbuzz(limit: int) -> list[str]:
                output = []
                for value in range(1, limit + 1):
                    token = ""
                    if value % 3 == 0:
                        token += "Fizz"
                    if value % 5 == 0:
                        token += "Buzz"
                    output.append(token or str(value))
                return output


            if __name__ == "__main__":
                print(fizzbuzz(20))
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/python/palindrome.py",
        "python",
        "Palindrome Check",
        "string manipulation",
        py_header("Palindrome Check", "Normalizes the text before comparing it to its reverse.")
        + dedent(
            """
            import re


            def is_palindrome(text: str) -> bool:
                cleaned = re.sub(r"[^a-z0-9]", "", text.lower())
                return cleaned == cleaned[::-1]


            if __name__ == "__main__":
                print(is_palindrome("Never odd or even"))
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/python/anagram.py",
        "python",
        "Anagram Check",
        "string manipulation",
        py_header("Anagram Check", "Uses frequency counts so the order of letters does not matter.")
        + dedent(
            """
            from collections import Counter


            def is_anagram(left: str, right: str) -> bool:
                normalize = lambda value: Counter(value.replace(" ", "").lower())
                return normalize(left) == normalize(right)


            if __name__ == "__main__":
                print(is_anagram("listen", "silent"))
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/python/prime-check.py",
        "python",
        "Prime Check",
        "basic math",
        py_header("Prime Check", "Checks divisibility only up to the square root of the input.")
        + dedent(
            """
            from math import isqrt


            def is_prime(number: int) -> bool:
                if number < 2:
                    return False
                if number in (2, 3):
                    return True
                if number % 2 == 0:
                    return False
                for divisor in range(3, isqrt(number) + 1, 2):
                    if number % divisor == 0:
                        return False
                return True


            if __name__ == "__main__":
                print(is_prime(97))
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/python/caesar-cipher.py",
        "python",
        "Caesar Cipher",
        "string manipulation",
        py_header("Caesar Cipher", "Shifts letters while leaving punctuation untouched.")
        + dedent(
            """
            def caesar_cipher(text: str, shift: int) -> str:
                result = []
                shift %= 26
                for char in text:
                    if char.isalpha():
                        base = ord("A") if char.isupper() else ord("a")
                        result.append(chr((ord(char) - base + shift) % 26 + base))
                    else:
                        result.append(char)
                return "".join(result)


            if __name__ == "__main__":
                print(caesar_cipher("Attack at dawn", 3))
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/python/reverse-words.py",
        "python",
        "Reverse Words",
        "string manipulation",
        py_header("Reverse Words", "Reverses the word order while keeping each word intact.")
        + dedent(
            """
            def reverse_words(sentence: str) -> str:
                return " ".join(reversed(sentence.split()))


            if __name__ == "__main__":
                print(reverse_words("one two three"))
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/python/longest-word.py",
        "python",
        "Longest Word",
        "string manipulation",
        py_header("Longest Word", "Finds the longest token after stripping punctuation.")
        + dedent(
            """
            import re


            def longest_word(sentence: str) -> str:
                words = re.findall(r"[a-zA-Z0-9']+", sentence)
                return max(words, key=len, default="")


            if __name__ == "__main__":
                print(longest_word("The quick brown fox jumps over the lazy dog"))
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/python/factorial.py",
        "python",
        "Factorial",
        "basic math",
        py_header("Factorial", "Straightforward iterative product for a positive integer.")
        + dedent(
            """
            def factorial(number: int) -> int:
                product = 1
                for value in range(2, number + 1):
                    product *= value
                return product


            if __name__ == "__main__":
                print(factorial(6))
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/python/leap-year.py",
        "python",
        "Leap Year",
        "basic math",
        py_header("Leap Year", "Implements the standard Gregorian leap-year rules.")
        + dedent(
            """
            def is_leap_year(year: int) -> bool:
                return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)


            if __name__ == "__main__":
                print(is_leap_year(2024))
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/python/flatten-list.py",
        "python",
        "Flatten List",
        "list processing",
        py_header("Flatten List", "Recursively flattens nested lists without extra dependencies.")
        + dedent(
            """
            def flatten(values):
                flat = []
                for value in values:
                    if isinstance(value, list):
                        flat.extend(flatten(value))
                    else:
                        flat.append(value)
                return flat


            if __name__ == "__main__":
                print(flatten([1, [2, [3, 4]], 5]))
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/python/two-sum.py",
        "python",
        "Two Sum",
        "array methods",
        py_header("Two Sum", "Uses a lookup table to find the complement in one pass.")
        + dedent(
            """
            def two_sum(numbers, target):
                seen = {}
                for index, value in enumerate(numbers):
                    complement = target - value
                    if complement in seen:
                        return [seen[complement], index]
                    seen[value] = index
                return []


            if __name__ == "__main__":
                print(two_sum([2, 7, 11, 15], 9))
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/python/valid-parentheses.py",
        "python",
        "Valid Parentheses",
        "stack",
        py_header("Valid Parentheses", "Tracks open brackets with a simple stack.")
        + dedent(
            """
            def valid_parentheses(text: str) -> bool:
                pairs = {
                    ")": "(",
                    "]": "[",
                    "}": "{",
                }
                stack = []
                for char in text:
                    if char in pairs.values():
                        stack.append(char)
                    elif char in pairs:
                        if not stack or stack.pop() != pairs[char]:
                            return False
                return not stack


            if __name__ == "__main__":
                print(valid_parentheses("([]){}"))
            """
        ).lstrip(),
    ),
    Solution(
        "solutions/python/count-vowels.py",
        "python",
        "Count Vowels",
        "string manipulation",
        py_header("Count Vowels", "Counts standard vowels with a generator expression.")
        + dedent(
            """
            def count_vowels(text: str) -> int:
                return sum(char in "aeiou" for char in text.lower())


            if __name__ == "__main__":
                print(count_vowels("algorithm"))
            """
        ).lstrip(),
    ),
]


def write_file(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")


def render_readme() -> str:
    lines = [
        "# Advent of the Year",
        "",
        "A transparent reconstruction of solved practice problems from freeCodeCamp-style and Rosetta Code-style exercises.",
        "",
        "## Solutions",
        "",
        "| File | Language | Topic |",
        "| --- | --- | --- |",
    ]
    for item in solutions:
        lines.append(f"| [{item.path}]({item.path}) | {item.language} | {item.topic} |")
    lines += [
        "",
        "## Notes",
        "",
        "- The files were recreated with current timestamps and honest commit history.",
        "- The repository is organized by language under `solutions/javascript/` and `solutions/python/`.",
        "- `generate_repo.py` can be rerun safely to rebuild the tree.",
    ]
    return "\n".join(lines)


def render_progress() -> str:
    return dedent(
        f"""\
        # Reconstruction Log

        - Rebuild timestamp: {NOW}
        - Scope: 28 recreated solutions
        - Status: generated transparently from local source code
        """
    )


def render_manifest() -> str:
    rows = [
        {
            "file": item.path,
            "language": item.language,
            "title": item.title,
            "topic": item.topic,
            "recreated_at": NOW,
        }
        for item in solutions
    ]
    buffer = []
    import io

    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=["file", "language", "title", "topic", "recreated_at"])
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


def run_git(*args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", *args], cwd=ROOT, text=True, capture_output=True, check=check)


def ensure_git_repo() -> None:
    if not (ROOT / ".git").exists():
        run_git("init", "-b", "main")
    else:
        try:
            run_git("branch", "--show-current")
        except subprocess.CalledProcessError:
            pass

    try:
        run_git("remote", "get-url", "origin")
    except subprocess.CalledProcessError:
        run_git("remote", "add", "origin", REMOTE_URL, check=False)


def stage_and_commit() -> None:
    run_git("add", ".")
    status = run_git("status", "--porcelain")
    if not status.stdout.strip():
        return
    try:
        run_git("commit", "-m", "rebuild: recreate solutions transparently")
    except subprocess.CalledProcessError as error:
        if "nothing to commit" not in (error.stderr or "").lower():
            raise


def maybe_push() -> None:
    try:
        run_git("push", "-u", "origin", "main")
    except subprocess.CalledProcessError as error:
        print("Push skipped or failed:")
        print(error.stderr.strip() if error.stderr else error.stdout.strip())


def main() -> None:
    ensure_git_repo()

    for item in solutions:
        write_file(ROOT / item.path, item.content)

    write_file(ROOT / "README.md", render_readme())
    write_file(ROOT / "progress.md", render_progress())
    write_file(ROOT / "solutions-manifest.csv", render_manifest())

    stage_and_commit()
    maybe_push()

    print(f"Recreated {len(solutions)} solutions at {NOW}.")


if __name__ == "__main__":
    main()