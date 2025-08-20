#!/usr/bin/env python3
"""
Simple tests for the Homoglyph Maker Tool
"""

import sys
import os

# Add the current directory to path to import homoglyph_maker
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from homoglyph_maker import HomoglyphMaker

def test_basic_functionality():
    """Test basic functionality of the HomoglyphMaker."""
    maker = HomoglyphMaker()
    
    # Test 1: Basic character replacement
    print("Test 1: Basic character replacement")
    result = maker.replace_char('a', 'first')
    print(f"   'a' -> '{result}' (should be different from 'a')")
    assert result != 'a', "Character should be replaced"
    assert result in maker.get_homoglyphs('a'), "Result should be a valid homoglyph"
    print("   ✓ PASSED")
    
    # Test 2: Character with no homoglyphs
    print("\nTest 2: Character with no homoglyphs")
    result = maker.replace_char('q', 'first')
    print(f"   'q' -> '{result}' (should remain 'q')")
    assert result == 'q', "Character with no homoglyphs should remain unchanged"
    print("   ✓ PASSED")
    
    # Test 3: Text transformation with 0% probability
    print("\nTest 3: Text transformation with 0% probability")
    original = "hello"
    result = maker.transform_text(original, replace_probability=0.0)
    print(f"   '{original}' -> '{result}' (should be identical)")
    assert result == original, "Text should remain unchanged with 0% probability"
    print("   ✓ PASSED")
    
    # Test 4: Text transformation with 100% probability
    print("\nTest 4: Text transformation with 100% probability")
    original = "aeo"  # Characters that have homoglyphs
    result = maker.transform_text(original, replace_probability=1.0, mode='first')
    print(f"   '{original}' -> '{result}' (should be different)")
    assert result != original, "Text should be transformed with 100% probability"
    print("   ✓ PASSED")
    
    # Test 5: Homoglyph mapping existence
    print("\nTest 5: Homoglyph mapping existence")
    assert len(maker.homoglyph_map) > 0, "Should have homoglyph mappings"
    assert 'a' in maker.homoglyph_map, "Should have mapping for 'a'"
    assert len(maker.get_homoglyphs('a')) > 0, "Should have homoglyphs for 'a'"
    print(f"   Found mappings for {len(maker.homoglyph_map)} characters")
    print("   ✓ PASSED")
    
    print("\n🎉 All tests passed! The Homoglyph Maker Tool is working correctly.")

if __name__ == "__main__":
    test_basic_functionality()
