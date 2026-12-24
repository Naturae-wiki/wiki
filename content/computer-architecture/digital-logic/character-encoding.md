---
id: computer-architecture/digital-logic/character-encoding
title: Character encoding
summary: Representing text as numbers, from ASCII to Unicode and its UTF-8 encoding.
prerequisites: [computer-architecture/digital-logic/binary-and-hexadecimal-numbers]
tags: [computer-architecture, text, unicode]
aliases: [codifica dei caratteri, UTF-8, Unicode]
references:
  - title: "UTF-8"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/UTF-8
    license: CC-BY-SA-4.0
    note: Checked the byte patterns and their ranges, overlong and surrogate rules, self-synchronisation, sorting order and the history.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A file contains bytes, not letters. Text appears on the screen because the program that wrote the file and the program that reads it share a table that pairs characters with numbers, and a rule that turns those numbers into bytes. Keeping the table and the rule apart is the key to the subject. The table says that the euro sign is number 8364; the rule says which bytes stand for 8364. When writer and reader disagree on either, the bytes survive and the text does not.

## ASCII

ASCII assigns the numbers 0 to 127 to the English letters, the digits, punctuation and 33 control codes such as the line feed, number 10. Seven bits are enough, and in a byte the top bit is 0. The layout was chosen so that simple operations on the [bits](binary-and-hexadecimal-numbers.md) are useful operations on text:

| character | decimal | hexadecimal | binary |
|---|---|---|---|
| `0` | 48 | 30 | 011 0000 |
| `9` | 57 | 39 | 011 1001 |
| `A` | 65 | 41 | 100 0001 |
| `a` | 97 | 61 | 110 0001 |

The digits are consecutive, so the value of a digit character is its code minus 48. The two cases of a letter differ by 32, a single bit. The character `7` (code 55) is not the number 7, and forgetting this is a frequent first bug when reading input.

With 128 codes there is no room for è, ß or Greek. The spare top bit gives 128 more, and many incompatible extensions of ASCII used them in different ways: the byte E8 is è in Latin-1 and the Cyrillic letter и in Windows-1251. A file did not say which table it used, and one file could not easily mix two of them.

## Unicode code points

Unicode replaces these tables with one. It gives each character a number called a **code point**, written U+ followed by at least four hexadecimal digits: U+0041 is A, U+00E8 is è, U+20AC is €, U+1F600 is 😀. The first 128 code points coincide with ASCII. The range runs from U+0000 to U+10FFFF, which makes $17 \times 65536 = 1114112$ numbers. The 2048 values from U+D800 to U+DFFF, called surrogates, are reserved for the UTF-16 encoding and never stand for characters, so $1112064$ remain. Most of them are not assigned yet.

A code point is an integer, not a sequence of bytes. The simplest rule, UTF-32, writes each one in four bytes. It wastes space, since an English text becomes four times as long as in ASCII, and it is rarely used for files.

## The UTF-8 rule

UTF-8 uses one to four bytes, fewer for smaller code points. The leading bits of each byte tell its role, and the positions marked x hold the binary digits of the code point, padded with zeros on the left:

| code points | bits available | byte pattern |
|---|---|---|
| U+0000 to U+007F | 7 | `0xxxxxxx` |
| U+0080 to U+07FF | 11 | `110xxxxx 10xxxxxx` |
| U+0800 to U+FFFF | 16 | `1110xxxx 10xxxxxx 10xxxxxx` |
| U+10000 to U+10FFFF | 21 | `11110xxx 10xxxxxx 10xxxxxx 10xxxxxx` |

The code point must be written in the shortest form that holds it. Without this condition the slash, 2F, could also be written C0 AF, and a program that checks a file name for slashes byte by byte would miss it; decoders must reject such overlong forms.

**Worked example.** The euro sign is U+20AC, or 0010 0000 1010 1100 in 16 bits. It lies between U+0800 and U+FFFF, so three bytes are needed and the bits split into groups of 4, 6 and 6: 0010, 000010, 101100. Adding the markers gives 1110 0010, 10 000010 and 10 101100, that is, E2 82 AC. To decode, read E2: its three leading ones announce three bytes. Remove the markers, join the groups, and 20AC returns.

![How the code points of A, è, € and 😀 are cut into groups of bits and placed in one, two, three and four bytes. The shaded part of each byte is the marker that tells a first byte from a continuation byte; the white part carries the code point.](../../../figures/computer-architecture/digital-logic/utf8-bit-layout.svg)

The encoder is a direct transcription of the table, and it can be compared with the one built into Python for every valid code point.

```python
def utf8(c):
    if c < 0x80:
        return bytes([c])
    if c < 0x800:
        return bytes([0xC0 | c >> 6, 0x80 | c & 0x3F])
    if c < 0x10000:
        return bytes([0xE0 | c >> 12, 0x80 | c >> 6 & 0x3F, 0x80 | c & 0x3F])
    return bytes([0xF0 | c >> 18, 0x80 | c >> 12 & 0x3F,
                  0x80 | c >> 6 & 0x3F, 0x80 | c & 0x3F])

valid = [c for c in range(0x110000) if not 0xD800 <= c <= 0xDFFF]
assert all(utf8(c) == chr(c).encode("utf-8") for c in valid)
print(len(valid), utf8(0x20AC).hex(" "))
```

```output
1112064 e2 82 ac
```

## Why the design works

**ASCII files are already UTF-8.** Code points below 128 become the same single byte. Moreover, every byte of a longer sequence has its top bit set, so an ASCII byte in a UTF-8 text always means that ASCII character. A program that splits lines at byte 0A or fields at a comma works without decoding anything.

**A reader can recover its position.** Continuation bytes start with 10 and first bytes never do. Someone who lands in the middle of a valid text goes back at most three bytes to find the start of a character, and a damaged byte does not spoil the characters that follow it at a distance.

**Byte order is code point order.** Comparing two UTF-8 strings byte by byte gives the same result as comparing their code points. Sequences of different length are ordered by the first byte, since the markers 0, 110, 1110 and 11110 increase with length, as do the ranges they cover. For equal lengths the bits of the code point appear from the most significant down, so the first differing byte decides correctly. This is a numerical order and not the alphabetical order of any language: Z comes before a, and è after z.

## UTF-16

UTF-16 is used inside Windows, Java and JavaScript. It writes the code points up to U+FFFF as one 16-bit unit and the others as two units from the surrogate range. For those, subtract 10000 (hexadecimal), which leaves 20 bits; add the upper ten to D800 and the lower ten to DC00. For U+1F600 the remainder is 0F600, the halves are 03D and 200, and the pair is D83D DE00. The order of the two bytes in a unit must be agreed or declared. UTF-8 has no such question, because its unit is one byte.

## Common mistakes

- **Decoding with the wrong table.** In UTF-8 è is C3 A8. A reader that assumes Latin-1 shows two characters, Ã and ¨. The bytes are intact, and the cure is to decode them correctly, not to replace characters in the text.
- **Treating length as one number.** The string "è€" has 2 code points and 5 bytes in UTF-8. A limit of 10 bytes in a file format is not a limit of 10 characters, and cutting at a fixed byte may split a character.
- **Equating a code point with a visible character.** The letter è can be the single code point U+00E8 or the letter e followed by the combining accent U+0300. They look alike and compare as different, so text should be brought to one form, called normalised, before it is compared.
- **Calling Unicode an encoding of two bytes per character.** Unicode is the table; UTF-8, UTF-16 and UTF-32 are the encodings, and in neither of the first two do all characters have the same size.

## Where it leads

UTF-8 is a small example of a code in which no codeword begins another, so a stream can be cut without separators. The information theory pages on source coding study such codes in general and choose lengths by probability. Text also has to be turned into bytes before it can be hashed, encrypted or sent through a network, and two sides that encode it differently will compute different results from what looks like the same message.
