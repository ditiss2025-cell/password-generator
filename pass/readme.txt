SMART PASSWORD WORDLIST GENERATOR
================================

A simple interactive Python tool to generate customized password wordlists
based on human-like patterns such as:

- name + DOB
- DOB + name
- name@DOB, DOB@name
- name + symbol + DOB
- Capitalized and uppercase variations
- Optional numeric and symbolic mutations

This tool is intended for security labs, CTFs, and authorized penetration
testing only.


FEATURES
--------

- Interactive input (no hardcoded values)
- No brute-force explosion — only smart realistic patterns
- Generates .txt wordlist output
- Works on Kali Linux and any system with Python 3


REQUIREMENTS
------------

- Python 3.x

Check version:

python3 --version


INSTALLATION
------------

Clone the repository:

git clone https://github.com/yourusername/smart-wordlist-generator.git
cd smart-wordlist-generator

Or download manually and navigate into the folder.


USAGE
-----

Run the script:

python3 smart_wordlist.py

Follow the prompts:

Enter names / keywords: indudhar,admin
Enter DOB or year: 1999
Include capitalized versions? y
Append extra numbers? y
Include symbols? y
Max number to append: 50
Output filename: lab.txt

After completion, your wordlist will be saved as:

lab.txt


EXAMPLE OUTPUT
--------------

admin1999
1999admin
admin@1999
1999@admin
Admin#1999


LEGAL DISCLAIMER
----------------

This project is for educational and authorized security testing only.
Do not use this tool on systems or networks you do not own or have explicit
permission to test.

The author is not responsible for misuse.


LICENSE
-------

MIT License — free to use, modify, and distribute with attribution.


CONTRIBUTING
------------

Pull requests are welcome.
Feel free to add more mutation patterns, leetspeak logic, or performance
improvements.


ACKNOWLEDGEMENTS
----------------

Inspired by common password mutation techniques used in security research
and training labs.
