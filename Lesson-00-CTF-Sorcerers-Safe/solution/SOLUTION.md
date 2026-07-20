# The Sorcerer's Safe - Teacher Solution Walkthrough

Full solve chain, verified end to end (10/10 automated checks green). Four stages, each a distinct real move.

## Stage 1 - Identify the disguised file
Open `student/mystery` (no extension) in HxD. First bytes are `50 4B` → match against
the grimoire (in `briefing.html`) → it's a ZIP. Rename to `mystery.zip` and extract.
Inside: `crackme.py` and `2.zip`.

**Real move:** file-signature identification by matching, not recall.

## Stage 2 - Unseal the Sorcerer's word
`crackme.py` holds `SEALED = [39, 35, 30, 32, 27, 30]` and states the spell openly:

    letter = number * 3 + position * 5

The student runs it **forward** on each number (a simple multiply-and-add, no algebra):
39*3+0=117=`u`, 35*3+5=110=`n`, 30*3+10=100=`d`, 32*3+15=111=`o`, 27*3+20=101=`e`,
30*3+25=115=`s` → **undoes**. (Numbers→letters needs an ASCII table or `chr()` - a small
machine nudge.) `undoes` is the password to `2.zip`; editing `crackme.py` changes nothing,
because the encrypted zip is the honest judge.

**Real move:** read a routine and compute the key it hides.
**Note:** password is `undoes` (not `sesame`) - its letters divide cleanly by 3, which the
`* 3` solve needs, and it fits the story (you *undo* the seal). Any divisible word can swap in.

## Stage 2.5 - The picture that is also a chest
`2.zip` opens (password `undoes`, **ZipCrypto** - see tooling note) to `congrats.png`.
It's a real image showing the Sorcerer's taunt: *"a picture can carry more than it shows …
the real chest hides in these very bytes."* Through the lens (HxD) there's a second `50 4B`
buried past the image's end - the file is a **polyglot**: a valid PNG *and* a valid ZIP at once.
Rename `congrats.png` → `.zip` (or open it as an archive) and it opens **cleanly** - inside is
a single file, `scroll.zip`. Extract it.

**Real move:** recognising and opening a file that is genuinely two types at once.

## Stage 3 - Unmask the scroll
`scroll.zip` opens to `[Content_Types].xml`, `_rels/.rels`, `word/document.xml` - the guts of a
Word document. The student researches, learns **a .docx is just a zip**, and simply renames
`scroll.zip` → `scroll.docx`. It opens in Word, no repair prompt, revealing the scroll:

> FLAG{the_name_was_always_a_lie}

**Real move:** realising a zip *is* a docx and renaming it - the write-direction echo of Stage 1.
`scroll.zip` is a genuine Word document (innards at its root), so the rename just works. Because it
sits one layer in - the image opens to `scroll.zip`, not to the loose innards - renaming
`congrats.png` straight to `.docx` does **not** work; you must open the image, get `scroll.zip`,
and rename that. (Verified: image→docx fails, scroll.zip→docx opens.)

---

## Files
- `student/briefing.html` - the Hebrew, RTL briefing + grimoire (one styled page).
- `student/mystery` - the extensionless outer zip (`crackme.py` + `2.zip`).
- `student/PUT-HxD.exe-HERE.txt` - drop the portable HxD here (I can't fetch the binary).
- `solution/crackme.py` - the exact validator handed to students.
- `solution/2.zip.password.txt` - `undoes`.
- `solution/congrats.png` - the Stage 2.5 polyglot (image that opens up to `scroll.zip`).
- `solution/scroll.zip` - the inner zip; rename to `.docx` and it opens in Word.
- `solution/forged_final_scroll.docx` - the reference end result (`scroll.zip` renamed).

## Tooling note (read before running with students)
- `2.zip` is now **ZipCrypto** (traditional password encryption), not AES. Recent Windows 11
  prompts for the password and extracts it natively. Older Windows can't extract *any* encrypted
  zip from Explorer - those students need **7-Zip** (free). AES was the earlier build; it errored
  on plain Windows, which is why we switched.
- Since `congrats.png` opens cleanly as a zip now, students reach Stage 3 by renaming/opening it
  as an archive. HxD's job in 2.5 is to *reveal* the hidden `50 4B` (the "how did you know?"),
  not to hand-carve - gentler than the earlier carve-in-HxD version.
