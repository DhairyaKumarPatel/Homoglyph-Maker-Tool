#!/usr/bin/env python3
"""
Example usage of the Homoglyph Maker Tool
"""

from homoglyph_maker import HomoglyphMaker

def demo():
    """Demonstrate various features of the HomoglyphMaker."""
    
    print("=== Homoglyph Maker Tool Demo ===\n")
    
    maker = HomoglyphMaker()
    test_text = "Hello World 123!"
    
    print(f"Original text: {test_text}")
    print("-" * 50)
    
    # Full transformation
    print("1. Full transformation (random mode):")
    transformed = maker.transform_text(test_text, replace_probability=1.0, mode='random')
    print(f"   Result: {transformed}")
    print()
    
    # Partial transformation
    print("2. Partial transformation (50% probability):")
    transformed = maker.transform_text(test_text, replace_probability=0.5, mode='random')
    print(f"   Result: {transformed}")
    print()
    
    # First available homoglyph
    print("3. Using first available homoglyph:")
    transformed = maker.transform_text(test_text, replace_probability=1.0, mode='first')
    print(f"   Result: {transformed}")
    print()
    
    # Character analysis
    print("4. Character analysis for 'o':")
    homoglyphs = maker.get_homoglyphs('o')
    print(f"   Available homoglyphs: {homoglyphs}")
    print(f"   Unicode codes: {[f'U+{ord(h):04X}' for h in homoglyphs]}")
    print()
    
    # Multiple variations
    print("5. Multiple variations of the same text:")
    for i in range(3):
        transformed = maker.transform_text("python", replace_probability=0.7, mode='random')
        print(f"   Variation {i+1}: {transformed}")
    print()
    
    print("6. Demonstrating visual similarity:")
    original = "example"
    transformed = maker.transform_text(original, replace_probability=1.0, mode='random')
    print(f"   Original:    '{original}'")
    print(f"   Transformed: '{transformed}'")
    print(f"   Look similar? Both contain 7 characters but different Unicode!")
    print()

if __name__ == "__main__":
    demo()
