# Ghalactic Vale styles

A [Vale] package that provides the [Galactic] style, which builds on the [Google
developer documentation style guide].

[vale]: https://vale.sh
[galactic]: https://ghalactic.github.io
[google developer documentation style guide]:
  https://developers.google.com/style

## Installation

Add the package to your `.vale.ini` configuration:

```ini
Packages = https://github.com/ghalactic/vale-style/releases/download/v0.3.1/Ghalactic.zip

[*]
BasedOnStyles = Ghalactic, GhalacticDeslop
```

Then run:

```sh
vale sync
```

## `Ghalactic` style

### Rules reference

<!-- vale Ghalactic.Abbreviations = NO -->
<!-- vale Ghalactic.Ampersand = NO -->
<!-- vale Ghalactic.Directional = NO -->
<!-- vale Ghalactic.OrdinalNumerals = NO -->
<!-- vale Ghalactic.Please = NO -->
<!-- vale Ghalactic.Simply = NO -->
<!-- vale Ghalactic.WeOur = NO -->
<!-- vale Ghalactic.Will = NO -->
<!-- vale Ghalactic.Would = NO -->

| Rule                  | Scope          | Description                                   |
| --------------------- | -------------- | --------------------------------------------- |
| Abbreviations         | substitution   | Expands abbreviations like e.g., i.e.         |
| Ableist               | existence      | Flags ableist language                        |
| Ampersand             | existence      | Flags & used as "and"                         |
| Contractions          | substitution   | Suggests contractions for formal phrases      |
| CurlyQuotes           | existence      | Flags curly/smart quotes                      |
| DateFormat            | existence      | Flags ambiguous date formats                  |
| Directional           | existence      | Flags directional language (above/below)      |
| Ellipsis              | existence      | Flags ellipsis character                      |
| EnDash                | existence      | Flags en dash character                       |
| Exclamation           | existence      | Flags exclamation marks                       |
| Gender                | existence      | Flags gendered pronouns                       |
| HeadingEndPunctuation | existence      | Flags punctuation at end of headings          |
| HeadingGerund         | existence      | Flags gerund-starting headings                |
| HeadingSentenceCase   | capitalization | Enforces sentence case in headings            |
| Inclusive             | substitution   | Suggests inclusive alternatives               |
| OrdinalNumerals       | existence      | Flags ordinal numbers (1st, 2nd)              |
| OxfordComma           | existence      | Flags missing serial comma                    |
| Passive               | existence      | Flags passive voice                           |
| Please                | existence      | Flags "please" in instructions                |
| ReadingLevel          | metric         | Enforces twelfth-grade reading level          |
| Repetition            | repetition     | Flags repeated words in nearby sentences      |
| Seasons               | existence      | Flags seasonal time references                |
| SentenceLength        | occurrence     | Flags sentences over 40 words                 |
| Simply                | existence      | Flags minimizing words (simply, easily, just) |
| Slang                 | existence      | Flags internet slang                          |
| USSpelling            | substitution   | Suggests preferred US spellings               |
| WeOur                 | existence      | Flags first-person pronouns (we/our/us)       |
| Will                  | existence      | Flags future tense                            |
| WordList              | substitution   | Google word list substitutions                |
| Would                 | existence      | Flags hypothetical language                   |

<!-- vale Ghalactic.Abbreviations = YES -->
<!-- vale Ghalactic.Ampersand = YES -->
<!-- vale Ghalactic.Directional = YES -->
<!-- vale Ghalactic.OrdinalNumerals = YES -->
<!-- vale Ghalactic.Please = YES -->
<!-- vale Ghalactic.Simply = YES -->
<!-- vale Ghalactic.WeOur = YES -->
<!-- vale Ghalactic.Will = YES -->
<!-- vale Ghalactic.Would = YES -->

<!-- vale Ghalactic.HeadingSentenceCase = NO -->

## `GhalacticDeslop` style

<!-- vale Ghalactic.HeadingSentenceCase = YES -->

`GhalacticDeslop` is a companion style that flags common signs of sloppy prose.
The rule set draws on [Humanizer], [Unslop], and [Stop Slop].

[humanizer]: https://github.com/blader/humanizer
[unslop]:
  https://github.com/cursor/plugins/blob/main/pstack/skills/unslop/SKILL.md
[stop slop]: https://github.com/hardikpandya/stop-slop

### Rules reference

<!-- vale GhalacticDeslop.BinaryContrast = NO -->
<!-- vale GhalacticDeslop.BusinessJargon = NO -->
<!-- vale GhalacticDeslop.InflatedVocabulary = NO -->
<!-- vale GhalacticDeslop.Lets = NO -->

| Rule               | Scope        | Description                                       |
| ------------------ | ------------ | ------------------------------------------------- |
| BinaryContrast     | existence    | Flags "It's not X, it's Y" contrasts              |
| BoldLabel          | existence    | Flags a bold label that restates its line         |
| BusinessJargon     | existence    | Flags business metaphors (circle back, deep dive) |
| ChatbotResidue     | existence    | Flags chatbot wrappers and knowledge disclaimers  |
| DecorativeEmoji    | existence    | Flags decorative emoji                            |
| EmptyClosers       | existence    | Flags empty closing phrases                       |
| FalseAgency        | existence    | Flags human verbs applied to software             |
| FillerPhrases      | existence    | Flags deletable filler phrases                    |
| HedgeStack         | existence    | Flags stacked hedges                              |
| InflatedClaims     | existence    | Flags inflated significance                       |
| InflatedVocabulary | existence    | Flags inflated vocabulary (delve, showcase)       |
| IngTail            | existence    | Flags trailing -ing phrases                       |
| Lets               | existence    | Flags "let's" in instructions                     |
| SalesLanguage      | existence    | Flags marketing language                          |
| ThroatClearing     | existence    | Flags staged openers                              |
| VagueInstruction   | existence    | Flags vague instruction words                     |
| Wordiness          | substitution | Replaces wordy phrases                            |

<!-- vale GhalacticDeslop.BinaryContrast = YES -->
<!-- vale GhalacticDeslop.BusinessJargon = YES -->
<!-- vale GhalacticDeslop.InflatedVocabulary = YES -->
<!-- vale GhalacticDeslop.Lets = YES -->

## Configuration

### Enable the styles

Enable the styles you want for all files in your `.vale.ini`:

```ini
[*]
BasedOnStyles = Ghalactic, GhalacticDeslop
```

Or enable them for specific file types:

```ini
[*.md]
BasedOnStyles = Ghalactic, GhalacticDeslop

[*.rst]
BasedOnStyles = Ghalactic, GhalacticDeslop
```

### Inline suppression

You can suppress individual rules inline using Vale comments:

```markdown
<!-- vale Ghalactic.Exclamation = NO -->

This is amazing!

<!-- vale Ghalactic.Exclamation = YES -->
```

## Contribute

This repository uses [mise]. Check the available tasks with:

[mise]: https://mise.jdx.dev

```sh
mise tasks
```

Run `mise run lint` to fix formatting and the README install URL, then run
`mise run pre-commit` before you commit.

<!-- vale Ghalactic.Passive = NO -->

This runs Vale against the test fixtures in `testdata/` and verifies the
expected output.

<!-- vale Ghalactic.Passive = YES -->
