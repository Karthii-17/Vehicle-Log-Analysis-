#!/usr/bin/env python3
"""
Quick demo of Vehicle Log Analyzer functionality
"""
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

print("🚗 VEHICLE LOG ANALYZER - HACKATHON DEMO")
print("=" * 60)

try:
    # Test analysis modules
    from analysis import PeriodicityAnalyzer, EDTEHTAnalyzer, SignalComparator
    print("✅ Analysis modules loaded successfully")
    
    # Test parser modules  
    from parsers import get_supported_extensions
    print("✅ Parser modules loaded successfully")
    
    # Test utility modules
    from utils import SignalPlotter, ReportGenerator
    print("✅ Utility modules loaded successfully")
    
    print("\n🎯 SUPPORTED FEATURES:")
    print("  • MDF/MF4 file parsing (CAN/Ethernet/LIN/FlexRay)")
    print("  • XCP + Bus signal analysis") 
    print("  • Periodicity validation")
    print("  • EDT/EHT error detection timing")
    print("  • Signal comparison and correlation")
    print("  • HTML report generation")
    print("  • Interactive plotting")
    
    print(f"\n📁 SUPPORTED FILE FORMATS: {', '.join(get_supported_extensions())}")
    
    print("\n🚀 READY FOR HACKATHON!")
    print("\nUSAGE:")
    print("  GUI Mode:  python main.py --gui  (requires PyQt6)")
    print("  CLI Mode:  python main.py --cli <subcommand>") 
    print("  Test Mode: python test_scenarios.py")
    
    print("\nDEMO COMPLETE - All systems operational! 🎉")
    
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Check that all dependencies are installed")
except Exception as e:
    print(f"❌ Error: {e}")