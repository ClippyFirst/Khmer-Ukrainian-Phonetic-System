import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { parseOrthographicSyllables } from "../src/orthographic-syllables.js";

const consonants = JSON.parse(readFileSync(new URL("../data/khmer/consonants.json", import.meta.url), "utf8"));
const signs = JSON.parse(readFileSync(new URL("../data/khmer/signs.json", import.meta.url), "utf8"));
const baseConsonants = consonants.map(item => item.char);
const independentVowels = signs.filter(item => item.kind === "independent_vowel").map(item => item.char);
const dependentVowels = signs.filter(item => ["dependent_vowel", "composite_vowel"].includes(item.kind)).map(item => item.char);
const bases = [...baseConsonants, ...independentVowels];

assert.equal(baseConsonants.length, 33);
assert.equal(dependentVowels.length, 16);

for (const base of bases) {
  const parsed = parseOrthographicSyllables(base);
  assert.equal(parsed.status, "PARSED", "base " + base);
  assert.equal(parsed.syllables[0].source_text, base);
  assert.equal(parsed.syllables[0].components[0].role, "BASE");
}

for (const base of bases) {
  for (const vowel of dependentVowels) {
    const source = base + vowel;
    const parsed = parseOrthographicSyllables(source);
    assert.equal(parsed.status, "PARSED", "B+V " + source);
    assert.deepEqual(parsed.syllables.map(item => item.source_text), [source]);
    assert.deepEqual(parsed.syllables[0].components.map(item => item.role), ["BASE", "VOWEL"]);
  }
}

for (const base of bases) {
  for (const subscript of [...baseConsonants, ...independentVowels]) {
    const source = base + "្" + subscript;
    const parsed = parseOrthographicSyllables(source);
    assert.ok(["PARSED", "AMBIGUOUS"].includes(parsed.status), "B+COENG+S " + source + " " + parsed.status);
    assert.equal(parsed.alternatives[0].syllables.map(item => item.source_text).join(""), source);
    assert.deepEqual(parsed.alternatives[0].syllables[0].components.map(item => item.role), ["BASE", "SUBSCRIPT"]);
  }
}
console.log("Unicode 18 Khmer base/vowel/coeng inventory: PASS");


for (const base of bases) {
  const parsed = parseOrthographicSyllables(base + "៌");
  assert.equal(parsed.status, "PARSED", "initial ROBAT " + base);
  assert.ok(parsed.alternatives[0].syllables[0].grammar_alternatives.some(item => item.grammar_roles.includes("INITIAL_ROBAT")));
}

for (const base of bases) {
  for (const subscript of [...baseConsonants, ...independentVowels]) {
    const postSubscript = parseOrthographicSyllables(base + "្" + subscript + "៌");
    assert.equal(postSubscript.status, "PARSED", "ROBAT after subscript " + base + subscript);
    const roles = postSubscript.alternatives[0].syllables[0].grammar_alternatives.flatMap(item => item.grammar_roles);
    assert.ok(roles.includes("SUBSCRIPT_CLUSTER"));
    assert.ok(roles.includes("ROBAT_AFTER_SUBSCRIPT"));

    const initialThenSubscript = parseOrthographicSyllables(base + "៌្" + subscript);
    assert.ok(["PARSED", "AMBIGUOUS"].includes(initialThenSubscript.status));
    const roleAlternatives = initialThenSubscript.alternatives.flatMap(parseAlternative =>
      parseAlternative.syllables[0].grammar_alternatives.map(item => item.grammar_roles)
    );
    assert.ok(roleAlternatives.some(items => items.includes("INITIAL_ROBAT")));
    assert.ok(roleAlternatives.some(items => items.includes("SUBSCRIPT_CLUSTER")));
  }
}
console.log("Unicode 18 Khmer ROBAT position matrix: PASS");
