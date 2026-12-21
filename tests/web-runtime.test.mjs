import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { convert, parseSyllable, scanOrthographicComponents, tokenize, getStatusNotice } from "../src/khmer-engine-core.js";
import { parseOrthographicSyllables } from "../src/orthographic-syllables.js";

const adversarial = "ក គ កា គា កូ គូ កី គី កេ គេ កែ គែ កើ គើ កៅ គៅ ប ប៉ ប៊ ផ ព ត ថ ទ ធ ច ឆ ជ ឈ ស ហ វ";

const phoneticSchema = JSON.parse(readFileSync(new URL("../schemas/phonetic-result.schema.json", import.meta.url), "utf8"));
assert.equal(phoneticSchema.properties.schema.const, "khmer-phonetic-result/v1");
const serviceHtml = readFileSync(new URL("../index.html", import.meta.url), "utf8");
assert.doesNotMatch(serviceHtml, /source-result|source-card/u, "the original Khmer input must not be duplicated as a fourth output card");
assert.match(serviceHtml, /id="mode-phonetic"/u, "the phonetic mode must be selectable");
assert.match(serviceHtml, /id="mode-romanization"/u, "the romanization mode must be selectable");
assert.doesNotMatch(serviceHtml, /data-method-panel="romanization"/u, "romanization mode must not render a second Ukrainian output panel");
assert.match(serviceHtml, /id="romanization-panel"/u, "the Latin romanization intermediate must remain visible");
assert.match(serviceHtml, /data-method-panel="phonetic"/u, "IPA and phonetic Ukrainian output must be isolated");
assert.match(serviceHtml, /id="ua-result"/u, "the service must expose one primary Ukrainian output");
assert.doesNotMatch(serviceHtml, /id="ua-orthographic-panel"|id="ua-romanization-panel"/u, "duplicate Ukrainian romanization result cards must not be rendered");
const mainJs = readFileSync(new URL("../src/main.js", import.meta.url), "utf8");
assert.doesNotMatch(mainJs, /buildRomanizationIpaCandidate|romanizationIpaText|romanizationIpaUaOutput/u, "romanization must not be routed through a speculative IPA candidate");
assert.match(mainJs, /activeMode === "romanization" \? romanizationUaOutput : phoneticUaOutput/u, "romanization mode must use the single direct orthographic renderer");
const expectedIpa = "/kɑː/ /kɔː/ /kaː/ /kiə/ /koː/ /kuː/ /kəj/ /kiː/ /keː/ /kei/ /kaeː/ /kɛː/ /kɑːə/ /kəː/ /kau/ /kəu/ /ɓɑː/ /paː/ /ɓɔː/ /pʰɑː/ /pɔː/ /tɑː/ /tʰɑː/ /tɔː/ /tʰɔː/ /cɑː/ /cʰɑː/ /cɔː/ /cʰɔː/ /sɑː/ /hɑː/ /ʋɔː/";
const expectedUa = "ка ко ка кіє ко ку кей кі ке кей кае ке кае ке кау кеу ба па бо п'а по та т'а то т'о тьа ть'а тьо ть'о са га во";

const tokens = tokenize(adversarial);
assert.equal(tokens.filter((token) => /\S/u.test(token)).length, 32, "the 32-unit adversarial block must remain 32 orthographic units");

const tierInput = "កិ";
const strictTier = convert(tierInput, "khmer-pph-careful-citation-v1", { outputLevel: "strict" });
const softTier = convert(tierInput, "khmer-pph-careful-citation-v1", { outputLevel: "balanced" });
const superSoftTier = convert(tierInput, "khmer-pph-careful-citation-v1", {
  outputLevel: "exploratory",
  distilledSyllables: {
    "កិ": {
      orthography: "កិ",
      google_phonemic_tokens: ["k", "e", "ʔ"],
      status: "PROVISIONAL",
      uncertainty: ["NEURAL_TEACHER_PREDICTION_NOT_SOURCE_ATTESTED"],
      teacher_checkpoint_sha256: "fixture-checkpoint",
    },
  },
});
assert.equal(strictTier.output_level, "strict");
assert.equal(strictTier.ipa, "⟦NOT_ESTABLISHED⟧", "Strict must not use a neural OOV prediction or a partial onset");
assert.equal(strictTier.ua, "???");
assert.equal(softTier.output_level, "balanced");
assert.ok(softTier.ipa.includes("/k/???"), "Soft may expose the registered onset as a partial IPA candidate");
assert.ok(softTier.ua.includes("к???"), "Soft must retain the known onset while marking the unresolved remainder");
assert.equal(superSoftTier.output_level, "exploratory");
assert.equal(superSoftTier.ipa, "/keʔ/", "Super-soft must use the static neural-distilled candidate, not execute a model");
assert.equal(superSoftTier.ua, "ке", "The neural candidate must pass through the shared IPA-to-Ukrainian adapter");
assert.equal(superSoftTier.units[0].partial_candidate_kind, "NEURAL_DISTILLED_OOV_SYLLABLE");
assert.equal(superSoftTier.phonetic_result.units[0].ipa_kind, "PHONEMIC");
assert.equal(strictTier.tier_coverage.strict.ipa_candidate_coverage, 0);
assert.equal(softTier.tier_coverage.soft.ipa_candidate_coverage, 1,
  "Soft must increase IPA-candidate coverage over Strict on an OOV input with a known onset");
assert.equal(superSoftTier.tier_coverage.super_soft.nonempty_output_coverage, 1,
  "Super-soft must return a non-empty output for every linguistic input unit, including explicit unknown markers");
assert.equal(superSoftTier.phonetic_result.units[0].ukrainian_kind, "IPA_DERIVED_PROVISIONAL");
assert.ok(superSoftTier.phonetic_result.units[0].typed_ipa.provenance.includes("CANDIDATE:PROVISIONAL-FULL-IPA"));
assert.match(getStatusNotice(superSoftTier), /офлайнової нейромережевої дистиляції/u);
assert.doesNotMatch(getStatusNotice(superSoftTier), /зовнішній IPA-кандидат/u);
const superSoftUnsupported = convert("☃", "khmer-pph-careful-citation-v1", { outputLevel: "exploratory" });
assert.ok(superSoftUnsupported.ipa.length > 0 && superSoftUnsupported.ua.length > 0,
  "Super-soft must always return a non-empty result string, even when the IPA itself is unresolved");

const result = convert(adversarial, "khmer-pph-careful-citation-v1");
assert.ok(result, "adversarial block must produce a result");
assert.equal(result.status, "PROPOSED");
assert.equal(result.ipa, expectedIpa);
assert.equal(result.ua, expectedUa);
assert.equal(result.units.filter((unit) => unit.status !== "PUNCTUATION").length, 32);
assert.ok(result.units.filter((unit) => unit.status !== "PUNCTUATION").every((unit) => unit.status === "PROPOSED"), "no linguistic unit in the 32-item regression block may remain unresolved");
 
const unresolvedWord = convert("កម្ពុជាប្រជាធិបតេយ្យ", "khmer-pph-careful-citation-v1");
assert.deepEqual(
  tokenize("កម្ពុជាប្រជាធិបតេយ្យ"),
  ["កម្ពុជា", " ", "ប្រជាធិបតេយ្យ"],
  "known multi-cluster lexical fixtures must be recognized without requiring whitespace between Khmer words",
);
assert.equal(unresolvedWord.ipa, "/kam.pu.ciə/ /prɑ.ciə.tʰɨp.paʔ.taj/", "the browser IPA result must use the local source-backed fixture plus exact Google phonemic lexical candidate");
assert.equal(unresolvedWord.ua, "кампутьіє пратьієт'иппатай", "the browser IPA adapter must render the local lexical candidate and append one uncertainty marker");
assert.ok(unresolvedWord.ipa.includes("/prɑ.ciə.tʰɨp.paʔ.taj/"), "the complete lexical IPA candidate must render without a fabricated unknown tail");
assert.ok(unresolvedWord.ua.includes("пратьієт'иппатай") && !unresolvedWord.ua.includes("???"), "the complete lexical Ukrainian candidate must render without a fabricated unknown tail");
assert.equal(unresolvedWord.status, "PROVISIONAL");
assert.equal(unresolvedWord.confidence_tier, "C");
assert.equal(unresolvedWord.selected_external_candidate, null, "archived external candidates must not replace the local deterministic engine output");
assert.equal(unresolvedWord.archived_external_candidate.provider, "khmer-phonemizer");
assert.equal(unresolvedWord.external_candidates.find((candidate) => candidate.provider === "khmer-phonemizer").profile_match, "UNVERIFIED");
assert.equal(unresolvedWord.external_candidates.length, 2, "both previously captured provider IPA candidates must remain inspectable");
assert.equal(unresolvedWord.external_candidates.find((candidate) => candidate.provider === "mekongphon").mapping_failure, "y");
assert.equal(unresolvedWord.backend_failures[0].provider, "epitran", "rejected provider output must remain visible as a failure, not be promoted to IPA");
assert.ok(unresolvedWord.canonical_ipa.endsWith("⟦NOT_ESTABLISHED⟧"), "the canonical IPA lane must retain the typed unresolved marker; display-tier candidates remain separate");
assert.ok(unresolvedWord.canonical_ua.endsWith("???"), "the canonical IPA-derived target must retain the unresolved second word marker");
const unresolvedUnits = unresolvedWord.units.filter((unit) => unit.status === "EVIDENCE_LIMITED" || unit.status === "NOT_ESTABLISHED");
assert.equal(unresolvedUnits.length, 1, "word segmentation must preserve the unresolved second lexical word as one unit");
assert.equal(unresolvedUnits[0].source, "ប្រជាធិបតេយ្យ");
assert.equal(unresolvedUnits[0].partial_candidate_kind, "LEXICAL_PHONEMIC_CANDIDATE");
assert.ok(unresolvedUnits[0].provisional_ukrainian && unresolvedUnits[0].provisional_ukrainian !== "???", "the exact Google phonemic lexical entry must be retained as a complete provisional candidate");
assert.ok(unresolvedUnits[0].orthographic_fallback_ukrainian, "the separate orthographic candidate must remain inspectable");
const unresolvedTypedUnits = unresolvedWord.phonetic_result.units.filter((unit) => unit.status === "EVIDENCE_LIMITED" || unit.status === "NOT_ESTABLISHED");
assert.equal(unresolvedTypedUnits.length, 1, "machine-readable IPA provenance must retain word-level uncertainty");
assert.equal(unresolvedTypedUnits[0].ukrainian_kind, "IPA_DERIVED_PROVISIONAL", "the visible Ukrainian target must be typed as an IPA-derived lexical candidate");
assert.ok(!unresolvedTypedUnits[0].ukrainian.includes("???"), "a complete lexical candidate must not carry a fake unresolved-segment suffix");
assert.ok(unresolvedTypedUnits[0].ipa && !unresolvedTypedUnits[0].ipa.includes("NOT_ESTABLISHED"), "the typed result must retain the bare provisional IPA separately");


const bySource = Object.fromEntries(result.units.map((unit) => [unit.source, unit]));
assert.deepEqual(
  { ipa: bySource["ប"].ipa, ua: bySource["ប"].ua },
  { ipa: "/ɓɑː/", ua: "ба" },
);
assert.deepEqual(
  { ipa: bySource["ប៉"].ipa, ua: bySource["ប៉"].ua },
  { ipa: "/paː/", ua: "па" },
);
assert.deepEqual(
  { ipa: bySource["ប៊"].ipa, ua: bySource["ប៊"].ua },
  { ipa: "/ɓɔː/", ua: "бо" },
);
assert.deepEqual(
  { ipa: bySource["ផ"].ipa, ua: bySource["ផ"].ua },
  { ipa: "/pʰɑː/", ua: "п'а" },
);

assert.equal(parseSyllable("កx").status, "INVALID_OR_UNSUPPORTED");
assert.deepEqual(parseSyllable("កx").unknown, ["x"]);
assert.equal(parseSyllable("កx").ipa, undefined);
const coengSubscriptFixtureCollision = tokenize("ក្ក");
assert.deepEqual(coengSubscriptFixtureCollision, ["ក្ក"], "a lexical fixture must never split a consonant following COENG from its orthographic base");
const coengSubscriptResult = convert("ក្ក", "khmer-pph-careful-citation-v1");
assert.equal(coengSubscriptResult.units.length, 1);
assert.equal(coengSubscriptResult.units[0].status, "NOT_ESTABLISHED", "a structurally valid cluster without full IPA must expose its provisional onset while retaining its parser status");
assert.equal(coengSubscriptResult.ipa, "/k/???");
assert.equal(coengSubscriptResult.ua, "к???");

const kingdom = "ព្រះរាជាណាចក្រ";
const kingdomAnalysis = parseSyllable(kingdom);
assert.notEqual(kingdomAnalysis.status, "INVALID_OR_UNSUPPORTED", "the visible Khmer code points in the reported input are all represented in the orthographic inventory");
assert.deepEqual(kingdomAnalysis.unknown, [], "known Khmer graphemes and coeng sequences must not be misreported as unknown");
assert.equal(kingdomAnalysis.graphemes.map((g) => g.text).join(""), kingdom, "the structural trace must account for every source code point");
assert.ok(kingdomAnalysis.additional_consonants.length > 0, "additional known consonants must remain structural rather than being classified as unknown");
assert.equal(kingdomAnalysis.syllabification_status, "NOT_ESTABLISHED", "multiple consonants in one conservative chunk must not trigger guessed syllable boundaries");
const kingdomResult = convert(kingdom, "khmer-pph-careful-citation-v1");
assert.equal(kingdomResult.source, kingdom);
assert.ok(kingdomResult.units.every((unit) => unit.status !== "INVALID_OR_UNSUPPORTED"), "lack of a lexical IPA fixture is NOT_ESTABLISHED, not malformed Unicode");
assert.equal(kingdomResult.complete, false, "structural recognition must not be mistaken for established pronunciation");
const astralUnsupported = parseSyllable("🧪");
assert.deepEqual(astralUnsupported.unknown, ["🧪"], "unsupported supplementary-plane characters must be reported as one code point, not UTF-16 surrogates");
assert.deepEqual(astralUnsupported.unknown_codepoints, ["U+1F9EA"]);

const mixedScriptUnit = convert("កx", "khmer-pph-careful-citation-v1");
assert.equal(mixedScriptUnit.status, "EVIDENCE_LIMITED");
assert.equal(mixedScriptUnit.units.length, 2);
assert.equal(mixedScriptUnit.units[0].source, "ក");
assert.equal(mixedScriptUnit.units[0].status, "PROPOSED");
assert.equal(mixedScriptUnit.units[1].source, "x");
assert.equal(mixedScriptUnit.units[1].status, "INVALID_OR_UNSUPPORTED");
assert.equal(mixedScriptUnit.ipa, "/kɑː/⟦INVALID_OR_UNSUPPORTED⟧");

assert.equal(parseSyllable("ក៊").status, "EVIDENCE_LIMITED");
assert.equal(parseSyllable("គ៉").status, "EVIDENCE_LIMITED");
assert.equal(parseSyllable("ក៊").register_rule, "NON_STANDARD_SHIFTER_USE");

const paakApproximation = convert("ពាក់", "khmer-pph-careful-citation-v1");
assert.equal(paakApproximation.units.length, 1, "ពាក់ must remain one lexical unit");
assert.equal(paakApproximation.units[0].partial_candidate_kind, "LEXICAL_PHONEMIC_CANDIDATE", "an exact Google phonemic dictionary entry must outrank an onset-only hint");
assert.equal(paakApproximation.units[0].provisional_ipa, "peak", "the source phonemic tokens must be converted through the typed IPA adapter");
assert.equal(paakApproximation.units[0].provisional_ukrainian, "пеак", "the complete provisional IPA candidate must be adapted into Ukrainian");
assert.equal(paakApproximation.ua, "пеак", "Soft must expose the complete lexical IPA candidate without a fake unknown tail");
assert.equal(paakApproximation.units[0].orthographic_fallback_ukrainian, "Пеак", "the orthographic romanization candidate must remain available but separately typed");
assert.equal(paakApproximation.phonetic_result.units[0].ukrainian, "пеак", "the typed IPA-first result must preserve the complete lexical candidate through the same adapter");
assert.equal(paakApproximation.phonetic_result.units[0].ukrainian_kind, "IPA_DERIVED_PROVISIONAL");
assert.equal(paakApproximation.phonetic_result.units[0].ipa, "peak", "the typed IPA value must remain bare IPA without display uncertainty markers");
assert.equal(paakApproximation.phonetic_result.units[0].ipa_kind, "PHONEMIC");
assert.deepEqual(paakApproximation.phonetic_result.units[0].provenance.structure, ["unicode17-ch16"]);
assert.deepEqual(paakApproximation.phonetic_result.units[0].provenance.phonology, ["GOOGLE_SOURCE:google-khmer-pronunciation-sample-2026", "GOOGLE_SOURCE_REVISION:a90601024f07ab7e96c911243324e0adeb16da96", "IPA_MAP:2026-11-25.1"], "Google phonemic provenance must remain explicit and distinct from structural evidence");

const multipleShifters = convert("ស៊៉ា", "khmer-pph-careful-citation-v1");
assert.equal(multipleShifters.canonical_status, "EVIDENCE_LIMITED", "the canonical engine status must retain the unresolved evidence state");
assert.equal(multipleShifters.status, "PROVISIONAL", "the display status must disclose the separately exposed onset-only IPA candidate");
assert.equal(multipleShifters.units[0].provisional_ipa, "s", "a register conflict must not erase the independently identifiable onset");
assert.equal(multipleShifters.units[0].provisional_ukrainian, "с???", "the partial target must retain an explicit unknown remainder");
assert.equal(multipleShifters.ipa, "/s/???", "the primary IPA line must expose the known onset and end with the uncertainty marker");
assert.equal(multipleShifters.ua, "с???", "the primary Ukrainian line must expose the known onset without pretending the whole form is resolved");
assert.equal(multipleShifters.phonetic_result.units[0].ipa, "s", "typed IPA must contain only the actual IPA candidate, not the display status marker");
assert.equal(multipleShifters.phonetic_result.partial, true, "an onset-only candidate is a partial result, not a total abstention");


const mixed = convert("ក ☃ គ", "khmer-pph-careful-citation-v1");
assert.equal(mixed.status, "EVIDENCE_LIMITED");
assert.equal(mixed.complete, false);
assert.equal(mixed.partial, true);
assert.equal(mixed.ipa, "/kɑː/ ⟦INVALID_OR_UNSUPPORTED⟧ /kɔː/");
assert.equal(mixed.ua, "ка ??? ко");
const unresolved = mixed.units.find((x) => x.status === "NOT_ESTABLISHED" || x.status === "INVALID_OR_UNSUPPORTED");
assert.ok(unresolved, "mixed input must isolate an unresolved unit rather than hiding neighboring evidence-backed units");
assert.equal(mixed.units.find((x) => x.source === "ក")?.ua, "ка");
assert.equal(mixed.units.find((x) => x.source === "គ")?.ua, "ко");
assert.equal(mixed.phonetic_result.schema, "khmer-phonetic-result/v1");
assert.equal(mixed.phonetic_result.partial, true);
assert.deepEqual(mixed.phonetic_result.pipeline, ["source-orthography", "structural-analysis", "source-phonology", "ipa", "ukrainian-target-adaptation"]);
assert.equal(mixed.phonetic_result.units[0].ipa, "kɑː", "typed result stores bare IPA, without display delimiters");
assert.equal(mixed.phonetic_result.units[0].ipa_kind, "PHONEMIC", "the source lexical IPA adapter must preserve its declared phonemic representation kind");
assert.deepEqual(mixed.phonetic_result.units[0].rule_trace, ["KHMER_LEXICAL_FIXTURE", "IPA_TO_UKRAINIAN_LONGEST_MATCH"]);
assert.equal(mixed.phonetic_result.units.length, mixed.units.length);
assert.equal(mixed.phonetic_result.units[0].provenance.phonology[0], "wiktionary:ka", "lexical provenance must remain distinct from structural Unicode provenance");
assert.equal(mixed.phonetic_result.units[1].ipa_kind, "NOT_APPLICABLE", "punctuation has no IPA transcription kind");
assert.equal(mixed.phonetic_result.units[2].ipa_kind, "UNRESOLVED");
assert.equal(mixed.phonetic_result.units[2].uncertainty[0].status, "INVALID_OR_UNSUPPORTED");
assert.ok(phoneticSchema.required.every((key) => Object.hasOwn(mixed.phonetic_result, key)));
assert.ok(phoneticSchema.$defs.unit.required.every((key) => Object.hasOwn(mixed.phonetic_result.units[0], key)));
assert.deepEqual(Object.keys(mixed.phonetic_result.units[0]).sort(), Object.keys(phoneticSchema.$defs.unit.properties).sort());


const mixedScriptNumeralSource = "កLlenguatgeគ៦១១";
const mixedScriptNumeralTokens = tokenize(mixedScriptNumeralSource);
assert.deepEqual(mixedScriptNumeralTokens, ["ក", "Llenguatge", "គ", "៦១១"]);
const mixedScriptNumeralResult = convert(mixedScriptNumeralSource, "khmer-pph-careful-citation-v1");
assert.equal(mixedScriptNumeralResult.units.map((unit) => unit.source).join(""), mixedScriptNumeralSource);
assert.deepEqual(mixedScriptNumeralResult.units.map((unit) => unit.status), [
  "PROPOSED", "INVALID_OR_UNSUPPORTED", "PROPOSED", "NON_LINGUISTIC",
]);
assert.equal(mixedScriptNumeralResult.units[3].ipa, "៦១១");
assert.equal(mixedScriptNumeralResult.units[3].ua, "៦១១");
assert.equal(mixedScriptNumeralResult.phonetic_result.units[3].ipa_kind, "NOT_APPLICABLE");
assert.deepEqual(mixedScriptNumeralResult.phonetic_result.units[3].uncertainty, []);
assert.equal(mixedScriptNumeralResult.ipa, "/kɑː/⟦INVALID_OR_UNSUPPORTED⟧/kɔː/៦១១");
const numeralOnlyResult = convert("៦១១", "khmer-pph-careful-citation-v1");
assert.equal(numeralOnlyResult.source, "៦១១");
assert.equal(numeralOnlyResult.numeric_expansion.status, "EXPANDED");
assert.equal(numeralOnlyResult.numeric_expansion.tokens[0].spoken_form, "ប្រាំមួយ​រយ​ដប់​មួយ");
assert.equal(numeralOnlyResult.complete, false);
assert.notEqual(numeralOnlyResult.ipa, "៦១១");
assert.ok(["PROVISIONAL", "EVIDENCE_LIMITED", "NOT_ESTABLISHED"].includes(numeralOnlyResult.status));
assert.ok(numeralOnlyResult.phonetic_result.units.length > 0);
console.log("Mixed-script and Khmer numeral boundaries: PASS");

console.log("web-runtime regression tests: PASS");


// Single selected pronunciation profile: careful citation-form Khmer from Phnom Penh.
const selectedProfile = convert("ច្រើន", "khmer-pph-careful-citation-v1");
assert.equal(selectedProfile.ipa, "/craən/");
assert.equal(selectedProfile.ua, "тьраен");
assert.equal(selectedProfile.status, "PROPOSED");
for (const rejectedProfile of ["careful_standard", "phnom_penh_colloquial", "established_form"]) {
  assert.throws(() => convert("ច្រើន", rejectedProfile), /Unsupported pronunciation profile/);
}

assert.deepEqual(tokenize("ប\u200C៊"), ["ប\u200C៊"], "ZWNJ must remain inside its Khmer run");
const zwnj = parseSyllable("ប\u200C៊");
assert.equal(zwnj.register, "second", "ZWNJ must not disrupt register-shifter resolution");
assert.equal(zwnj.register_rule, "TRIISAP");
assert.equal(zwnj.status, "ESTABLISHED_STRUCTURE");

const zeroWidthBoundary = convert("ក\u200Bគ", "khmer-pph-careful-citation-v1");
assert.equal(zeroWidthBoundary.ipa, "/kɑː/ /kɔː/");
assert.equal(zeroWidthBoundary.ua, "ка ко");
assert.equal(zeroWidthBoundary.status, "PROPOSED");

const mixedZeroWidth = tokenize("ក\u200Bគ");
assert.deepEqual(mixedZeroWidth, ["ក", "\u200B", "គ"]);

assert.throws(() => convert("ក", "unsupported_profile"), /Unsupported pronunciation profile/);
assert.equal(convert("   ", "khmer-pph-careful-citation-v1"), null);


const provisionalNotice = getStatusNotice(unresolvedWord);
assert.match(provisionalNotice, /локальний фонемний словниковий кандидат/u);
assert.match(provisionalNotice, /відповідність словникового профілю цільовому профілю не підтверджена/u);
assert.doesNotMatch(provisionalNotice, /зовнішній IPA-кандидат/u);
assert.doesNotMatch(provisionalNotice, /khmer-phonemizer/u, "archived provider diagnostics must not be presented as the selected local result");
const proposedNotice = getStatusNotice(convert("ក", "khmer-pph-careful-citation-v1"));
assert.match(proposedNotice, /PROPOSED/u);
assert.match(proposedNotice, /дослідницькими пропозиціями/u);
assert.equal(getStatusNotice({ status: "ESTABLISHED_STRUCTURE", note: "structure only" }), "");
assert.equal(
  getStatusNotice({ status: "NOT_ESTABLISHED", note: "not enough evidence" }),
  "not enough evidence",
);
assert.match(
  getStatusNotice({ status: "INVALID_OR_UNSUPPORTED", note: "unsupported" }),
  /не підтримується повністю/u,
);

const greetingSentence = "សួស្តី! ខ្ញុំឈ្មោះ សុភា។ ខ្ញុំមកពីប្រទេសកម្ពុជា ហើយខ្ញុំចូលចិត្តរៀនភាសាថ្មីៗ និងអានសៀវភៅ។";
const greetingResult = convert(greetingSentence, "khmer-pph-careful-citation-v1");
assert.equal(greetingResult.source, greetingSentence.normalize("NFC"));
assert.equal(
  greetingResult.units.map((unit) => unit.source).join("").replace(/\s/gu, ""),
  greetingSentence.normalize("NFC").replace(/\s/gu, ""),
  "candidate word boundaries may add spaces, but no source characters may be lost",
);
assert.ok(greetingResult.word_segmentation.tokens.length > 0);
assert.ok(greetingResult.units.length > 0);
assert.equal(greetingResult.complete, false);
assert.ok(!greetingResult.ipa.includes("⟦ВИМОВУ НЕ ВСТАНОВЛЕНО ДЛЯ ЧАСТИНИ ВВОДУ⟧"));
assert.ok(!greetingResult.ua.includes("⟦ТРАНСКРИПЦІЮ НЕ ВСТАНОВЛЕНО ДЛЯ ЧАСТИНИ ВВОДУ⟧"));
assert.ok(greetingResult.ipa.includes("/kam.pu.ciə/"), "known lexical IPA must survive an unresolved neighboring unit");
assert.ok(greetingResult.ua.includes("кампутьіє"), "known IPA-derived Ukrainian output must survive an unresolved neighboring unit");
assert.ok(greetingResult.ipa.includes("???"), "unresolved units must retain a visible uncertainty marker after any supported onset");
assert.ok(greetingResult.ua.includes("???"), "the IPA-derived Ukrainian line must retain the same local uncertainty marker");
console.log("full Khmer sentence integrity: PASS");

const unicodePunctuation = "ក。គ";
assert.deepEqual(tokenize(unicodePunctuation), ["ក", "。", "គ"]);
const unicodePunctuationResult = convert(unicodePunctuation, "khmer-pph-careful-citation-v1");
assert.equal(unicodePunctuationResult.source, unicodePunctuation);
assert.equal(unicodePunctuationResult.units.map((unit) => unit.source).join(""), unicodePunctuation);
assert.deepEqual(
  unicodePunctuationResult.units.map((unit) => unit.status),
  ["PROPOSED", "PUNCTUATION", "PROPOSED"],
  "Unicode punctuation must separate neighboring Khmer units without downgrading either one",
);
assert.equal(unicodePunctuationResult.ipa, "/kɑː/。/kɔː/");
assert.equal(unicodePunctuationResult.ua, "ка。ко");
console.log("Unicode punctuation boundary preservation: PASS");



const orthographicComponents = scanOrthographicComponents("ខ្ញុំ");
assert.equal(orthographicComponents.schema, "khmer-orthographic-components/v1");
assert.equal(typeof orthographicComponents.source_text, "string");
assert.equal(orthographicComponents.status, "ESTABLISHED_STRUCTURE");
assert.deepEqual(orthographicComponents.components.map((item) => [item.role, item.text, item.start, item.end]), [
  ["BASE", "ខ", 0, 1], ["SUBSCRIPT", "្ញ", 1, 3], ["VOWEL", "ុ", 3, 4], ["OTHER_SIGN", "ំ", 4, 5],
]);
assert.equal(parseSyllable("ខ្ញុំ").orthographic_structure.status, "ESTABLISHED_STRUCTURE");
const ambiguousOrthography = scanOrthographicComponents("សង្គ្រាម");
assert.equal(ambiguousOrthography.status, "EVIDENCE_LIMITED");
assert.ok(ambiguousOrthography.components.some((item) => item.status === "AMBIGUOUS_BASE_ROLE"));
const supplementaryOffset = scanOrthographicComponents("🧪ខ្ញុំ");
assert.deepEqual(supplementaryOffset.components.slice(0, 3).map((item) => [item.start, item.end]), [[0, 1], [1, 2], [2, 4]]);
assert.equal(supplementaryOffset.offset_unit, "unicode_code_point");


const subscriptIndependentVowel = parseSyllable("ផ្ឯម");
assert.deepEqual(subscriptIndependentVowel.subscript_independent_vowels, ["ឯ"]);
assert.deepEqual(subscriptIndependentVowel.subscripts, []);
assert.equal(subscriptIndependentVowel.status, "EVIDENCE_LIMITED");
assert.equal(subscriptIndependentVowel.syllabification_status, "NOT_ESTABLISHED");
assert.equal(subscriptIndependentVowel.orthographic_structure.status, "EVIDENCE_LIMITED");
assert.equal(subscriptIndependentVowel.ipa, undefined, "subscript independent-vowel structure must not manufacture IPA");



// Unicode 18 §16.4 orthographic-syllable grammar parser: structural only.
const grammarExamples = new Map([
  ["ទេ", ["ទេ"]],
  ["ខ្ញុំ", ["ខ្ញុំ"]],
  ["ច្រើន", ["ច្រើ", "ន"]],
  ["សង្គ្រាម", ["ស", "ង្គ្រា", "ម"]],
  ["ហើ្យ", ["ហើ្យ"]],
  ["ហើយ", ["ហើ", "យ"]],
  ["សញ្ញា", ["ស", "ញ្ញា"]],
  ["ស៊ី", ["ស៊ី"]],
  ["ប៉ី", ["ប៉ី"]],
  ["អាយ៌", ["អា", "យ៌"]],
  ["ម៉្ងៃ", ["ម៉្ងៃ"]],
  ["ប‌៊ីយែរ", ["ប‌៊ី", "យែ", "រ"]],
  ["ពត៌មាន", ["ព", "ត៌", "មា", "ន"]],
  ["រាជរ្សី", ["រា", "ជ", "រ្សី"]],
  ["ម៊្ហែត", ["ម៊្ហែ", "ត"]],
  ["វ‌ិទូ", ["វ‌ិ", "ទូ"]],
  ["វ‍ិទូ", ["វ‍ិ", "ទូ"]],
]);
for (const [source, expected] of grammarExamples) {
  const parsed = parseOrthographicSyllables(source);
  assert.equal(parsed.status, "PARSED", "Unicode 18 grammar example must parse: " + source);
  assert.deepEqual(parsed.syllables.map((item) => item.source_text), expected);
  assert.equal(parsed.syllables.map((item) => item.source_text).join(""), source);
  assert.ok(parsed.syllables.every((item) => item.end > item.start));
  assert.ok(parsed.syllables.every((item) => [...item.source_text].length === item.end - item.start));
}
const documentedShifterControl = parseOrthographicSyllables("ប\u200C៊");
assert.equal(documentedShifterControl.status, "PARSED");
assert.deepEqual(documentedShifterControl.syllables[0].grammar_extensions, [
  "U+200C-before-shifter (§16.4.1 textual exception)",
]);
assert.equal(parseOrthographicSyllables("ក្").status, "INVALID_OR_UNSUPPORTED");
assert.equal(parseOrthographicSyllables("កx").status, "INVALID_OR_UNSUPPORTED");
assert.match(parseOrthographicSyllables("កx").rejected_spans[0].reason, /UNMODELED_CHARACTER component/);
assert.match(parseOrthographicSyllables("ក្").rejected_spans[0].reason, /MALFORMED_COENG component/);
for (const unsupported of ["ឣ", "ឤ", "\u17B4", "\u17B5", "\u17D8"]) {
  assert.equal(parseOrthographicSyllables(unsupported).status, "INVALID_OR_UNSUPPORTED");
}
assert.equal(parseOrthographicSyllables("កេិ").status, "EVIDENCE_LIMITED");
assert.deepEqual(parseOrthographicSyllables("កេិ").rejected_spans.map((item) => [item.start, item.end]), [[2, 3]]);
assert.equal(parseOrthographicSyllables("ក\u200Cេ").status, "PARSED");
assert.equal(parseOrthographicSyllables("ក\u200Dេ").status, "PARSED");
assert.equal(parseOrthographicSyllables("ក\u200D៉").status, "EVIDENCE_LIMITED");
assert.equal(parseOrthographicSyllables("ក៌៉").status, "EVIDENCE_LIMITED");
assert.equal(parseOrthographicSyllables("ក្រ៌").status, "PARSED");
const grammarOffsets = parseOrthographicSyllables("ខ្ញុំ");
assert.deepEqual(grammarOffsets.syllables[0].components.map((item) => [item.start, item.end]), [[0, 1], [1, 3], [3, 4], [4, 5]]);
assert.equal(grammarOffsets.grammar_profile, "unicode-18.0.0-ch16.4-plus-ch16.4.1-shifter-control");
console.log("Unicode 18 Khmer orthographic-syllable parser: PASS");



// A single COENG pair can occupy either S production; retain both parse trees.
const ambiguousCoeng = parseOrthographicSyllables("ក្ក");
assert.equal(ambiguousCoeng.status, "AMBIGUOUS");
assert.equal(ambiguousCoeng.parse_count, "2");
assert.equal(ambiguousCoeng.segmentation_count, 1);
assert.equal(ambiguousCoeng.syllables, null);
assert.deepEqual(
  ambiguousCoeng.alternatives[0].syllables[0].grammar_alternatives.map((alternative) => alternative.grammar_roles).sort(),
  [["BASE", "SUBSCRIPT_CLUSTER"], ["BASE", "TRAILING_SUBSCRIPT"]].sort(),
);
assert.deepEqual(
  parseOrthographicSyllables("ខ្ញុំ").syllables[0].grammar_roles,
  ["BASE", "SUBSCRIPT_CLUSTER", "DEPENDENT_VOWEL", "OTHER_SIGN"],
);
assert.deepEqual(
  parseOrthographicSyllables("ហើ្យ").syllables[0].grammar_roles,
  ["BASE", "DEPENDENT_VOWEL", "TRAILING_SUBSCRIPT"],
);
console.log("Unicode 18 Khmer ambiguous grammar parse forest: PASS");



const subscriptIndependentVowelParse = parseOrthographicSyllables("ផ្ឯម");
assert.equal(subscriptIndependentVowelParse.status, "AMBIGUOUS");
assert.equal(subscriptIndependentVowelParse.parse_count, "2");
assert.equal(subscriptIndependentVowelParse.segmentation_count, 1);
assert.deepEqual(
  subscriptIndependentVowelParse.alternatives[0].syllables.map((syllable) => syllable.source_text),
  ["ផ្ឯ", "ម"],
);
assert.deepEqual(
  subscriptIndependentVowelParse.alternatives[0].syllables[0].grammar_alternatives.map((alternative) =>
    alternative.grammar_roles).sort(),
  [["BASE", "SUBSCRIPT_CLUSTER"], ["BASE", "TRAILING_SUBSCRIPT"]].sort(),
);
console.log("Unicode 18 Khmer subscript-independent-vowel ambiguity: PASS");


const manyAmbiguousSyllables = parseOrthographicSyllables("ក្ក".repeat(20));
assert.equal(manyAmbiguousSyllables.status, "AMBIGUOUS");
assert.equal(manyAmbiguousSyllables.parse_count, String(2 ** 20));
assert.equal(manyAmbiguousSyllables.segmentation_count, 1);
assert.equal(manyAmbiguousSyllables.alternatives[0].syllables.length, 20);
assert.ok(manyAmbiguousSyllables.alternatives[0].syllables.every((syllable) =>
  syllable.grammar_alternatives.length === 2));
console.log("Unicode 18 Khmer packed parse forest: PASS");


const repetitionMark = parseOrthographicSyllables("ម៊្ហែតៗ");
assert.equal(repetitionMark.status, "INVALID_OR_UNSUPPORTED");
assert.deepEqual(repetitionMark.rejected_spans.map((item) => [item.start, item.end]), [[6, 7]]);
assert.match(repetitionMark.rejected_spans[0].reason, /UNMODELED_CHARACTER component/);
console.log("Unicode 18 Khmer rejected-span diagnostics: PASS");
