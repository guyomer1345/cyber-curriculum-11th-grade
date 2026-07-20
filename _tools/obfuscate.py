#!/usr/bin/env python3
"""
obfuscate.py -- wrap a plain Python engine into a one-line Zalgo-loader sdk.py.

The real source is UTF-8 encoded; each byte is split into two 4-bit nibbles,
each carried by a combining diacritical mark (U+0300..U+030F) stacked onto a
few carrier letters -> a wall of Zalgo text. A one-line loader strips all but
the marks, rebuilds the bytes, and exec()s the result. Imported/behaves exactly
like the original, but the internals are unreadable to students.

FUTURE EDITS: edit the readable engine kept in  <Lesson>/_originals/<part>/,
then regenerate that part's sdk.py:
    python _tools/obfuscate.py _originals/<part>/<engine>.py <part>/sdk.py
(the exercise already imports `from sdk import ...`, so nothing else changes.)

Usage:
    python obfuscate.py <source.py>            -> print sdk.py to stdout
    python obfuscate.py <source.py> <out.py>   -> write out.py
"""
import sys
BASE=0x0300; CARRIERS="sdkeloadrxmzqv"; GROUP=14
def encode(src):
    data=src.encode("utf-8"); marks=[]
    for b in data:
        marks.append(chr(BASE+(b>>4))); marks.append(chr(BASE+(b&0xF)))
    out=[]; ci=0
    for i in range(0,len(marks),GROUP):
        out.append(CARRIERS[ci%len(CARRIERS)]); out.append("".join(marks[i:i+GROUP])); ci+=1
    return "".join(out)
def build(src):
    p=encode(src)
    m=[ord(c)-0x300 for c in p if 0x300<=ord(c)<=0x30f]
    assert bytes((m[i]<<4)|m[i+1] for i in range(0,len(m),2)).decode("utf-8")==src, "round-trip mismatch"
    return ("_=%r;_m=[ord(_c)-768 for _c in _ if 767<ord(_c)<784];"
            "exec(bytes(_m[_i]<<4|_m[_i+1]for _i in range(0,len(_m),2)).decode())\n")%p
if __name__=="__main__":
    src=open(sys.argv[1],encoding="utf-8").read()
    r=build(src)
    if len(sys.argv)>2: open(sys.argv[2],"w",encoding="utf-8").write(r); print("wrote",sys.argv[2])
    else: sys.stdout.write(r)
