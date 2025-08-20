#!/usr/bin/env python3
"""
Homoglyph Maker Tool

A simple tool to replace characters in text with visually similar Unicode characters (homoglyphs).
This can be used for creating text variations that look similar but have different Unicode representations.
"""

import random
import argparse
import sys
from typing import Dict, List, Optional

class HomoglyphMaker:
    """A class to handle homoglyph transformations."""
    
    def __init__(self):
        """Initialize the HomoglyphMaker with predefined character mappings."""
        self.homoglyph_map = {
            # Latin letters to similar Unicode characters
            'a': ['а', 'ɑ', 'α', 'ａ'],  # Cyrillic а, Latin ɑ, Greek α, Fullwidth a
            'e': ['е', 'ε', 'ｅ'],        # Cyrillic е, Greek ε, Fullwidth e
            'o': ['о', 'ο', 'σ', 'ο', 'ｏ'], # Cyrillic о, Greek ο, Fullwidth o
            'p': ['р', 'ρ', 'ｐ'],        # Cyrillic р, Greek ρ, Fullwidth p
            'c': ['с', 'ϲ', 'ｃ'],        # Cyrillic с, Greek ϲ, Fullwidth c
            'x': ['х', 'χ', 'ｘ'],        # Cyrillic х, Greek χ, Fullwidth x
            'y': ['у', 'γ', 'ｙ'],        # Cyrillic у, Greek γ, Fullwidth y
            'i': ['і', 'ι', 'ｉ'],        # Cyrillic і, Greek ι, Fullwidth i
            'j': ['ј', 'ϳ', 'ｊ'],        # Cyrillic ј, Greek ϳ, Fullwidth j
            's': ['ѕ', 'σ', 'ｓ'],        # Cyrillic ѕ, Greek σ, Fullwidth s
            'h': ['һ', 'η', 'ｈ'],        # Cyrillic һ, Greek η, Fullwidth h
            'k': ['κ', 'ｋ'],             # Greek κ, Fullwidth k
            'n': ['η', 'ｎ'],             # Greek η, Fullwidth n
            'm': ['м', 'μ', 'ｍ'],        # Cyrillic м, Greek μ, Fullwidth m
            't': ['τ', 'ｔ'],             # Greek τ, Fullwidth t
            'u': ['υ', 'ｕ'],             # Greek υ, Fullwidth u
            'v': ['ν', 'ｖ'],             # Greek ν, Fullwidth v
            'w': ['ω', 'ｗ'],             # Greek ω, Fullwidth w
            'z': ['ζ', 'ｚ'],             # Greek ζ, Fullwidth z
            
            # Numbers
            '0': ['О', 'ο', 'σ', '０'],   # Cyrillic О, Greek letters, Fullwidth 0
            '1': ['Ι', 'ӏ', '１'],        # Greek Ι, Cyrillic ӏ, Fullwidth 1
            '2': ['２'],                  # Fullwidth 2
            '3': ['Ʒ', '３'],             # Latin Ʒ, Fullwidth 3
            '4': ['４'],                  # Fullwidth 4
            '5': ['Ѕ', '５'],             # Cyrillic Ѕ, Fullwidth 5
            '6': ['б', '６'],             # Cyrillic б, Fullwidth 6
            '7': ['７'],                  # Fullwidth 7
            '8': ['８'],                  # Fullwidth 8
            '9': ['９'],                  # Fullwidth 9
            
            # Special characters
            '.': ['．', '․', '‧'],        # Fullwidth period, one dot leader, hyphenation point
            ',': ['，', '‚'],             # Fullwidth comma, single low-9 quotation mark
            ':': ['：', '։'],             # Fullwidth colon, Armenian full stop
            ';': ['；', '︔'],             # Fullwidth semicolon, presentation form semicolon
            '!': ['！', 'ǃ'],             # Fullwidth exclamation, Latin letter retroflex click
            '?': ['？', '՞'],             # Fullwidth question mark, Armenian question mark
            '/': ['／', '⁄'],             # Fullwidth solidus, fraction slash
            '-': ['－', '‐', '‑', '−'],   # Fullwidth hyphen-minus, hyphen, non-breaking hyphen, minus
        }
    
    def get_homoglyphs(self, char: str) -> List[str]:
        """Get all available homoglyphs for a character."""
        return self.homoglyph_map.get(char.lower(), [])
    
    def replace_char(self, char: str, mode: str = 'random') -> str:
        """
        Replace a character with its homoglyph.
        
        Args:
            char: The character to replace
            mode: 'random' for random selection, 'first' for first available homoglyph
            
        Returns:
            The homoglyph character or original character if no homoglyph available
        """
        homoglyphs = self.get_homoglyphs(char)
        if not homoglyphs:
            return char
            
        if mode == 'random':
            return random.choice(homoglyphs)
        elif mode == 'first':
            return homoglyphs[0]
        else:
            return char
    
    def transform_text(self, text: str, 
                      replace_probability: float = 1.0, 
                      mode: str = 'random',
                      preserve_case: bool = True) -> str:
        """
        Transform text by replacing characters with homoglyphs.
        
        Args:
            text: Input text to transform
            replace_probability: Probability (0.0-1.0) of replacing each character
            mode: 'random' or 'first' for homoglyph selection
            preserve_case: Whether to preserve original case
            
        Returns:
            Transformed text with homoglyphs
        """
        result = []
        
        for char in text:
            if random.random() < replace_probability:
                # Try to replace with homoglyph
                replacement = self.replace_char(char, mode)
                
                # Preserve case if requested and possible
                if preserve_case and char.isupper() and replacement.lower() != replacement:
                    replacement = replacement.upper()
                
                result.append(replacement)
            else:
                result.append(char)
        
        return ''.join(result)
    
    def show_character_info(self, char: str) -> None:
        """Display information about a character and its homoglyphs."""
        print(f"Character: '{char}' (U+{ord(char):04X})")
        homoglyphs = self.get_homoglyphs(char)
        
        if homoglyphs:
            print("Available homoglyphs:")
            for i, homoglyph in enumerate(homoglyphs, 1):
                print(f"  {i}. '{homoglyph}' (U+{ord(homoglyph):04X})")
        else:
            print("No homoglyphs available for this character.")
        print()

def main():
    """Main function to handle command line interface."""
    parser = argparse.ArgumentParser(
        description="Transform text using Unicode homoglyphs",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python homoglyph_maker.py "hello world"
  python homoglyph_maker.py "hello" --probability 0.5
  python homoglyph_maker.py "test" --mode first
  python homoglyph_maker.py --info a
        """
    )
    
    parser.add_argument('text', nargs='?', help='Text to transform')
    parser.add_argument('-p', '--probability', type=float, default=1.0,
                       help='Probability of replacing each character (0.0-1.0, default: 1.0)')
    parser.add_argument('-m', '--mode', choices=['random', 'first'], default='random',
                       help='Homoglyph selection mode (default: random)')
    parser.add_argument('--no-case', action='store_true',
                       help='Do not preserve original case')
    parser.add_argument('--info', type=str, metavar='CHAR',
                       help='Show homoglyph information for a character')
    parser.add_argument('--list-all', action='store_true',
                       help='List all available character mappings')
    
    args = parser.parse_args()
    
    maker = HomoglyphMaker()
    
    # Show character info
    if args.info:
        maker.show_character_info(args.info)
        return
    
    # List all mappings
    if args.list_all:
        print("All available character mappings:")
        print("-" * 40)
        for char in sorted(maker.homoglyph_map.keys()):
            maker.show_character_info(char)
        return
    
    # Transform text
    if not args.text:
        print("Error: Please provide text to transform or use --info/--list-all options")
        parser.print_help()
        return
    
    # Validate probability
    if not 0.0 <= args.probability <= 1.0:
        print("Error: Probability must be between 0.0 and 1.0")
        return
    
    # Transform the text
    transformed = maker.transform_text(
        args.text,
        replace_probability=args.probability,
        mode=args.mode,
        preserve_case=not args.no_case
    )
    
    print(f"Original:    {args.text}")
    print(f"Transformed: {transformed}")
    
    # Show character differences
    print("\nCharacter differences:")
    for i, (orig, trans) in enumerate(zip(args.text, transformed)):
        if orig != trans:
            print(f"  Position {i}: '{orig}' (U+{ord(orig):04X}) → '{trans}' (U+{ord(trans):04X})")

if __name__ == "__main__":
    main()
