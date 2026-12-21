import { test, expect } from "@playwright/test";

test.beforeEach(async ({ page }, testInfo) => {
  if ([
    "research tools are collapsed by default and can be opened on demand",
    "IPA and Latin romanization remain visible outside the collapsed analysis drawer",
    "primary method switch is visible beside the main result without opening research details",
    "default output presents one romanization-derived Ukrainian result",
    "capture desktop and mobile visual review screenshots for all public pages"
  ].includes(testInfo.title)) return;
  await page.addInitScript(() => {
    document.addEventListener("DOMContentLoaded", () => {
      const drawer = document.querySelector("#research-details");
      if (drawer) drawer.open = true;
      const settings = document.querySelector(".input-research-options");
      if (settings) settings.open = true;
      document.getElementById("mode-phonetic")?.click();
    });
  });
});



test("Latin BGN/PCGN input renders a provisional Ukrainian form in the primary result", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("Kampucheapcheathiptey");
  await page.locator("#mode-romanization").click();
  await expect(page.locator("#ua-result-title")).toHaveText("Українська з романізації");
  await expect(page.locator("#ua-result")).toHaveText("Кампучеапчеат'іптей");
  await expect(page.locator("#status")).toContainText("РОМАНІЗАЦІЯ");
  await expect(page.locator("#ua-result")).not.toContainText("???");
  await expect(page.locator("#ipa-result")).toContainText("IPA не застосовується");
});

test("default output presents one romanization-derived Ukrainian result", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("ភាសាខ្មែរ");
  await expect(page.locator("#ua-result-title")).toHaveText("Українська з романізації");
  await expect(page.locator("#ua-romanization-result")).toHaveText("П'еасак'мер");
  await expect(page.locator("#ua-result")).toHaveText("П'еасак'мер");
  await expect(page.locator("#ua-orthographic-panel")).toBeHidden();
  await expect(page.locator("#ua-romanization-panel")).toBeHidden();
  await expect(page.locator("#ipa-result")).not.toBeEmpty();
});

test("primary method switch is visible beside the main result without opening research details", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("Kâmpŭchéa");
  const drawer = page.locator("#research-details");
  await expect(drawer).not.toHaveAttribute("open", "");
  const group = page.getByRole("group", { name: "Метод українського запису" });
  await expect(group).toBeVisible();
  await expect(group.getByRole("button", { name: "За IPA" })).toBeVisible();
  await expect(group.getByRole("button", { name: "З романізації" })).toBeVisible();
  await expect(page.locator("#ua-result-title")).toHaveText("Українська з романізації");
  await expect(page.locator("#ua-result")).toHaveText(await page.locator("#ua-romanization-result").textContent());
  await group.getByRole("button", { name: "За IPA" }).click();
  await expect(page.locator("#ua-result-title")).toHaveText("Українська за вимовою (IPA)");
  await group.getByRole("button", { name: "З романізації" }).click();
  await expect(page.locator("#ua-result-title")).toHaveText("Українська з романізації");
});

test("phonetic mode never substitutes an orthographic romanization fallback for unresolved IPA", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("ស៊៉ា");
  await expect(page.locator("#ipa-result")).toHaveText("/s/???");
  await expect(page.locator("#ua-result")).toHaveText("с???");
  await expect(page.locator("#status")).toContainText("ЧАСТКОВА IPA-ПІДКАЗКА");
  await expect(page.locator("#ua-orthographic-panel")).toBeHidden();
  await expect(page.locator("#ua-orthographic-result")).not.toBeEmpty();
  await expect(page.locator("#ua-orthographic-status")).toContainText("не вимова");
  await expect(page.locator("#unit-details")).toContainText("Попередня IPA-підказка: /s/ → с???");
  await expect(page.locator("#status")).not.toContainText("EXTERNAL IPA CANDIDATE");
});

test("unresolved independent vowel keeps orthographic fallback out of the phonetic result", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("ឥ");
  await expect(page.locator("#ipa-result")).toHaveText("⟦NOT_ESTABLISHED⟧");
  await expect(page.locator("#ua-result")).toHaveText("???");
  await expect(page.locator("#ua-orthographic-result")).not.toBeEmpty();
  await expect(page.locator("#ua-orthographic-status")).toContainText("не вимова");
  await expect(page.locator("#unit-details")).toContainText("IPA: ⟦NOT_ESTABLISHED⟧");
});

test("research tools are collapsed by default and can be opened on demand", async ({ page }) => {
  await page.goto("/");
  const drawer = page.locator("#research-details");
  await page.locator("#source").fill("ក");
  await expect(page.locator("#results")).toBeVisible();
  await expect(drawer).not.toHaveAttribute("open");
  await expect(page.locator(" #ua-result")).toBeVisible();
  await drawer.locator("summary").click();
  await expect(drawer).toHaveJSProperty("open", true);
});

async function contrastRatio(page, foregroundSelector, backgroundSelector) {
  return page.evaluate(({ foregroundSelector, backgroundSelector }) => {
    const foreground = document.querySelector(foregroundSelector);
    const background = document.querySelector(backgroundSelector);
    if (!foreground || !background) return null;
    const parse = value => value.match(/[\d.]+/g).slice(0, 3).map(Number);
    const luminance = value => {
      const [r, g, b] = parse(value).map(channel => {
        const normalized = channel / 255;
        return normalized <= 0.04045 ? normalized / 12.92 : ((normalized + 0.055) / 1.055) ** 2.4;
      });
      return 0.2126 * r + 0.7152 * g + 0.0722 * b;
    };
    const fg = luminance(getComputedStyle(foreground).color);
    const bg = luminance(getComputedStyle(background).backgroundColor);
    return (Math.max(fg, bg) + 0.05) / (Math.min(fg, bg) + 0.05);
  }, { foregroundSelector, backgroundSelector });
}

test("decorative page gradients retain an opaque paper background for contrast checks", async ({ page }) => {
  await page.goto("/");
  const background = await page.locator("body").evaluate(element => {
    const style = getComputedStyle(element);
    return { color: style.backgroundColor, image: style.backgroundImage };
  });
  expect(background.color.startsWith("rgb(")).toBe(true);
  expect(background.image).not.toBe("none");
});

test("key service-page text styles meet WCAG AA normal-text contrast", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("ក");
  await page.keyboard.press("Tab");
  const pairs = [
    [".eyebrow", "body"],
    [".hint", "textarea"],
    [".num", ".workspace"],
    [".meta > span", ".result-card"],
    [".button.primary", ".button.primary"],
    [".skip-link", ".skip-link"]
  ];
  for (const [foreground, background] of pairs) {
    const ratio = await contrastRatio(page, foreground, background);
    expect(ratio, `${foreground} against ${background}`).not.toBeNull();
    expect(ratio, `${foreground} against ${background}: ${ratio}`).toBeGreaterThanOrEqual(4.5);
  }
});

test("key methodology-page text styles meet WCAG AA normal-text contrast", async ({ page }) => {
  await page.goto("/methodology.html");
  await page.keyboard.press("Tab");
  const pairs = [
    [".methodology-body p", ".methodology-body"],
    [".methodology-body li", ".methodology-body"],
    [".skip-link", ".skip-link"]
  ];
  for (const [foreground, background] of pairs) {
    const ratio = await contrastRatio(page, foreground, background);
    expect(ratio, `${foreground} against ${background}`).not.toBeNull();
    expect(ratio, `${foreground} against ${background}: ${ratio}`).toBeGreaterThanOrEqual(4.5);
  }
});


test("skip links stay outside the viewport until keyboard focus", async ({ page }) => {
  for (const path of ["/", "/methodology.html", "/methodology.html"]) {
    await page.goto(path);
    const skipLink = page.getByRole("link", { name: "Перейти до основного вмісту" });
    await expect(skipLink).not.toBeFocused();
    const hiddenBounds = await skipLink.evaluate(element => {
      const rect = element.getBoundingClientRect();
      return { top: rect.top, bottom: rect.bottom };
    });
    expect(hiddenBounds.bottom, `${path} skip link should not occupy the initial viewport`).toBeLessThan(0);

    await page.keyboard.press("Tab");
    await expect(skipLink).toBeFocused();
    await expect(skipLink).toBeVisible();
    const focusedTop = await skipLink.evaluate(element => element.getBoundingClientRect().top);
    expect(focusedTop, `${path} skip link should enter the viewport on focus`).toBeGreaterThanOrEqual(0);
  }
});

test("service page exposes a keyboard skip link to the main content", async ({ page }) => {
  await page.goto("/");
  const skipLink = page.getByRole("link", { name: "Перейти до основного вмісту" });
  await page.keyboard.press("Tab");
  await expect(skipLink).toBeFocused();
  await expect(skipLink).toBeVisible();
  await page.keyboard.press("Enter");
  await expect(page).toHaveURL(/#main-content$/);
  await expect(page.locator("#main-content")).toBeFocused();
});

test("legacy system URL redirects to the canonical methodology page", async ({ page }) => {
  await page.goto("/system.html");
  await expect(page).toHaveURL(/\\/methodology\\.html$/);
  await expect(page.getByRole("heading", { level: 1 })).toContainText("Кмерська вимова");
});

test("Khmer source-located inherent-vowel output is tier B without a DOM exception", async ({ page }) => {
  const pageErrors = [];
  page.on("pageerror", error => pageErrors.push(error.message));
  await page.goto("/");
  await page.locator("#source").fill("ក");
  await expect(page.locator("#results")).toBeVisible();
  await expect(page.locator("#ipa-result")).toHaveText("/kɑː/");
  await expect(page.locator("#ua-result")).toHaveText("ка");
  await expect(page.locator("#status")).toHaveText("PROPOSED · доказовий рівень B");
  await expect(page.locator(".unit-status")).toContainText("рівень B");
  await expect(page.locator(".unit-source-locator")).toContainText("R12A");
  expect(pageErrors).toEqual([]);
});

test("compositional Khmer phrase without a phrase-level locator remains tier C", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("ភាសាខ្មែរ");
  await expect(page.locator("#results")).toBeVisible();
  await expect(page.locator("#status")).toHaveText("PROPOSED · доказовий рівень C");
});


test("Wiktionary lexical fixtures expose exact source locators at tier B", async ({ page }) => {
  for (const source of ["ខ្មែរ", "ភាសា", "ភ្នំពេញ", "កម្ពុជា", "ខ្ញុំ", "ជាខ្មែរ", "ល្ងាច", "អក្សរខ្មែរ", "នគរខ្មែរ", "អក្សរមូល"]) {
    await page.goto("/");
    await page.locator("#source").fill(source);
    await expect(page.locator("#status")).toHaveText("PROPOSED · доказовий рівень B");
    await expect(page.locator(".unit-source-locator")).toContainText("Wiktionary");
  }
});

test("directly source-attested Khmer phrase is tier B and differs from composition-only phrase", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("ជាខ្មែរ");
  await expect(page.locator("#ipa-result")).toHaveText("/ciə ˈkʰmae/");
  await expect(page.locator("#ua-result")).toHaveText("тьіє к'мае");
  await expect(page.locator("#status")).toHaveText("PROPOSED · доказовий рівень B");
  await expect(page.locator(".unit-source-locator")).toContainText("Wiktionary");
  await expect(page.locator(".unit-source-locator")).toContainText("oldid=68806374");
});

test("IPA and Latin romanization remain visible outside the collapsed analysis drawer", async ({ page }) => {
  await page.goto("/");
  await page.getByRole("textbox").fill("សុខា");
  await expect(page.locator("#ipa-result")).toBeVisible();
  await expect(page.locator("#romanization-result")).toBeVisible();
  await expect(page.locator("#research-details")).not.toHaveAttribute("open", "");
  await expect(page.locator("#unit-details")).toBeHidden();
});

test("source-attested Khmer cluster word retains every IPA segment through the adapter", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("ល្ងាច");
  await expect(page.locator("#ipa-result")).toHaveText("/lŋiəc/");
  await expect(page.locator("#ua-result")).toHaveText("лнгієть");
  await expect(page.locator("#status")).toHaveText("PROPOSED · доказовий рівень B");
  await expect(page.locator(".unit-source-locator")).toContainText("oldid=68625783");
});

test("long-vowel lexical IPA is preserved while the Ukrainian adapter omits quantity", async ({ page }) => {
  const cases = [
    ["អក្សរខ្មែរ", "/ʔak.ˈsɑː kʰmae/", "акса к'мае", "87132823"],
    ["នគរខ្មែរ", "/nɔ.ˈkɔː kʰmae/", "ноко к'мае", "84887163"],
    ["អក្សរមូល", "/ʔak.ˈsɑː muːl/", "акса мул", "63698235"],
  ];
  for (const [source, ipa, ukrainian, oldid] of cases) {
    await page.goto("/");
    await page.locator("#source").fill(source);
    await expect(page.locator("#ipa-result")).toHaveText(ipa);
    await expect(page.locator("#ua-result")).toHaveText(ukrainian);
    await expect(page.locator("#status")).toHaveText("PROPOSED · доказовий рівень B");
    await expect(page.locator(".unit-source-locator")).toContainText("oldid=" + oldid);
  }
});

test("Krong Chaktomuk proper name renders the source-backed IPA proposal", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("ក្រុងចតុម្មុខ");
  await expect(page.locator("#ipa-result")).toHaveText("/kroŋ/ /caʔ.tom.muk/");
  await expect(page.locator("#ua-result")).toHaveText("кронг тьатоммук");
  await expect(page.locator("#status")).toHaveText("PROPOSED · доказовий рівень B");
  await expect(page.locator(".unit-source-locator").nth(1)).toContainText("caʔ.tom.muk");
});

test("unsupported grapheme is marked locally", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("កx");
  await expect(page.locator("#results")).toBeVisible();
  await expect(page.locator("#status")).toHaveText("EVIDENCE LIMITED · доказовий рівень D");
  await expect(page.locator("#ipa-result")).toHaveText("/kɑː/⟦INVALID_OR_UNSUPPORTED⟧");
  await expect(page.locator("#ua-result")).toHaveText("ка???");
});

test("mixed scripts and Khmer numerals preserve neighboring output and source order", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("កLlenguatgeគ៦១១");
  await expect(page.locator("#results")).toBeVisible();
  await expect(page.locator("#status")).toHaveText("EVIDENCE LIMITED · доказовий рівень D");
  await expect(page.locator("#ipa-result")).toHaveText("/kɑː/⟦INVALID_OR_UNSUPPORTED⟧/kɔː/៦១១");
  await expect(page.locator("#ua-result")).toHaveText("како???៦១១");
});

test("one unsupported unit does not hide neighboring IPA and Ukrainian output", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("ក ☃ គ");
  await expect(page.locator("#results")).toBeVisible();
  await expect(page.locator("#status")).toHaveText("EVIDENCE LIMITED · доказовий рівень D");
  await expect(page.locator("#ipa-result")).toHaveText("/kɑː/ ⟦INVALID_OR_UNSUPPORTED⟧ /kɔː/");
  await expect(page.locator("#ua-result")).toHaveText("ка ??? ко");
});

test("Soft prefers exact Google phonemic lexicon over an onset-only hint", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("ពាក់");
  await expect(page.locator("#ipa-result")).toHaveText("/peak/");
  await expect(page.locator("#ua-result")).toHaveText("пеак");
  await expect(page.locator("#unit-details")).toContainText("Попередній IPA-кандидат: /peak/ → пеак");
  await expect(page.locator("#unit-details")).toContainText("Окрема орфографічна романізація: Пеак");
  await expect(page.locator("#status")).toContainText("PROVISIONAL");
});

test("clear control restores the empty state", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("ក");
  await page.locator("#clear").click();
  await expect(page.locator("#results")).toBeHidden();
  await expect(page.locator("#empty")).toBeVisible();
});

test("romanization mode uses one Ukrainian result from the BGN/PCGN-derived form", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("សុខា");
  await page.locator("#mode-romanization").click();
  await expect(page.locator("#romanization-result")).toHaveText("Sokha");
  await expect(page.locator("#ua-result-title")).toHaveText("Українська з романізації");
  await expect(page.locator("#ua-result")).toHaveText("Сок'а");
  await expect(page.locator("#ua-result")).toHaveText(await page.locator("#ua-romanization-result").textContent());
  await expect(page.locator("#ua-result-description")).toContainText("Єдиний шлях");
  await expect(page.locator("#ua-result-description")).not.toContainText("IPA-кандидат");
  await expect(page.locator("#ua-orthographic-panel")).toBeHidden();
  await expect(page.locator("#ipa-result")).toBeVisible();
});


test("romanization mode keeps one output contract when input switches between Khmer and Latin", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("សុខា");
  await page.locator("#mode-romanization").click();
  await expect(page.locator("#ua-result-title")).toHaveText("Українська з романізації");
  await expect(page.locator("#ua-result")).toHaveText(await page.locator("#ua-romanization-result").textContent());
  await page.locator("#source").fill("Kâmpŭchéa");
  await expect(page.locator("#ua-result-title")).toHaveText("Українська з романізації");
  await expect(page.locator("#ua-result")).toHaveText("Кампучеа");
  await expect(page.locator("#output-method-note")).toContainText("Без вихідних кмерських графем");
  await page.locator("#source").fill("សុខា");
  await expect(page.locator("#ua-result-title")).toHaveText("Українська з романізації");
  await expect(page.locator("#ua-result")).toHaveText(await page.locator("#ua-romanization-result").textContent());
});

test("romanization mode does not create IPA-derived Ukrainian candidates", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("ក");
  await page.locator("#mode-romanization").click();
  await expect(page.locator("#ua-result-title")).toHaveText("Українська з романізації");
  await expect(page.locator("#ua-result-description")).not.toContainText("IPA-кандидат");
  await expect(page.locator("#ua-result")).toHaveText(await page.locator("#ua-romanization-result").textContent());
  await page.locator("#source").fill("កា");
  await expect(page.locator("#ua-result-title")).toHaveText("Українська з романізації");
  await expect(page.locator("#ua-result-description")).not.toContainText("IPA-кандидат");
  await expect(page.locator("#ua-result")).toHaveText(await page.locator("#ua-romanization-result").textContent());
  await expect(page.locator("#ua-orthographic-panel")).toBeHidden();
});

test("pre-romanized BGN/PCGN input maps directly to Ukrainian with diacritics", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("Kâmpŭchéa");
  await page.locator("#mode-romanization").click();
  await expect(page.locator("#romanization-result")).toHaveText("Kâmpŭchéa");
  await expect(page.locator("#ua-romanization-result")).toHaveText("Кампучеа");
  await expect(page.locator("#ua-romanization-status")).toContainText("PROVISIONAL");
  await expect(page.locator("#ua-result")).toHaveText("Кампучеа");
  await expect(page.locator("#romanization-title")).toHaveText("Вхідна романізація · BGN/PCGN 1972");
  await expect(page.locator("#ipa-result")).toBeVisible();
});

test("unknown pre-romanized fragments are bracketed, not guessed", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("Kâmpŭchéa q");
  await page.locator("#mode-romanization").click();
  await expect(page.locator("#ua-romanization-result")).toHaveText("Кампучеа ⟦q⟧");
  await expect(page.locator("#ua-romanization-status")).toContainText("PARTIAL");
});


test("phonetic diagnostics stay hidden while editing direct romanization input", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("Kâmpŭchéa");
  await page.locator("#mode-romanization").click();
  await page.locator("#source").fill("Kâmpŭchéa q");
  await expect(page.locator("#ua-romanization-result")).toHaveText("Кампучеа ⟦q⟧");
  await expect(page.locator("#issue")).toBeHidden();
  await expect(page.locator("#unit-details")).toBeHidden();
});


test("mixed Khmer letters in direct romanization mode are bracketed as unsupported", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("Kâmpŭchéa ខ្មែរ");
  await page.locator("#mode-romanization").click();
  await expect(page.locator("#ua-romanization-result")).toHaveText("Кампучеа ⟦ខ⟧⟦្⟧⟦ម⟧⟦ែ⟧⟦រ⟧");
  await expect(page.locator("#ua-romanization-status")).toContainText("PARTIAL");
  await expect(page.locator("#romanization-title")).toHaveText("Змішаний ввід · потрібен один формат");
  await expect(page.locator("#romanization-note")).toContainText("окремі запуски");
});


test("Khmer numerals do not incorrectly trigger the mixed-script warning", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("Kâmpŭchéa ២០២៦។");
  await page.locator("#mode-romanization").click();
  await expect(page.locator("#ua-romanization-result")).toHaveText("Кампучеа 2026។");
  await expect(page.locator("#ua-romanization-status")).toContainText("PROVISIONAL");
  await expect(page.locator("#romanization-title")).toHaveText("Вхідна романізація · BGN/PCGN 1972");
});


test("primary input and method controls expose accessible names", async ({ page }) => {
  await page.goto("/");
  await expect(page.getByRole("textbox", { name: "Введіть кмерський текст або латинську романізацію BGN/PCGN 1972" })).toBeVisible();
  await page.locator("#source").fill("ក");
  const methodGroup = page.getByRole("group", { name: "Метод українського запису" });
  await expect(methodGroup.getByRole("button", { name: "За IPA" })).toBeVisible();
  await expect(methodGroup.getByRole("button", { name: "З романізації" })).toBeVisible();
  await expect(page.getByRole("button", { name: "Очистити" })).toBeVisible();
});

test("romanization method can be activated by keyboard and status is announced", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("Kâmpŭchéa");
  const romanizationButton = page.getByRole("button", { name: "З романізації" });
  await romanizationButton.focus();
  await page.keyboard.press("Enter");
  await expect(romanizationButton).toHaveAttribute("aria-pressed", "true");
  await expect(page.locator("#status")).toHaveAttribute("aria-live", "polite");
  await expect(page.locator("#ua-romanization-result")).toHaveText("Кампучеа");
});



test("local lexical IPA is primary while archived external candidates remain diagnostic", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("កម្ពុជាប្រជាធិបតេយ្យ");
  await expect(page.locator("#ipa-result")).toHaveText("/kam.pu.ciə/ /prɑ.ciə.tʰɨp.paʔ.taj/");
  await expect(page.locator("#ua-result")).toHaveText("кампутьіє пратьієт'иппатай");
  await expect(page.locator("#status")).toContainText("PROVISIONAL");
  await expect(page.locator("#status")).not.toContainText("EXTERNAL IPA CANDIDATE");
  await expect(page.locator("#unit-details")).toContainText("Зовнішні IPA-кандидати");
  await expect(page.locator("#unit-details")).toContainText("khmer-phonemizer");
  await expect(page.locator("#unit-details")).toContainText("mekongphon");
  await expect(page.locator("#unit-details")).toContainText("profile match UNVERIFIED");
  await expect(page.locator("#unit-details")).toContainText("Відхилені виходи провайдерів");
  await expect(page.locator("#unit-details")).toContainText("epitran");
  await expect(page.locator("#unit-details")).toContainText("Окрема орфографічна романізація:");
  await expect(page.locator("#unit-details")).toContainText("BGN/PCGN-derived, не вимова");
});

test("Strict withholds unadjudicated lexical candidates while Soft uses the local phonemic lexicon", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("កម្ពុជាប្រជាធិបតេយ្យ");
  await page.locator("#output-level").selectOption("strict");
  await expect(page.locator("#status")).not.toContainText("EXTERNAL IPA CANDIDATE");
  await expect(page.locator("#ipa-result")).not.toHaveText("/kam.pu.ciə/ /prɑ.ciə.tʰɨp.paʔ.taj/???");
  for (const level of ["balanced", "exploratory"]) {
    await page.locator("#output-level").selectOption(level);
    await expect(page.locator("#ua-result")).toHaveText("кампутьіє пратьієт'иппатай");
    await expect(page.locator("#ipa-result")).toHaveText("/kam.pu.ciə/ /prɑ.ciə.tʰɨp.paʔ.taj/");
  }
});

test("output tiers select progressively broader local IPA candidates", async ({ page }) => {
  await page.route("**/data/google-neural-distilled-syllables.json", route => route.fulfill({
    status: 200,
    contentType: "application/json",
    body: JSON.stringify({
      schema: "google-khmer-neural-distilled-syllables/v1",
      candidates: [{
        orthography: "កិ",
        tier: "soft",
        google_phonemic_tokens: ["k", "e", "ʔ"],
        status: "PROVISIONAL",
        uncertainty: ["NEURAL_TEACHER_PREDICTION_NOT_SOURCE_ATTESTED"],
        teacher_checkpoint_sha256: "browser-test-checkpoint",
      }],
    }),
  }));
  await page.goto("/");
  await page.locator("#source").fill("កិ");
  await page.locator("#output-level").selectOption("strict");
  await expect(page.locator("#ipa-result")).toHaveText("⟦NOT_ESTABLISHED⟧");
  await expect(page.locator("#ua-result")).toHaveText("???");
  await page.locator("#output-level").selectOption("balanced");
  await expect(page.locator("#ipa-result")).toHaveText("/keʔ/");
  await expect(page.locator("#ua-result")).toHaveText("ке");
  await expect(page.locator("#unit-details")).toContainText("Soft/Super-soft");
  await page.locator("#output-level").selectOption("exploratory");
  await expect(page.locator("#ipa-result")).toHaveText("/keʔ/");
  await expect(page.locator("#ua-result")).toHaveText("ке");
  await expect(page.locator("#unit-details")).toContainText("Детермінований CV/CVC-кандидат із нейромережевої дистиляції");
  await expect(page.locator("#unit-details")).toContainText("Soft/Super-soft");
});

test("unit details disclose typed IPA status, provenance and unresolved remainder", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("ក្ក");
  await expect(page.locator("#unit-details")).toContainText("Типізована IPA-послідовність: k???");
  await expect(page.locator("#unit-details")).toContainText("попередня часткова IPA");
  await expect(page.locator("#unit-details")).toContainText("Українську форму отримано лише через IPA-адаптер");
  await expect(page.locator("#unit-details")).toContainText("Застереження:");
});

test("unresolved Khmer cluster keeps its IPA hint separate from the single romanization route", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("ក្ក");
  await expect(page.locator("#ipa-result")).toHaveText("/k/???");
  await expect(page.locator("#ua-result")).toHaveText("к???");
  await expect(page.locator("#status")).toContainText("PROVISIONAL");
  await expect(page.locator("#unit-details")).toContainText("Попередня IPA-підказка:");
  await expect(page.locator(".unit-detail[data-fallback-rule-id]")).toHaveAttribute("data-fallback-rule-id", "KHMER-PREVIEW-ONSET-IPA-V1");
  await expect(page.locator(".unit-detail[data-fallback-rule-id]")).toHaveAttribute("data-fallback-position", "onset");
  await page.locator("#mode-romanization").click();
  await expect(page.locator("#ua-result-title")).toHaveText("Українська з романізації");
  await expect(page.locator("#status")).toContainText("РОМАНІЗАЦІЯ → УКРАЇНСЬКА");
  await expect(page.locator("#ua-result-description")).not.toContainText("IPA-кандидат");
  await expect(page.locator("#ua-result")).toHaveText(await page.locator("#ua-romanization-result").textContent());
});


test("research drawer shows ranked word-boundary candidates without confidence claims", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("កម");
  await expect(page.locator("#unit-details")).toContainText("Кандидатні межі слів");
  await expect(page.locator("#unit-details")).toContainText("Варіант 1");
  await expect(page.locator("#unit-details")).toContainText("вартість моделі");
  await expect(page.locator("#unit-details")).toContainText("not probabilities");
});

test("service page keeps visible controls usable by keyboard after results appear", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("ក");
  const example = page.getByRole("button", { name: /Приклад/ });
  await example.focus();
  await expect(example).toBeFocused();
  const outline = await example.evaluate(element => {
    const style = getComputedStyle(element);
    return { width: style.outlineWidth, style: style.outlineStyle };
  });
  expect(outline.width).not.toBe("0px");
  expect(outline.style).not.toBe("none");

  const clear = page.getByRole("button", { name: "Очистити" });
  await clear.focus();
  await page.keyboard.press("Space");
  await expect(page.locator("#results")).toBeHidden();
  await expect(page.locator("#empty")).toBeVisible();
});

test("service and methodology pages do not create document-level horizontal overflow on narrow screens", async ({ page }) => {
  for (const path of ["/", "/methodology.html", "/methodology.html"]) {
    for (const width of [320, 375, 420]) {
      await page.setViewportSize({ width, height: 900 });
      await page.goto(path);
      const dimensions = await page.evaluate(() => ({
        viewport: document.documentElement.clientWidth,
        document: document.documentElement.scrollWidth,
        body: document.body.scrollWidth,
      }));
      expect(dimensions.document, `${path} at ${width}px: ${JSON.stringify(dimensions)}`).toBeLessThanOrEqual(dimensions.viewport);
      expect(dimensions.body, `${path} at ${width}px: ${JSON.stringify(dimensions)}`).toBeLessThanOrEqual(dimensions.viewport);
    }
  }
});


test("service and methodology pages expose coherent document landmarks and named controls", async ({ page }) => {
  for (const path of ["/", "/methodology.html", "/methodology.html"]) {
    await page.goto(path);
    const structure = await page.evaluate(() => {
      const accessibleName = element => {
        const labelledBy = element.getAttribute("aria-labelledby");
        const referenced = labelledBy
          ? labelledBy.split(/\s+/).map(id => document.getElementById(id)?.textContent ?? "").join(" ")
          : "";
        const labels = element.labels
          ? Array.from(element.labels).map(label => label.textContent ?? "").join(" ")
          : "";
        return (
          element.getAttribute("aria-label") ||
          referenced ||
          labels ||
          element.innerText ||
          element.textContent ||
          element.getAttribute("title") ||
          ""
        ).replace(/\s+/g, " ").trim();
      };
      const controls = Array.from(document.querySelectorAll("button, input, select, textarea"));
      const links = Array.from(document.querySelectorAll("a[href]"));
      return {
        language: document.documentElement.lang,
        mainLandmarks: document.querySelectorAll("main, [role='main']").length,
        h1Count: document.querySelectorAll("h1").length,
        unnamedControls: controls.filter(element => !accessibleName(element)).map(element => element.outerHTML.slice(0, 180)),
        unnamedLinks: links.filter(element => !accessibleName(element)).map(element => element.outerHTML.slice(0, 180)),
        imagesWithoutAlt: Array.from(document.images).filter(image => !image.hasAttribute("alt")).map(image => image.outerHTML.slice(0, 180)),
      };
    });
    expect(structure.language, path).toBe("uk");
    expect(structure.mainLandmarks, path).toBe(1);
    expect(structure.h1Count, path).toBe(1);
    expect(structure.unnamedControls, path).toEqual([]);
    expect(structure.unnamedLinks, path).toEqual([]);
    expect(structure.imagesWithoutAlt, path).toEqual([]);
  }

  await page.goto("/");
  await expect(page.getByRole("navigation", { name: "Основна навігація" })).toBeVisible();
  await expect(page.getByRole("main")).toBeVisible();
  await expect(page.getByRole("textbox", { name: "Введіть кмерський текст або латинську романізацію BGN/PCGN 1972" })).toBeVisible();
});


test("Khmer phonetic inference executes in a local Web Worker", async ({ page }) => {
  const workerUrls = [];
  page.on("worker", (worker) => workerUrls.push(worker.url()));
  await page.goto("/");
  await page.locator("#source").fill("ខ្មែរ");
  await expect(page.locator("#ua-result")).toContainText("к'мае");
  await expect.poll(() => workerUrls.some((url) => url.includes("khmer-engine.worker"))).toBe(true);
});

test("typing Khmer text causes no external network requests", async ({ page }) => {
  let observe = false;
  const externalRequests = [];
  page.on("request", (request) => {
    if (!observe) return;
    const url = new URL(request.url());
    if (url.protocol === "http:" || url.protocol === "https:") {
      if (!["localhost", "127.0.0.1", "::1"].includes(url.hostname)) externalRequests.push(url.href);
    }
  });
  await page.goto("/");
  observe = true;
  await page.locator("#source").fill("ខ្មែរ ភាសាខ្មែរ");
  await expect(page.locator("#ua-result")).toContainText("к'мае");
  expect(externalRequests).toEqual([]);
});

test("phonetic inference falls back locally when the worker asset is unavailable", async ({ page }) => {
  await page.route(/khmer-engine\.worker/u, (route) => route.abort());
  await page.goto("/");
  await page.locator("#source").fill("ខ្មែរ");
  await expect(page.locator("#ua-result")).toContainText("к'мае");
});


test("late worker response cannot overwrite the newest input result", async ({ page }) => {
  await page.addInitScript(() => {
    const nativeAddEventListener = Worker.prototype.addEventListener;
    Worker.prototype.addEventListener = function (type, listener, options) {
      if (type === "message") {
        return nativeAddEventListener.call(this, type, (event) => {
          if (event.data?.id === 1) setTimeout(() => listener.call(this, event), 250);
          else listener.call(this, event);
        }, options);
      }
      return nativeAddEventListener.call(this, type, listener, options);
    };
  });
  await page.goto("/");
  await page.locator("#source").fill("ខ្មែរ");
  await page.locator("#source").fill("ភាសាខ្មែរ");
  await expect(page.locator("#ua-result")).toContainText("п'ієса к'мае");
  await page.waitForTimeout(300);
  await expect(page.locator("#ua-result")).toContainText("п'ієса к'мае");
});


test("reported Khmer national-assembly phrase renders a source-backed IPA-derived result", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("សភាតំណាងប្រជាជនកម្ពុជា");
  await expect(page.locator("#ipa-result")).toHaveText(
    "/saʔ.pʰiə tɑm.naːŋ/ /prɑː.ciə.cŭən/ /kam.pu.ciə/"
  );
  await expect(page.locator("#ua-result")).toHaveText("сап'іє тамнанг пратьієтьуен кампутьіє");
  await expect(page.locator("#status")).not.toContainText("NOT_ESTABLISHED");
  await expect(page.locator("#status")).not.toContainText("НЕВСТАНОВЛЕНО");
  await expect(page.locator("#ua-orthographic-status")).toContainText("не вимова");
});

test("reported Khmer phrase renders complete source-backed IPA and Ukrainian through the site", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("រុងឡឺត ឡាវឌី");
  await expect(page.locator("#ipa-result")).toHaveText("/ruŋ/ /ləːt/ /laːw/ /ɗiː/");
  await expect(page.locator("#ua-result")).toHaveText("рунг лет лав ді");
  await expect(page.locator("#status")).toContainText("PROVISIONAL");
  await expect(page.locator("#ua-result")).not.toContainText("???");
  await expect(page.locator("#unit-details")).toContainText("IPA: /ruŋ/");
  await expect(page.locator("#unit-details")).toContainText("IPA: /ləːt/");
});

test("production interface uses the deterministic engine without a standalone neural model", async ({ page }) => {
  const requests = [];
  page.on("request", (request) => requests.push(request.url()));
  await page.goto("/");
  await expect(page.locator("#run-mekongphon")).toHaveCount(0);
  await expect(page.locator("#mekongphon-panel")).toHaveCount(0);
  await page.locator("#source").fill("ខ្មែរ");
  await expect(page.locator("#ua-result")).toContainText("к'мае");
  await expect.poll(() => requests.some((url) => url.includes("khmer-engine.worker"))).toBe(true);
  expect(requests.some((url) => /onnx|mekongphon|ort-wasm/u.test(url))).toBe(false);
});

test("Pages build serves and executes the actual neural-distilled static candidate table", async ({ page }) => {
  const workerUrls = [];
  page.on("worker", (worker) => workerUrls.push(worker.url()));
  await page.goto("/");
  const assetUrl = new URL("/data/google-neural-distilled-syllables.json", page.url()).toString();
  const response = await page.request.get(assetUrl);
  const contentType = response.headers()["content-type"] || "";
  test.skip(response.status() === 404 || !contentType.includes("application/json"), "the generic browser-smoke job does not stage the Pages-only teacher artifact");
  expect(response.ok()).toBe(true);
  const artifact = await response.json();
  expect(artifact.schema).toBe("google-khmer-neural-distilled-syllables/v1");
  expect(artifact.candidates.length).toBeGreaterThan(0);
  const rejectedCount = Object.values(artifact.rejected).reduce((total, count) => total + count, 0);
  expect(artifact.candidates.length + rejectedCount).toBe(artifact.inventory.oov_syllable_candidates);
  expect(artifact.candidates.some((candidate) => candidate.orthography === "កិ")).toBe(true);

  const generatedCandidate = artifact.candidates.find((candidate) => candidate.orthography === "កិ");
  expect(generatedCandidate.tier).toBe("soft");
  await page.locator("#source").fill("កិ");
  await page.locator("#output-level").selectOption("balanced");
  await expect(page.locator("#ipa-result")).toHaveText("/keʔ/");
  await expect(page.locator("#ua-result")).toHaveText("ке");
  await expect(page.locator("#status")).toContainText("PROVISIONAL");
  await expect(page.locator("#unit-details")).toContainText("Детермінований CV/CVC-кандидат із нейромережевої дистиляції");
  await expect(page.locator("#unit-details")).toContainText("не має незалежної фонетичної ад'юдикації");
  await expect.poll(() => workerUrls.some((url) => url.includes("khmer-engine.worker"))).toBe(true);
});

test("initial page does not load the large engine worker until non-empty input", async ({ page }) => {
  const workerUrls = [];
  page.on("worker", (worker) => workerUrls.push(worker.url()));
  await page.goto("/");
  await expect(page.locator("#empty")).toBeVisible();
  expect(workerUrls).toHaveLength(0);

  await page.locator("#source").fill("កិ");
  await expect.poll(() => workerUrls.some((url) => url.includes("khmer-engine.worker"))).toBe(true);
  const artifactResponse = await page.request.get(new URL("/data/google-neural-distilled-syllables.json", page.url()).toString());
  const artifactContentType = artifactResponse.headers()["content-type"] || "";
  if (artifactResponse.ok() && artifactContentType.includes("application/json")) {
    await expect(page.locator("#ipa-result")).toContainText("/keʔ/");
  } else {
    await expect(page.locator("#ipa-result")).toContainText("/k/???");
  }
});

test("standalone Khmer numerals are expanded before browser IPA analysis", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("១២៣");
  await expect(page.locator("#issue-text")).toContainText("Числові записи перед IPA-аналізом розгорнуто");
  await expect(page.locator("#ipa-result")).not.toHaveText("១២៣");
  await expect(page.locator("#ua-result")).not.toHaveText("១២៣");
});

test("date-like Khmer numeric input requires context instead of guessed cardinal reading", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("២០២៦-១២-១៥");
  await expect(page.locator("#issue-text")).toContainText("Числовий запис потребує контексту");
});

test("Khmer numbers embedded in mixed text are expanded before IPA analysis", async ({ page }) => {
  await page.goto("/");
  await page.locator("#source").fill("ខ្មែរ 123");
  await expect(page.locator("#issue-text")).toContainText("Числові записи перед IPA-аналізом розгорнуто");
  await expect(page.locator("#ipa-result")).not.toHaveText("ខ្មែរ 123");
});


test("methodology publication page exposes keyboard skip navigation", async ({ page }) => {
  await page.goto("/methodology.html");
  await expect(page.getByRole("heading", { level: 1 })).toHaveCount(1);
  await expect(page.getByRole("navigation", { name: "Зміст методології" })).toBeVisible();
  await expect(page.getByRole("heading", { name: "Аудит доказового покриття" })).toBeVisible();
  const skipLink = page.getByRole("link", { name: "Перейти до основного вмісту" });
  await page.keyboard.press("Tab");
  await expect(skipLink).toBeFocused();
  await expect(skipLink).toBeVisible();
  await page.keyboard.press("Enter");
  await expect(page).toHaveURL(/#main-content$/);
  await expect(page.locator("#main-content")).toBeFocused();
});

test("methodology publication text meets WCAG AA normal-text contrast", async ({ page }) => {
  await page.goto("/methodology.html");
  const pairs = [
    [".methodology-body p", ".methodology-body"],
    [".methodology-body li", ".methodology-body"],
    [".methodology-body h2", ".methodology-body"]
  ];
  for (const [foreground, background] of pairs) {
    const ratio = await contrastRatio(page, foreground, background);
    expect(ratio, `${foreground} against ${background}`).not.toBeNull();
    expect(ratio, `${foreground} against ${background}: ${ratio}`).toBeGreaterThanOrEqual(4.5);
  }
});


test("capture desktop and mobile visual review screenshots for all public pages", async ({ page }, testInfo) => {
  const pages = [
    { name: "service", path: "/", sample: "ខ្មែរ" },
    { name: "system", path: "/methodology.html" },
    { name: "methodology", path: "/methodology.html" }
  ];
  const viewports = [
    { name: "desktop", width: 1440, height: 1000 },
    { name: "mobile", width: 390, height: 844 }
  ];

  for (const viewport of viewports) {
    await page.setViewportSize({ width: viewport.width, height: viewport.height });
    for (const target of pages) {
      await page.goto(target.path);
      if (target.sample) {
        await page.locator("#source").fill(target.sample);
        await expect(page.locator("#results")).toBeVisible();
      }
      await expect(page.locator("body")).toBeVisible();
      const skipLink = page.getByRole("link", { name: "Перейти до основного вмісту" });
      await expect(skipLink).not.toBeFocused();
      const skipLinkBottom = await skipLink.evaluate(element => element.getBoundingClientRect().bottom);
      expect(skipLinkBottom, `${target.path} skip link should stay hidden in the initial visual capture`).toBeLessThan(0);
      // Chromium's full-page capture can paint off-canvas fixed elements at the document origin.
      // Remove only this already-verified off-canvas link from the test page before capture; live-page behavior is tested above.
      await skipLink.evaluate(element => element.remove());
      await page.screenshot({
        path: testInfo.outputPath(`khmer-heritage-${target.name}-${viewport.name}.png`),
        fullPage: true,
        animations: "disabled",
        caret: "hide"
      });
    }
  }
});

test("all visible links and controls expose a keyboard-visible focus indicator on every public page", async ({ page }) => {
  for (const path of ["/", "/methodology.html", "/methodology.html"]) {
    await page.goto(path);
    await page.keyboard.press("Tab");
    const interactive = page.locator("a[href], button:not([disabled]), input:not([disabled]), select:not([disabled]), textarea:not([disabled])");
    const count = await interactive.count();
    let checked = 0;

    for (let index = 0; index < count; index++) {
      const element = interactive.nth(index);
      if (!(await element.isVisible())) continue;
      await element.focus();
      const focus = await element.evaluate(node => {
        const style = getComputedStyle(node);
        return {
          matchesFocusVisible: node.matches(":focus-visible"),
          outlineWidth: style.outlineWidth,
          outlineStyle: style.outlineStyle,
          boxShadow: style.boxShadow
        };
      });
      expect(focus.matchesFocusVisible, `${path} interactive element ${index} should use keyboard focus-visible styling`).toBe(true);
      const hasOutline = focus.outlineStyle !== "none" && Number.parseFloat(focus.outlineWidth) > 0;
      const hasShadow = focus.boxShadow !== "none";
      expect(hasOutline || hasShadow, `${path} interactive element ${index} should have a visible focus indicator`).toBe(true);
      checked++;
    }

    expect(checked, `${path} should contain visible interactive elements to audit`).toBeGreaterThan(0);
  }
});



test("legacy system URL is only a compatibility redirect", async ({ page }) => {
  await page.goto("/system.html");
  await expect(page).toHaveURL(/methodology\.html$/);
  await expect(page.getByRole("heading", { level: 1 })).toContainText("Кмерська вимова");
});
