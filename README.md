# Homoglyph Maker Tool

A simple Python tool to replace characters in text with visually similar Unicode characters (homoglyphs). This can be useful for creating text variations that look similar but have different Unicode representations.

## Features

- Transform text by replacing characters with Unicode homoglyphs
- Support for Latin letters, numbers, and special characters
- Configurable replacement probability
- Multiple selection modes (random or first available)
- Case preservation option
- Character information display
- Command-line interface

## Installation

No additional dependencies required - uses only Python standard library.

```bash
git clone <repository-url>
cd Homoglyph-Maker-Tool
```

## Usage

### Basic Usage

Transform text with random homoglyphs:
```bash
python homoglyph_maker.py "hello world"
```

### Advanced Options

Transform with 50% probability:
```bash
python homoglyph_maker.py "hello world" --probability 0.5
```

Use first available homoglyph instead of random:
```bash
python homoglyph_maker.py "hello world" --mode first
```

Don't preserve original case:
```bash
python homoglyph_maker.py "Hello World" --no-case
```

### Information Commands

Show homoglyphs for a specific character:
```bash
python homoglyph_maker.py --info a
```

List all available character mappings:
```bash
python homoglyph_maker.py --list-all
```

## Examples

```bash
# Basic transformation
$ python homoglyph_maker.py "hello"
Original:    hello
Transformed: һеӏӏο

# Partial transformation (50% chance)
$ python homoglyph_maker.py "hello world" --probability 0.5
Original:    hello world
Transformed: hello wοrld

# Character information
$ python homoglyph_maker.py --info o
Character: 'o' (U+006F)
Available homoglyphs:
  1. 'о' (U+043E)
  2. 'ο' (U+03BF)
  3. 'σ' (U+03C3)
  4. 'ο' (U+03BF)
  5. 'ｏ' (U+FF4F)
```

## Supported Characters

The tool supports homoglyphs for:
- Latin letters (a-z)
- Numbers (0-9)
- Common punctuation marks (. , : ; ! ? / -)

Each character has multiple homoglyph variants from different Unicode ranges:
- Cyrillic characters
- Greek characters
- Fullwidth characters
- Other similar Unicode symbols

## Use Cases

- Text obfuscation for research purposes
- Creating visually similar text variants
- Unicode and character encoding demonstrations
- Testing font rendering and character recognition systems

## Command Line Options

```
positional arguments:
  text                  Text to transform

optional arguments:
  -h, --help            show this help message and exit
  -p PROBABILITY, --probability PROBABILITY
                        Probability of replacing each character (0.0-1.0, default: 1.0)
  -m {random,first}, --mode {random,first}
                        Homoglyph selection mode (default: random)
  --no-case             Do not preserve original case
  --info CHAR           Show homoglyph information for a character
  --list-all            List all available character mappings
```

## License

This project is open source. Feel free to use, modify, and distribute as needed.

## Contributing

Contributions are welcome! You can:
- Add more homoglyph mappings
- Improve the character selection algorithms
- Add new features or output formats
- Fix bugs or improve documentation

## Disclaimer

This tool is intended for educational and research purposes. Please use responsibly and be aware of the potential security implications of homoglyph attacks in real-world applications.
