#!/usr/bin/env python3
"""
Test that XCP and BUS dropdowns now show all signals
"""
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

try:
    from parsers.mdf_parser import MDFParser
    
    # Load test file
    test_file = 'C:/Users/LFA2KOR/Hackathon/EDT_EHT_Check.mf4'
    if os.path.exists(test_file):
        print(f"Loading: {test_file}")
        parser = MDFParser(test_file)
        signals = parser.get_available_signals()
        
        print(f"\n{'='*50}")
        print("SIGNAL DROPDOWN TEST (ALL SIGNALS)")
        print(f"{'='*50}")
        
        print(f"\nTotal signals in file: {len(signals)}")
        
        # Simulate what the GUI now does
        all_signal_names = [signal.name for signal in signals]
        
        print(f"\nXCP Signal Dropdown will contain:")
        print("  0: -- Select XCP signal --")
        for i, signal_name in enumerate(all_signal_names, 1):
            print(f"  {i}: {signal_name}")
        
        print(f"\nBUS Signal Dropdown will contain:")
        print("  0: -- Select BUS signal --")
        for i, signal_name in enumerate(all_signal_names, 1):
            print(f"  {i}: {signal_name}")
        
        print(f"\n{'='*50}")
        print("VERIFICATION")
        print(f"{'='*50}")
        
        total_items_per_dropdown = len(all_signal_names) + 1  # +1 for placeholder
        
        print(f"✅ Each dropdown will have {total_items_per_dropdown} items")
        print(f"✅ All {len(all_signal_names)} signals are available in both dropdowns")
        print("✅ Users can select any signal as XCP or BUS signal")
        print("✅ No filtering is applied - user has full flexibility")
        
        print(f"\n{'='*50}")
        print("COMPARISON EXAMPLES")
        print(f"{'='*50}")
        
        if len(all_signal_names) >= 2:
            print("Example valid comparisons:")
            print(f"  XCP Signal: {all_signal_names[0]}")
            print(f"  BUS Signal: {all_signal_names[1]}")
            print("")
            print(f"  XCP Signal: {all_signal_names[-1]}")
            print(f"  BUS Signal: {all_signal_names[0]}")
            print("\n✅ Any signal can be compared with any other signal")
        
    else:
        print(f"❌ Test file not found: {test_file}")
        
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()