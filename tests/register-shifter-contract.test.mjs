import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { parseSyllable } from "../src/khmer-engine-core.js";

const fixture = JSON.parse(
  readFileSync(new URL("../data/tests/register-shifter-contract.json", import.meta.url), "utf8")
);

assert.equal(fixture.schema_version, 1);
for (const item of fixture.cases) {
  const result = parseSyllable(item.surface);
  assert.equal(result.register, item.register, item.id);
  assert.equal(result.register_rule, item.rule, item.id);
  assert.equal(result.status, item.status, item.id);
}
const firstBaseSecondSubscript = parseSyllable("ក្គ");
assert.equal(firstBaseSecondSubscript.register, "second");
assert.equal(firstBaseSecondSubscript.register_context_rule, "COENG_SUBSCRIPT_REGISTER");
assert.ok(firstBaseSecondSubscript.sources.includes("r12a-orthography"));

const secondBaseFirstSubscript = parseSyllable("គ្ក");
assert.equal(secondBaseFirstSubscript.register, "first");
assert.equal(secondBaseFirstSubscript.register_context_rule, "COENG_SUBSCRIPT_REGISTER");

for (const subscript of ["ង", "ញ", "ន", "ម", "យ", "រ", "ល", "វ"]) {
  const result = parseSyllable("ក្" + subscript);
  assert.equal(result.register, "first", "first-consonant register exception: " + subscript);
  assert.equal(result.register_context_rule, "COENG_SUBSCRIPT_BASE_REGISTER_EXCEPTION");
}

const multiple = parseSyllable("កន្ត្រៃ");
assert.equal(multiple.status, "EVIDENCE_LIMITED");
assert.equal(multiple.register_context_rule, "MULTIPLE_COENG_REGISTER_UNRESOLVED");
console.log("Shared Khmer register-shifter and COENG-register contract passed in browser runtime");
