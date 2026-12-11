# Changelog

This project documents all notable changes in this file. The format is based on
[Keep a Changelog], and this project adheres to [Semantic Versioning].

[keep a changelog]: https://keepachangelog.com/
[semantic versioning]: https://semver.org/

## [v0.3.2] - 2026-12-11

[v0.3.2]: https://github.com/ghalactic/vale-style/releases/v0.3.2

### Fixed

- Stopped `Ghalactic.Passive` from treating an article after an adverb as the
  start of a passive phrase
- Stopped `Ghalactic.Passive` from flagging state adjectives that start with
  "un", such as "unchanged" and "unused"
- Stopped `Ghalactic.OxfordComma` from flagging a conditional clause or a date
  as a list
- Stopped `Ghalactic.OxfordComma` from printing masked code spans in its message
- Stopped `Ghalactic.HeadingGerund` from matching headings that start with
  "Routing", which is a noun in technical writing, like "Messaging"
- Stopped `GhalacticDeslop.DecorativeEmoji` from matching typographic symbols
  that aren't emoji, such as "✓" and "★"

## [v0.3.1] - 2026-12-10

[v0.3.1]: https://github.com/ghalactic/vale-style/releases/v0.3.1

### Fixed

- Stopped `Ghalactic.Contractions` from matching a phrase at the end of a clause
- Added a comma when `Ghalactic.Abbreviations` expands `i.e.`, so the result is
  "that is," and doesn't trip `Ghalactic.Contractions`
- Narrowed `Ghalactic.WordList` so `` `touch the` `` becomes `` `tap the` `` and
  `` `hover over` `` becomes `` `hold the pointer over` ``, leaving CSS states
  and token names alone
- Stopped `Ghalactic.OxfordComma` from flagging a comma before a pronoun-led
  clause
- Changed `Ghalactic.HeadingGerund` to flag only gerunds that are followed by an
  object
- Narrowed `Ghalactic.Directional` to document and interface position phrases
- Stopped `Ghalactic.Passive` from flagging state adjectives such as "hidden",
  "disabled", and "required"

## [v0.3.0] - 2026-12-08

[v0.3.0]: https://github.com/ghalactic/vale-style/releases/v0.3.0

### Added

- Added `Ghalactic.USSpelling` for replacing British and variant spellings with
  the preferred US spelling

### Changed

- Relaxed `Ghalactic.ReadingLevel` from an eighth-grade target to a
  twelfth-grade target, which technical documentation can reasonably meet

### Fixed

- Stopped `Ghalactic.DateFormat` from matching inside ISO dates, such as
  "2024-12-25"
- Stopped `Ghalactic.Contractions` from replacing "must not" with "mustn't",
  which is uncommon in US English
- Stopped `Ghalactic.Passive` from matching when an article directly follows the
  form of "be", such as "is the expected result"

## [v0.2.0] - 2026-12-05

[v0.2.0]: https://github.com/ghalactic/vale-style/releases/v0.2.0

### Added

- Added the `GhalacticDeslop` style for catching signs of sloppy prose

### Fixed

- Stopped `Ghalactic.Passive` from matching substrings, such as "is ready" and
  "software given"

## [v0.1.3] - 2026-05-04

[v0.1.3]: https://github.com/ghalactic/vale-style/releases/v0.1.3

### Fixed

- Reverted v0.1.2 changes, which didn't work as expected
- Updated installation instructions to point to the latest release

## [v0.1.2] - 2026-05-04

[v0.1.2]: https://github.com/ghalactic/vale-style/releases/v0.1.2

### Fixed

- Unstable releases are now marked as latest, so the install instructions work

## [v0.1.1] - 2026-05-04

[v0.1.1]: https://github.com/ghalactic/vale-style/releases/v0.1.1

### Fixed

- Added attribution notice
- Improved installation instructions

## [v0.1.0] - 2026-05-04

[v0.1.0]: https://github.com/ghalactic/vale-style/releases/v0.1.0

### Added

- Initial implementation of the Ghalactic Vale style
- 29 rules enforcing the Google developer documentation style guide
- Rules cover: word choice, voice and tone, grammar, punctuation, headings,
  accessibility and inclusion, numbers and dates, and readability
- All rules are set to `error` level
- Test fixtures with positive and negative test cases
- CI workflow for automated testing
- Inline suppression support via Vale comments
