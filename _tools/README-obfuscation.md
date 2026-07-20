# Engine obfuscation (teacher notes)

Student part folders ship only: README.html, sdk.py, the exercise (+ capture.csv for L3).
`sdk.py` is the lesson's engine (ids_engine / http_ids_engine / av_engine / vt_engine /
monitor) wrapped as one opaque Zalgo line so students don't trip over the checking code.

- Readable originals live in `<Lesson>/._originals/<part>/` (NOT given to students).
- Exercises import `from sdk import ...`.
- To change engine logic: edit the readable file in `._originals/<part>/`, then regenerate:
    python _tools/obfuscate.py ._originals/<part>/<engine>.py <part>/sdk.py
- CTF (Lesson-00) is intentionally untouched.
