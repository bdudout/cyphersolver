# BnF Arabe 2596, ff. 208r-212r: the LJS 441 numeral code in a book of talismans (copied AH 971 / 1565)

Status: decoded with the LJS 441 key, not read: **the test fixed in advance failed**. Proposed readings only; no person who reads Arabic has checked them.

**Credit.** The key is Dan Bourdeau's, from LJS 441 (`../key.tsv`), used unchanged. Our part is the copy of the signs, the test and the word list. Prepared with AI agents for Brice Dudout, 23 Dec 2026.

## What it is
Whole words, mostly the purpose of a charm, are written in digits inside clear sentences: "if you want to [separate two people], on such a day, at such an hour". Letter values are the usual ones; loops give the power of ten.
The same system with dots for loops is stated in BnF Arabe 1176, f. 81v ("the Indian pen"), in the course of an explanation letter by letter. So the system was described in its own time and is not a discovery.

## Test (protocol hashed before views 216 of Arabe 2596 and 61 of Arabe 2608 were opened)
Held out by folio: ff. 210v-211r. Two agents copied the signs without the key. Letters covered by words of six OpenITI texts, against 200 freely shuffled keys and 200 structured shuffles; the key had to beat all 400 with copy A.

| Copy | Key | Free shuffles: max, as good | Structured: max, as good |
|---|---|---|---|
| A (decides) | 45 of 102 | 52, 4 of 200 | 53, 13 of 200 |
| B | 54 of 106 | 54, 1 of 200 | 56, 4 of 200 |
| A, 5 changed to 9' (after the score) | 77 of 102 | 51, 0 | 51, 0 |
| B, same change (after the score) | 80 of 106 | 55, 0 | 52, 0 |

Both copyists wrote 5 for a frequent sign with two bellies and both noted "or 9'" beside it before any score existed. The instructions given to them described a two-bellied body as a 5, which probably caused it. With 9' the sign gives *sura*, "figure", and *tasna'*, "make". The change was made after the score, so it is exploratory and does not repair the test. No unopened page with code is left among the local images; a new test needs one.

## Words (`reading.tsv`; word division and sense are ours, made with the key in hand)
96 words. 64 (66.7%) are the key's output as it stands; 13 more need 5 changed to 9' (77, 80.2%); 19 are holes. On the held-out pages alone: 10 of 25, 18 with the change.

## Related, not part of the count
- BnF Arabe 2608 (copied AH 1000), same values with dots: f. 58r, after the clear word "kundur", *wa-sandarus*, "and sandarac"; after "take", *khayt suf*, "a woollen thread", and the clear text goes on to "that thread". 20 signs, under the 40 set in advance: inconclusive.
- Arabe 2608 f. 70r: digits 4 5 6 6 3 without dots, with *mansuj* in clear in the margin, the same letters if the tens are left unmarked. F. 53r: *qyrwqar* in the text and again in the margin with a gloss; word not identified.

## Prior art (23 Dec 2026)
Nothing found on code in these volumes: this repository, its pull requests and issues; DECODE (shelfmark search); De Slane's printed notices, which mention no cipher in 2596 or 2608 and "chiffres" for number words at f. 81v of 1176; web searches by shelfmark and title. Not seen: Vajda's typed notices, Mrayati et al., al-Kadi, Schwartz, theses on the text. Not to be called new.

## Files
`copy_a.tsv` (all pages, and 2608), `copy_b_heldout.tsv`, `reading.tsv`, `score.py`, `key_ljs441.tsv`, `variante9.py` (the later change), `score_*.txt` (registered), `exploratory_*.txt` (later), `heldout_choice_fr.md`, `protocol_fr.md` (in French, as hashed).
SHA-256: heldout_choice_fr 75cdfe9d99a3cd9c0b35dd25e442315817fc48f975119d5d1a52b74d5dd6cfa0; protocol_fr 950c7077d508685e45681b033226941716eb3ee7f203dacdbaf40e75e0db5b2a; score.py 4779a9274227d67d275ec926a507b98d495980c1a090c6d0c05cd59efac714c0; copy_a 27c27c36d96b138afa9d7b83f6095d6fd3fdb8ac25890cca12146773d88c7f84; copy_b 50891f369cac08b0644c7928150ae75142ace718c9e5c5c79a866a433c3969cc.
Word texts: the OpenITI files `ar-jahiz`, `ar-safi-hilli-diwan`, `ar-ibn-nubata-diwan`, `ar-safadi-kashf`, `ar-safadi-alhan`, `ar-umari-tarif` in `lang/sources.json`. Images are private and not included.
