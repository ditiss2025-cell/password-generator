#!/usr/bin/env python3

print("\n==== Advanced Smart Password Wordlist Generator ====\n")

names_input = input("Enter names / keywords (comma separated, e.g. admin,indudhar): ").strip()
names = [n.strip() for n in names_input.split(",") if n.strip()]

dob = input("Enter DOB or year (e.g. 1999 or 01011999): ").strip()

use_upper = input("Include capitalized versions? (y/n): ").lower() == "y"
use_digits = input("Append extra numbers? (y/n): ").lower() == "y"
use_symbols = input("Include symbols? (y/n): ").lower() == "y"

max_append = int(input("Max number to append (e.g. 100): "))
output_file = input("Output filename (e.g. my_wordlist.txt): ").strip()

symbols = "!@#$%^&*"
generated = set()

name_variants = set()
for n in names:
    name_variants.add(n)
    if use_upper:
        name_variants.add(n.capitalize())
        name_variants.add(n.upper())

for name in name_variants:
    generated.add(name)
    generated.add(f"{name}{dob}")
    generated.add(f"{dob}{name}")

    if use_symbols:
        for s in symbols:
            generated.add(f"{name}{s}{dob}")
            generated.add(f"{dob}{s}{name}")
            generated.add(f"{name}{s}")
            generated.add(f"{s}{name}")

if use_digits:
    for name in name_variants:
        for i in range(max_append + 1):
            generated.add(f"{name}{i}")
            generated.add(f"{i}{name}")
            generated.add(f"{name}{dob}{i}")
            generated.add(f"{i}{dob}{name}")

with open(output_file, "w") as f:
    for pwd in sorted(generated):
        f.write(pwd + "\n")

print("\n[+] Wordlist created successfully!")
print(f"[+] File: {output_file}")
print(f"[+] Total passwords: {len(generated)}\n")
