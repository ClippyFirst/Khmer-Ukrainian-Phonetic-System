import { convert, tokenize } from "../src/khmer-engine-core.js";
import { spelloutKhmerCardinal, expandKhmerNumericTokens } from "../src/khmer-numeric.js";
import { lookupGooglePhonemicCandidates } from "../src/google-phonemic-lexicon.js";
import fs from "node:fs";
import { mapIpa } from "../src/ukrainian-practical.js";
import { fromProvisionalFullIpa, adaptPhoneticResult } from "../src/khmer-ipa-result.js";
import { segmentKhmerWordsDetailed, segmentKhmerWordsCandidates, describeWordSegmentation, WORD_DICTIONARY_SIZE, WORD_SEGMENTER_ID, isKnownKhmerWord } from "../src/khmer-word-segmenter.js";
import fullWordFrequency from "../data/khmer/google-pronunciation-full-frequency.json" with { type: "json" };

const html = fs.readFileSync("index.html", "utf8");
const methodologyHtml = fs.readFileSync("methodology.html", "utf8");
const js = fs.readFileSync("src/main.js", "utf8") + "\n" + fs.readFileSync("src/khmer-engine-core.js", "utf8");
const outputLevelStart = html.indexOf('<select id="output-level"');
const outputLevelEnd = html.indexOf("</select>", outputLevelStart);
const outputLevelSelector = outputLevelStart >= 0 && outputLevelEnd >= 0 ? html.slice(outputLevelStart, outputLevelEnd + 9) : "";
const adapterSource = fs.readFileSync("src/ukrainian-practical.js", "utf8");
const policy = JSON.parse(fs.readFileSync("data/ukrainian/practical-policy.json", "utf8"));
const fixtures = JSON.parse(fs.readFileSync("data/tests/web-fixtures.json", "utf8"));
const coengOnsetRegistry = JSON.parse(fs.readFileSync("data/khmer/coeng-onset-candidates.json", "utf8"));
const adversarial = JSON.parse(fs.readFileSync("data/tests/adversarial-cases.json", "utf8"));
const wordSegmentationParity = JSON.parse(fs.readFileSync("data/tests/word-segmentation-parity.json", "utf8"));
const vite = fs.readFileSync("vite.config.js", "utf8");

if (WORD_DICTIONARY_SIZE !== 61980 || fullWordFrequency.entries.length !== 61980) {
  throw new Error("full Khmer word-frequency dictionary must contain 61,980 entries");
}
if (WORD_SEGMENTER_ID !== "google-khmer-pronunciation-frequency-viterbi-full-v1") {
  throw new Error("full Khmer word segmenter version is not exposed");
}
if (fullWordFrequency.metadata.phonemic_strings_included !== false
    || fullWordFrequency.metadata.google_source_license !== "CC BY 4.0"
    || fullWordFrequency.metadata.frequency_source_license !== "ODC-By 1.0") {
  throw new Error("full word-frequency dataset provenance or IPA separation metadata is missing");
}
for (const [word] of fullWordFrequency.entries) {
  if (!isKnownKhmerWord(word)) throw new Error("full dictionary word is not indexed: " + word);
  const pieces = segmentKhmerWordsDetailed(word);
  if (pieces.map((piece) => piece.text).join("") !== word) {
    throw new Error("full dictionary segmentation is not lossless: " + word);
  }
}

const cspTag = html.match(/<meta http-equiv="Content-Security-Policy" content="([^"]+)"/u)?.[1] ?? "";
if (!cspTag.includes("connect-src 'self'") || cspTag.includes("wasm-unsafe-eval")
    || cspTag.includes("connect-src 'none'") || cspTag.includes("https://")) {
  throw new Error("deterministic browser policy must allow same-origin static data only and no WASM eval or remote text endpoints");
}
if (html.includes('id="run-mekongphon"') || html.includes('id="mekongphon-ipa"')) {
  throw new Error("standalone neural model UI must not be part of the deterministic production engine");
}
if (js.includes("analyzeWithMekongPhon") || js.includes("BROWSER-LOCAL-INFERENCE")) {
  throw new Error("the production UI must use deterministic precomputed rules, not runtime neural inference");
}
if (!js.includes("analyzeInWorker") || !js.includes("outputLevelMode")) {
  throw new Error("the deterministic engine worker and output-tier controls must be wired into the browser UI");
}
for (const x of ["Content-Security-Policy", "src/main.js", 'id="source"', 'id="results"']) {
  if (!html.includes(x)) throw new Error("index missing " + x);
if (!outputLevelSelector.includes('value="strict"') || !outputLevelSelector.includes('value="balanced"') || !outputLevelSelector.includes('value="exploratory"')) throw new Error("all three evidence-aware output levels must be selectable");
if (!js.includes('outputLevelMode === "strict"') || !js.includes('outputLevelMode === "exploratory"') || !js.includes('outputLevel?.addEventListener("change"')) throw new Error("output-level presentation policy is not wired to the interface");
if (!js.includes('unit.partial_candidate_kind === "ONSET_ONLY"')) throw new Error("the primary detail view must distinguish onset-only IPA previews from orthographic fallback");
}
for (const x of ["Регістри, шифтери та кластери", "контекстна українська йотація", "/c/","/h/","/ʋ/","/w/","Валідація складних випадків","ភាសាខ្មែរ","п\u0027ієса к\u0027мае"]) {
  if (!methodologyHtml.includes(x)) throw new Error("methodology missing " + x);
}
for (const x of ["NOT_ESTABLISHED", "EVIDENCE_LIMITED", "BA_TO_PA_EXCEPTION", "MULTIPLE_REGISTER_SHIFTERS", "khmer-pph-careful-citation-v1", "practical-policy.json", "web-fixtures.json"]) {
  if (!js.includes(x)) throw new Error("web adapter missing " + x);
}
if (js.includes("const CONSONANTS = {") || js.includes("const UA = {") || js.includes("const VOWELS = {")) {
  throw new Error("web adapter still contains duplicated linguistic mapping tables");
}
if (!vite.includes("index.html") || !vite.includes("methodology.html") || !vite.includes("system.html")) throw new Error("Vite config must build the service, canonical methodology and legacy redirect");
if (Object.keys(policy.segments).length < 40) throw new Error("Ukrainian policy unexpectedly incomplete");
if (Object.keys(fixtures).length < 16) throw new Error("web fixtures unexpectedly incomplete");
if (!fixtures["ជាខ្មែរ"] || fixtures["ជាខ្មែរ"].ipa !== "/ciə ˈkʰmae/" || fixtures["ជាខ្មែរ"].ua !== "тьіє к'мае") {
  throw new Error("direct source-attested Khmer phrase fixture missing or inconsistent");
}
if (!fixtures["ល្ងាច"] || fixtures["ល្ងាច"].ipa !== "/lŋiəc/" || fixtures["ល្ងាច"].ua !== "лнгієть") {
  throw new Error("source-attested Khmer cluster fixture missing or inconsistent");
}
const clusterMapping = mapIpa(fixtures["ល្ងាច"].ipa.slice(1, -1), policy);
if (clusterMapping.value !== fixtures["ល្ងាច"].ua || clusterMapping.unsupported !== null) {
  throw new Error("Khmer cluster IPA does not agree with the Ukrainian adapter");
}
const chaktomukSegmentation = tokenize("ក្រុងចតុម្មុខ").filter((unit) => /[\u1780-\u17d3]/u.test(unit));
if (JSON.stringify(chaktomukSegmentation) !== JSON.stringify(["ក្រុង", "ចតុម្មុខ"])) {
  throw new Error("compound proper name ក្រុងចតុម្មុខ must preserve the lexical span ចតុម្មុខ: " + JSON.stringify(chaktomukSegmentation));
}
if (fixtures["ចតុម្មុខ"]?.ipa !== "/caʔ.tom.muk/" || fixtures["ចតុម្មុខ"]?.status !== "PROPOSED") {
  throw new Error("Chaktomuk spelling-variant IPA proposal must retain its explicit evidence-limited status");
}
const chaktomukWord = convert("ចតុម្មុខ", "khmer-pph-careful-citation-v1");
if (chaktomukWord.ipa !== "/caʔ.tom.muk/" || chaktomukWord.ua !== "тьатоммук"
    || chaktomukWord.status !== "PROPOSED" || chaktomukWord.confidence_tier !== "B") {
  throw new Error("Chaktomuk lexical IPA must pass through the Ukrainian IPA adapter with provenance");
}
const chaktomukPhrase = convert("ក្រុងចតុម្មុខ", "khmer-pph-careful-citation-v1");
if (chaktomukPhrase.ipa !== "/kroŋ/ /caʔ.tom.muk/" || chaktomukPhrase.ua !== "кронг тьатоммук"
    || chaktomukPhrase.status !== "PROPOSED" || chaktomukPhrase.confidence_tier !== "B") {
  throw new Error("Krong Chaktomuk phrase must retain both lexical units through the IPA-first adapter");
}
const semivowelW = mapIpa("w", policy);
const longVowelPlusW = mapIpa("aːw", policy);
const diphthongAw = mapIpa("aw", policy);
const semivowelWLong = adaptPhoneticResult(fromProvisionalFullIpa("laːw"), { allowUncertain: true });
if (policy.segments.w?.default !== "в" || semivowelW.value !== "в"
    || longVowelPlusW.value !== "ав" || diphthongAw.value !== "ав"
    || semivowelWLong !== "лав") {
  throw new Error("every IPA /w/ context, including /aw/, must render Ukrainian в: " + JSON.stringify({
    policy: policy.segments.w, direct: semivowelW, longVowelPlusW, diphthongAw, typedSequence: semivowelWLong
  }));
}
const sourceBackedKhmerProbes = [
  ["រុង", "ruŋ", "рунг"],
  ["ឡឺត", "ləːt", "лет"],
  ["ឡាវ", "laːw", "лав"],
  ["ឌី", "ɗiː", "ді"],
];
for (const [word, expectedIpa, expectedUkrainian] of sourceBackedKhmerProbes) {
  const lexical = lookupGooglePhonemicCandidates(word);
  if (lexical.length !== 1 || lexical[0].parsed.ipa !== expectedIpa || !lexical[0].parsed.candidate) {
    throw new Error("source-backed Google phonemic lookup failed for " + word + ": " + JSON.stringify(lexical));
  }
  const output = convert(word, "khmer-pph-careful-citation-v1", { outputLevel: "balanced" });
  if (!output.ipa.includes("/" + expectedIpa + "/") || output.ua !== expectedUkrainian
      || output.status !== "PROVISIONAL" || output.ua.includes("???")) {
    throw new Error("complete source-backed provisional IPA must render without fake unknown tails for " + word + ": " + JSON.stringify({
      ipa: output.ipa, ua: output.ua, status: output.status
    }));
  }
}
const reportedPhrase = convert(
  "រុងឡឺត ឡាវឌី",
  "khmer-pph-careful-citation-v1",
  { outputLevel: "balanced" },
);
if (reportedPhrase.ipa !== "/ruŋ/ /ləːt/ /laːw/ /ɗiː/"
    || reportedPhrase.ua !== "рунг лет лав ді"
    || reportedPhrase.status !== "PROVISIONAL") {
  throw new Error("the exact reported Khmer phrase must flow through source-backed IPA and Ukrainian adaptation: " + JSON.stringify({
    ipa: reportedPhrase.ipa, ua: reportedPhrase.ua, status: reportedPhrase.status,
    units: reportedPhrase.units.map(item => item.source)
  }));
}
const generatedOovCandidate = convert(
  "កិ",
  "khmer-pph-careful-citation-v1",
  { outputLevel: "balanced", distilledSyllables: {
    "កិ": { tier: "soft", google_phonemic_tokens: ["k", "e", "ʔ"] },
  } },
);
if (generatedOovCandidate.ipa !== "/keʔ/" || generatedOovCandidate.ua !== "ке"
    || generatedOovCandidate.status !== "PROVISIONAL") {
  throw new Error("Soft must expose a complete generated CV candidate for an OOV input: " + JSON.stringify({
    ipa: generatedOovCandidate.ipa, ua: generatedOovCandidate.ua, status: generatedOovCandidate.status
  }));
}
const generatedOovStrict = convert(
  "កិ",
  "khmer-pph-careful-citation-v1",
  { outputLevel: "strict", distilledSyllables: {
    "កិ": { tier: "soft", google_phonemic_tokens: ["k", "e", "ʔ"] },
  } },
);
if (generatedOovStrict.ipa === "/keʔ/" || generatedOovStrict.ua === "ке") {
  throw new Error("Strict must not consume generated OOV CV/CVC candidates");
}
const contextualPalatalMapping = mapIpa("prɑciə", policy);
if (contextualPalatalMapping.value !== "пратьіє" || contextualPalatalMapping.unsupported !== null) throw new Error("IPA /c+iə/ must use Ukrainian contextual spelling with explicit project soft-sign distinction");
const directPhraseMapping = mapIpa(fixtures["ជាខ្មែរ"].ipa.slice(1, -1), policy);
if (directPhraseMapping.value !== fixtures["ជាខ្មែរ"].ua || directPhraseMapping.unsupported !== null) {
  throw new Error("direct Khmer phrase IPA does not agree with the Ukrainian adapter");
}
if (!fixtures["ភាសាខ្មែរ"] || fixtures["ភាសាខ្មែរ"].ipa !== "/pʰiəsaː kʰmae/" || fixtures["ភាសាខ្មែរ"].ua !== "п\u0027ієса к\u0027мае") {
  throw new Error("verified Khmer-language fixture missing or inconsistent");
}
if (!Object.hasOwn(policy.segments, "ae")) throw new Error("Khmer /ae/ target mapping missing");
if (policy.segments["kʰ"].default !== "к\u0027") throw new Error("canonical /kʰ/ target must be к apostrophe");
if (policy.segments["h"].default !== "г" || policy.segments["ɡ"].default !== "ґ" || policy.segments["x"].default !== "х") throw new Error("Ukrainian h/g/x target distinctions are missing");
if (policy.segments["w"].default !== "в" || policy.segments["w"].compatibility_ru !== "у") throw new Error("Ukrainian /w/ target must differ from Russian comparator");
if (!adapterSource.includes("const JOTATED_VOWELS") || !adapterSource.includes("syllableStart")) throw new Error("contextual Ukrainian /j/ yotation is missing");
for (const [ipa, expected] of [["ja je ji jo ju","я є ї йо ю"],["jaː","я"],["a.ja","ая"],["w","в"],["t͡s","ц"]]) {
  const mapped = mapIpa(ipa, policy);
  if (mapped.value !== expected || mapped.unsupported !== null) throw new Error("browser adapter mismatch for " + ipa + ": " + JSON.stringify(mapped));
}
for (const [ipa, expected] of [
  ["/ʔak.ˈsɑː kʰmae/", "акса к'мае"],
  ["/nɔ.ˈkɔː kʰmae/", "ноко к'мае"],
  ["/ʔak.ˈsɑː muːl/", "акса мул"],
]) {
  const mapped = mapIpa(ipa.slice(1, -1), policy);
  if (mapped.value !== expected || mapped.unsupported !== null) throw new Error("length-bearing Khmer IPA adapter mismatch for " + ipa + ": " + JSON.stringify(mapped));
}
for (const [word, ipa, ua, oldid] of [
  ["អក្សរខ្មែរ", "/ʔak.ˈsɑː kʰmae/", "акса к'мае", "87132823"],
  ["នគរខ្មែរ", "/nɔ.ˈkɔː kʰmae/", "ноко к'мае", "84887163"],
  ["អក្សរមូល", "/ʔak.ˈsɑː muːl/", "акса мул", "63698235"],
]) {
  if (!fixtures[word] || fixtures[word].ipa !== ipa || fixtures[word].ua !== ua || !fixtures[word].source_locator.includes("oldid=" + oldid)) {
    throw new Error("permanent Khmer Wiktionary fixture missing or inconsistent: " + word);
  }
  const mapped = mapIpa(ipa.slice(1, -1), policy);
  if (mapped.value !== ua || mapped.unsupported !== null) throw new Error("source IPA does not map to the fixture target: " + word);
}
const unknownIpa = mapIpa("kʰɥ", policy);
if (unknownIpa.value !== null || unknownIpa.unsupported !== "ɥ") throw new Error("browser adapter must withhold unsupported IPA");
if (!methodologyHtml.includes("контекстна українська йотація") || !methodologyHtml.includes("/w/ → в")) throw new Error("canonical methodology page lacks Ukrainian glide adaptation policy");
for (const [ipa, expected] of [["t͡s","ц"],["d͡z","дз"],["t͡ʃ","ч"],["d͡ʒ","дж"]]) if (policy.segments[ipa]?.default !== expected) throw new Error("Ukrainian affricate target is missing: " + ipa);
for (const [ipa, expected] of [
  ["h ɦ ɡ g x", "г г ґ ґ х"],
  ["t͡s d͡z t͡ʃ d͡ʒ", "ц дз ч дж"],
  ["tɕ dʑ", "ч дж"],
  ["cʰ", "ть'"],
  ["ja je ji jo ju", "я є ї йо ю"],
  ["a.ja", "ая"],
  ["ts", "тс"],
]) {
  const mapped = mapIpa(ipa, policy);
  if (mapped.value !== expected || mapped.unsupported !== null) {
    throw new Error("Ukrainian practical adapter mismatch for " + ipa + ": " + JSON.stringify(mapped));
  }
}
if (!methodologyHtml.includes("правопис 2026 §122")) throw new Error("Ukrainian 2026 normative caveat for /ɡ/ → ґ is missing");
if (fixtures["ខ្មែរ"].ua !== "к\u0027мае") throw new Error("lexical /kʰmae/ fixture contradicts canonical /kʰ/ policy");
if (!js.includes("fixture.ua") || !js.includes("mapping_check")) throw new Error("lexical practical-form handling missing");
if (!js.includes("rendered.map") || !js.includes("renderUnknownUnit")) throw new Error("per-unit rendering is missing");
if (!js.includes("Невизначеність IPA збережено.")) throw new Error("canonical IPA uncertainty must remain explicit when provisional candidates are shown");
if (!js.includes("data/khmer/provisional-ipa-candidates.json")) throw new Error("archived external IPA candidate dataset is not wired into the browser core");
if (!js.includes("УВАГА: лексична українська форма не збігається")) throw new Error("lexical override contradiction guard missing");
if (!js.includes('mapped.value ?? "⟦НЕВСТАНОВЛЕНО⟧"')) throw new Error("canonical mapping fallback missing");
const forbiddenTerms = ["\u043a\u0445\u043c\u0435\u0440", "\u041a\u0445\u043c\u0435\u0440"];
for (const term of forbiddenTerms) {
  if (html.includes(term) || methodologyHtml.includes(term) || js.includes(term)) throw new Error("obsolete Ukrainian language-name term remains: " + term);
}

if (Object.keys(adversarial).length < 8) throw new Error("adversarial corpus unexpectedly incomplete");
if (methodologyHtml.includes("<td>/c, cʰ/</td><td>ч</td>") || methodologyHtml.includes("<td>/h/</td><td>х</td>")) {
  throw new Error("system page contains stale transcription policy");
}
console.log("web-engine structural tests: PASS");


const sourceGuard = fs.readFileSync("src/main.js", "utf8") + "\n" + fs.readFileSync("src/khmer-engine-core.js", "utf8");
if (/const\s+shifter\s*=\s*shifters\[0\]/u.test(sourceGuard)) throw new Error("register-shifter resolver uses an undefined shifters variable");
if (!sourceGuard.includes("const shifter = structural[positions[0]]")) throw new Error("register-shifter resolver is not reading the structurally detected shifter");
if (!sourceGuard.includes('partial_candidate_kind: clusterCandidate ? "ONSET_CLUSTER_ONLY" : "ONSET_ONLY"')) throw new Error("provisional Khmer onset fallback is missing");
if (!sourceGuard.includes('provisional_ipa: onsetIpa')) throw new Error("provisional Khmer IPA preview is missing");
if (!sourceGuard.includes('const provisionalUkrainian = adaptPhoneticResult(typedPreview) ?? "???"')) throw new Error("provisional Khmer Ukrainian preview must use the typed IPA adapter and retain the uncertainty marker");
if (!sourceGuard.includes('unit.partial_candidate_kind === "ONSET_ONLY"')) throw new Error("Khmer provisional preview is not shown separately from canonical output");
if (!sourceGuard.includes("PROVISIONAL")) throw new Error("Khmer aggregate status must preserve provisional confidence");
if (!sourceGuard.includes("Khmer combining structure cannot begin a standalone orthographic unit.")) throw new Error("malformed leading Khmer combining marks are not rejected");
if (sourceGuard.includes("if (!raw || !isKhmerConsonant(raw[0])) return { status: \"NOT_ESTABLISHED\", raw };")) throw new Error("malformed-leading-unit guard is too permissive");
console.log("adversarial source guards: PASS");

if (!sourceGuard.includes("FIXTURE_TRIE") || !sourceGuard.includes("isMultiClusterFixture(node.value)")) throw new Error("verified multi-cluster lexical spans are not prioritized through deterministic trie matching");
if (!sourceGuard.includes("isKhmerConsonant(chars[cursor + 1])")) throw new Error("concatenated Khmer fixture boundary guard missing");
if (!sourceGuard.includes("units.push(fixtureKey)")) throw new Error("fixture span is not preserved as a unit");
console.log("lexical-span tokenization guards: PASS");

if (!adapterSource.includes('if (/\\s/u.test(rest[0]))')) throw new Error("IPA mapper drops word boundaries");
if (!adapterSource.includes('value += rest[0]')) throw new Error("IPA mapper does not preserve whitespace");
if (fixtures["ភាសាខ្មែរ"].ua !== "п\u0027ієса к\u0027мае") throw new Error("phrase fixture must use canonical aspirated policy");
console.log("IPA boundary and phrase guards: PASS");


if (!sourceGuard.includes("const invalidCount = items.filter")) throw new Error("aggregate invalid-count guard missing");
if (!sourceGuard.includes("if (invalidCount > 0 && invalidCount === items.length) return \"INVALID_OR_UNSUPPORTED\";")) throw new Error("mixed-input invalid isolation guard missing");
for (const key of ["ក","គ","កូ","គូ","កេ","គេ","កែ","គែ","កើ","គើ","កៅ","គៅ"]) {
  if (!fixtures[key]) throw new Error("representative series fixture missing: " + key);
}
for (const key of ["ប៉", "ប៊", "ប៉ី", "ខ្ញុំ", "សង្គ្រាម", "ហើយ"]) {
  if (!fixtures[key] || fixtures[key].status !== "PROPOSED") throw new Error("BA shifter fixture missing: " + key);
}
if (fixtures["ប៉"].ipa !== "/paː/" || fixtures["ប៉"].ua !== "па") throw new Error("ប៉ fixture must resolve to /paː/ → па");
if (fixtures["ប៊"].ipa !== "/ɓɔː/" || fixtures["ប៊"].ua !== "бо") throw new Error("ប៊ fixture must resolve to /ɓɔː/ → бо");
if (fixtures["ប៉ី"].ipa !== "/pei/" || fixtures["ប៉ី"].ua !== "пей") throw new Error("ប៉ី fixture must resolve to /pei/ → пей");
if (fixtures["ខ្ញុំ"].ipa !== "/kɲom/" || fixtures["ខ្ញុំ"].ua !== "кньом") throw new Error("ខ្ញុំ fixture must resolve to cited standard IPA /kɲom/ → кньом");
if (fixtures["សង្គ្រាម"].ipa !== "/sɔŋkrɛəm/" || fixtures["សង្គ្រាម"].ua !== "сонгкреам") throw new Error("សង្គ្រាម fixture must resolve to /sɔŋkrɛəm/ → сонгкреам");
if (fixtures["ហើយ"].ipa !== "/haəi/" || fixtures["ហើយ"].ua !== "гаеі") throw new Error("ហើយ fixture must resolve to /haəi/ → гаеі");
if (sourceGuard.includes("const SHIFTER_ELIGIBILITY") === false) throw new Error("Khmer shifter eligibility guard missing");
if (!sourceGuard.includes("SHIFTER_ELIGIBILITY[shifter]")) throw new Error("Khmer shifter eligibility is not enforced");
if (!sourceGuard.includes('const PROFILES = new Set(["khmer-pph-careful-citation-v1"])')) throw new Error("web adapter must expose exactly the selected pronunciation profile");
if (!sourceGuard.includes("function renderIpaProfile")) throw new Error("web pronunciation-profile validation boundary is missing");
if (sourceGuard.includes("phnom_penh_colloquial") || sourceGuard.includes("established_form") || sourceGuard.includes("careful_standard")) throw new Error("unselected pronunciation profiles remain in the web runtime");
if (sourceGuard.includes("return ipa.replace(")) throw new Error("colloquial /r/-loss must not be synthesized by a deterministic IPA rewrite");
if (!html.includes('<select id="profile" aria-label="Профіль вимови"><option value="khmer-pph-careful-citation-v1" selected>')) throw new Error("the single selected Khmer profile is not the UI default");
if (!html.includes('role="status" aria-live="polite"')) throw new Error("result status is not announced to assistive technology");
if (!js.includes('const copyText = "value" in element ? element.value : element.textContent;')) throw new Error("copy control must copy textarea.value for source input and textContent for rendered output");
if (html.includes("source-card") || html.includes("source-result")) throw new Error("original Khmer input must not be duplicated as an output card");
for (const label of ["Копіювати кмерський текст","Копіювати IPA","Копіювати українську практичну форму"]) {
  if (!html.includes(`aria-label="${label}"`)) throw new Error("copy control lacks accessible label: " + label);
}
for (const key of ["ɓ", "ʋ"]) {
  if (js.includes('"onset_ipa":"' + key + '~')) throw new Error("canonical initial onset remains ambiguous: " + key);
}
if (!js.includes("function deriveDeterministicIpa")) throw new Error("deterministic inherent-vowel derivation missing");
if (!js.includes('status: "PROPOSED"') || !js.includes('const inherent = analysis.register === "first" ? "ɑː" : "ɔː"')) {
  throw new Error("deterministic consonant-unit rendering is incomplete");
}
if (!js.includes('mapping_check: { policy_render: mapped.value, lexical_render: null, agrees: true }')) {
  throw new Error("derived units do not expose policy mapping verification");
}
console.log("mixed-input status and series coverage guards: PASS");
console.log("deterministic consonant-unit guards: PASS");


const coverageHtml = fs.readFileSync("methodology.html", "utf8");
const coverageAdapter = fs.readFileSync("src/coverage.js", "utf8");
const coverageReport = JSON.parse(fs.readFileSync("reports/khmer-coverage-audit.json", "utf8"));
if (!coverageHtml.includes('id="coverage-audit"') || !coverageHtml.includes('src="./src/coverage.js"')) {
  throw new Error("research page does not mount the evidence coverage dashboard");
}
for (const id of ["coverage-summary", "coverage-rows", "coverage-conflicts", "coverage-table"]) {
  if (!coverageHtml.includes(`id="${id}"`)) throw new Error("coverage dashboard mount is missing: " + id);
}
for (const token of ["dependent_vowel_by_series", "source_attested_not_gold_cells", "NOT_ESTABLISHED", "textContent"]) {
  if (!coverageAdapter.includes(token)) throw new Error("coverage dashboard adapter is missing safe evidence rendering: " + token);
}
const coverageCells = Object.values(coverageReport.dependent_vowel_by_series);
if (coverageCells.length !== coverageReport.orthographic_inventory.expected_dependent_vowel_x_series_cells) {
  throw new Error("coverage report matrix size disagrees with orthographic inventory");
}
if (coverageCells.some((cell) => !["SOURCE_ATTESTED_NOT_GOLD", "CONFLICTING_SOURCE_ANALYSES", "NOT_ESTABLISHED"].includes(cell.status))) {
  throw new Error("coverage report contains an unsupported status");
}
if (!coverageHtml.includes("./reports/khmer-coverage-audit.json")) {
  throw new Error("full machine-readable coverage report is not linked from the site");
}
const orthographicFallback = convert("ឥ", "khmer-pph-careful-citation-v1");
if (orthographicFallback.ipa !== "⟦NOT_ESTABLISHED⟧"
    || !orthographicFallback.units[0]?.fallback_ukrainian
    || orthographicFallback.canonical_ua !== "???") {
  throw new Error("orthographic fallback must not be promoted into canonical IPA-derived Ukrainian output");
}
if (orthographicFallback.ua !== "???"
    || orthographicFallback.status !== "NOT_ESTABLISHED"
    || orthographicFallback.display_status !== "NOT_ESTABLISHED"
    || orthographicFallback.ukrainian_output_kind !== "CANONICAL_IPA_DERIVED_OR_UNRESOLVED"
    || orthographicFallback.phonetic_result.units[0]?.ukrainian_kind !== "UNRESOLVED") {
  throw new Error("orthographic romanization must remain outside the primary IPA-derived Ukrainian result");
}
if (orthographicFallback.complete || orthographicFallback.partial
    || orthographicFallback.phonetic_result.complete || orthographicFallback.phonetic_result.partial) {
  throw new Error("an orthographic-only fallback must not be counted as partial phonetic coverage");
}
console.log("orthographic fallback isolation from IPA-derived output: PASS");

console.log("evidence coverage dashboard integration: PASS");

for (const x of ['<nav class="site-nav" aria-label="Основна навігація">','href="./index.html" aria-current="page"','href="./methodology.html"']) {
  if (!html.includes(x)) throw new Error("primary navigation is missing " + x);
}


if (!js.includes("function confidenceTier(item)") || !js.includes("доказовий рівень") || !js.includes("unit.confidence_tier")) throw new Error("evidence confidence tiers are not surfaced in the browser");
if (!js.includes("Кандидатні межі слів") || !js.includes("candidate_runs") || !js.includes("вартість моделі")) throw new Error("ranked word-boundary alternatives are not surfaced in the research drawer");

// Shared expected boundaries are consumed by both Python and browser tests.
for (const item of wordSegmentationParity.cases) {
  const actual = tokenize(item.input);
  if (JSON.stringify(actual) !== JSON.stringify(item.units)) {
    throw new Error("browser/Python tokenizer parity mismatch for " + JSON.stringify(item.input)
      + ": expected " + JSON.stringify(item.units) + ", got " + JSON.stringify(actual));
  }
}

const longKhmerRun = "ម".repeat(4096);
const longRunUnits = tokenize(longKhmerRun);
const longRunWords = longRunUnits.filter((unit) => unit !== " ");
if (longRunWords.length !== 4096 || longRunWords.join("") !== longKhmerRun) {
  throw new Error("browser tokenizer must preserve long Khmer runs across provisional word boundaries");
}
const sentenceSegments = segmentKhmerWordsDetailed("ខ្ញុំស្រឡាញ់ប្រទេសកម្ពុជា");
if (sentenceSegments.map((item) => item.text).join("|") !== "ខ្ញុំ|ស្រឡាញ់|ប្រទេស|កម្ពុជា"
    || sentenceSegments.some((item) => !item.known)) {
  throw new Error("Khmer sentence must be segmented into the expected known dictionary words");
}
const sentenceResult = convert("ខ្ញុំស្រឡាញ់ប្រទេសកម្ពុជា", "khmer-pph-careful-citation-v1");
if (sentenceResult.word_segmentation?.known_words !== 4
    || sentenceResult.word_segmentation?.oov_runs !== 0
    || !sentenceResult.note.includes("точність не виміряна")) {
  throw new Error("browser result must expose provisional word-segmentation provenance and limits");
}

const candidatePaths = segmentKhmerWordsCandidates("កម", 3);
if (!candidatePaths.length || candidatePaths.length > 3
    || candidatePaths.some((item, index) => index > 0 && item.cost < candidatePaths[index - 1].cost)
    || candidatePaths.some((item) => item.segments.map((segment) => segment.text).join("") !== "កម")) {
  throw new Error("ranked segmentation candidates must be ordered and lossless");
}
const candidateResult = convert("កម", "khmer-pph-careful-citation-v1");
if (candidateResult.word_segmentation.candidate_runs[0]?.chunks[0]?.method !== "DICTIONARY_VITERBI_NBEST"
    || candidateResult.word_segmentation.candidate_runs[0].chunks[0].candidates[0].segments.map((item) => item.text).join("")
      !== "កម"
    || !candidateResult.word_segmentation.score_note.includes("not probabilities")) {
  throw new Error("browser result must expose non-probabilistic n-best segmentation diagnostics");
}
const longCandidateRun = "ម".repeat(129);
if (segmentKhmerWordsCandidates(longCandidateRun, 3).length !== 0
    || describeWordSegmentation([], new Set(), longCandidateRun).candidate_runs[0]?.chunks[0]?.method
      !== "DIAGNOSTICS_SKIPPED_LENGTH_LIMIT") {
  throw new Error("n-best diagnostics must be bounded without changing long-run tokenization");
}
const chaktomukCandidates = convert("ក្រុងចតុម្មុខ", "khmer-pph-careful-citation-v1")
  .word_segmentation.candidate_runs[0]?.chunks ?? [];
if (!chaktomukCandidates.some((item) => item.source === "ចតុម្មុខ" && item.method === "LEXICAL_FIXTURE_PROTECTED")) {
  throw new Error("candidate diagnostics must preserve the protected Chaktomuk lexical span");
}

const unicode18SubscriptVowel = convert("ផ្ឯម", "khmer-pph-careful-citation-v1");
if (unicode18SubscriptVowel.units.length !== 1
    || unicode18SubscriptVowel.units[0].status !== "EVIDENCE_LIMITED"
    || unicode18SubscriptVowel.units[0].partial_candidate_kind !== "ONSET_ONLY"
    || unicode18SubscriptVowel.units[0].provisional_ipa !== "pʰ"
    || unicode18SubscriptVowel.ipa !== "/pʰ/???") {
  throw new Error("subscript independent-vowel sequence must expose only its onset and retain evidence-limited structural status without an inherent-vowel IPA guess");
}


// Regression: source-located lexical spans should keep the reported assembly
// phrase on the direct IPA → Ukrainian route instead of collapsing to onset
// hints or an orthographic romanization fallback.
const nationalAssembly = convert("សភាតំណាងប្រជាជនកម្ពុជា", "khmer-pph-careful-citation-v1");
if (nationalAssembly.ipa !== "/saʔ.pʰiə tɑm.naːŋ/ /prɑː.ciə.cŭən/ /kam.pu.ciə/") {
  throw new Error("national-assembly phrase must retain source-located IPA spans: " + nationalAssembly.ipa);
}
if (nationalAssembly.ua !== "сап'іє тамнанг пратьієтьуен кампутьіє") {
  throw new Error("national-assembly phrase must pass all IPA spans through the Ukrainian adapter: " + nationalAssembly.ua);
}
if (nationalAssembly.status !== "PROPOSED" || nationalAssembly.confidence_tier !== "B") {
  throw new Error("national-assembly phrase must expose its source-traceable provisional evidence tier");
}
if (nationalAssembly.ukrainian_output_kind !== "CANONICAL_IPA_DERIVED_OR_UNRESOLVED") {
  throw new Error("national-assembly phrase must not be rendered through orthographic romanization fallback");
}

{
  const expected=["សូន្យ","មួយ","ពីរ","បី","បួន","ប្រាំ","ប្រាំមួយ","ប្រាំពីរ","ប្រាំបី","ប្រាំបួន"];
  if (JSON.stringify([...Array(10)].map((_,i)=>spelloutKhmerCardinal(String(i)))) !== JSON.stringify(expected)) {
    throw new Error("Khmer browser numeric spellout must cover all ten ASCII digits");
  }
  if (JSON.stringify([...Array(10)].map((_,i)=>spelloutKhmerCardinal(String.fromCodePoint(0x17E0+i)))) !== JSON.stringify(expected)) {
    throw new Error("Khmer browser numeric spellout must cover all ten Khmer digit graphemes");
  }
  if (spelloutKhmerCardinal("២០២៦") !== "ពីរ\u200bពាន់\u200bម្ភៃ\u200bប្រាំមួយ") {
    throw new Error("Khmer browser number spellout must follow the pinned CLDR place-value rules");
  }
  const source="ខ្មែរ 123";
  const expanded=expandKhmerNumericTokens(source);
  if (expanded.text !== "ខ្មែរ មួយ\u200bរយ\u200bម្ភៃ\u200bបី") {
    throw new Error("Khmer browser mixed-text expansion must match the CLDR spellout");
  }
  const start=source.indexOf("123");
  if (expanded.tokens[0]?.start !== start || expanded.tokens[0]?.end !== start+3 || expanded.tokens[0]?.offset_unit !== "utf16_code_unit") {
    throw new Error("Khmer browser numeric token must preserve exact UTF-16 source offsets");
  }
  if (expandKhmerNumericTokens("២០២៦-១២-១៥").text !== "២០២៦-១២-១៥") {
    throw new Error("Khmer date-like numeric strings must not be guessed as cardinals");
  }
}


{
  const cases={
    "10":"ដប់", "11":"ដប់\u200bមួយ", "20":"ម្ភៃ", "21":"ម្ភៃ\u200bមួយ",
    "30":"សាមសិប", "99":"កៅសិប\u200bប្រាំបួន", "100":"មួយ\u200bរយ",
    "101":"មួយ\u200bរយ\u200bមួយ", "1000":"មួយ\u200bពាន់",
    "1001":"មួយ\u200bពាន់\u200bមួយ", "10000":"មួយ\u200bម៉ឺន",
    "100000":"មួយ\u200bសែន", "1000000":"មួយ\u200bលាន",
    "10000000000":"មួយ\u200bពាន់\u200bកោដិ"
  };
  for (const [source,expected] of Object.entries(cases)) {
    if (spelloutKhmerCardinal(source) !== expected) throw new Error("Khmer CLDR boundary mismatch: " + source);
  }
}


for (const entry of coengOnsetRegistry.entries) {
  const source = entry.base + "្" + entry.subscript;
  const result = convert(source, "khmer-pph-careful-citation-v1", { outputLevel: "strict" });
  const unit = result.units[0];
  if (unit?.source !== source
      || unit.partial_candidate_kind !== "ONSET_CLUSTER_ONLY"
      || unit.provisional_ipa !== entry.onset_ipa
      || unit.candidate_id !== entry.entry_id
      || unit.source_locator !== entry.source_locator
      || unit.typed_ipa?.status !== "PROVISIONAL"
      || !unit.rule_trace.includes("PARTIAL_COENG_ONSET_IPA_ONLY")) {
    throw new Error("COENG onset preview must remain exact, source-linked and partial: " + entry.entry_id);
  }
}
const unregisteredCoengPair = convert("ក្ឋ", "khmer-pph-careful-citation-v1", { outputLevel: "strict" });
if (unregisteredCoengPair.units[0]?.partial_candidate_kind !== "ONSET_ONLY"
    || unregisteredCoengPair.units[0]?.provisional_ipa !== "k"
    || unregisteredCoengPair.units[0]?.candidate_id) {
  throw new Error("unregistered COENG pairs must not inherit a cluster pronunciation candidate");
}


// Romanization mode has exactly one Ukrainian route: BGN/PCGN-derived
// orthographic rendering. A partial IPA onset must never become a competing
// Ukrainian answer or appear beside the same romanization result.
if (js.includes('buildRomanizationIpaCandidate')) {
  throw new Error("romanization mode must not build a second IPA-mediated Ukrainian candidate");
}
if (!js.includes('? romanizationUaOutput')) {
  throw new Error("romanization mode must use the single direct BGN/PCGN Ukrainian rendering");
}
if (!js.includes('uaResultTitle.textContent = "Українська з романізації"')) {
  throw new Error("romanization mode must have one stable Ukrainian result title");
}
if (!js.includes('let activeMode = "romanization"') || !js.includes('setOutputMode("romanization")')) {
  throw new Error("romanization must be the default Ukrainian output mode");
}
if (!js.includes('$("ua-orthographic-panel").hidden = true')
    || !js.includes('$("ua-romanization-panel").hidden = true')) {
  throw new Error("duplicate Ukrainian output panels must remain hidden in every mode");
}
console.log("single default Ukrainian output and isolated IPA mode: PASS");


const canonicalMethodology = fs.readFileSync("methodology.html", "utf8");
const legacySystem = fs.readFileSync("system.html", "utf8");
const requiredSections = ["1. Вступ і призначення системи","2. Фонетичний принцип і IPA","3. Таблиці основних відповідників","4. Позиційні правила","5. Особливі фонетичні явища","6. Правила практичного написання","7. Повна таблиця транскрипції","8. Рушії та українські адаптери"];
for (const heading of requiredSections) if (!canonicalMethodology.includes(heading)) throw new Error("canonical methodology is missing template section: " + heading);
if (!canonicalMethodology.includes('id="coverage-audit"') || !canonicalMethodology.includes('src="./src/coverage.js"')) throw new Error("canonical methodology must retain the evidence coverage audit");
if (!legacySystem.includes("url=./methodology.html") || legacySystem.includes("Детермінований правиловий рушій")) throw new Error("system.html must be a redirect, not a second documentation page");
if (canonicalMethodology.includes('<a href="./system.html">')) throw new Error("canonical methodology must not link back to the legacy system page");
console.log("single canonical methodology page and eight-section template: PASS");
