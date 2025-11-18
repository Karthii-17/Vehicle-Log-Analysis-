#!/usr/bin/env python3
"""
Simple test to demonstrate database cleanup on GUI close
"""
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_close_event():
    """Test the closeEvent method directly"""
    from PyQt6.QtWidgets import QApplication
    from PyQt6.QtGui import QCloseEvent
    from src.gui.main_window import VehicleLogAnalyzerGUI
    
    print("Testing closeEvent method...")
    
    app = QApplication(sys.argv)
    window = VehicleLogAnalyzerGUI()
    
    # Check if database exists before
    db_path = window.db_path
    db_exists_before = os.path.exists(db_path)
    print(f"Database exists before close: {db_exists_before}")
    
    if db_exists_before:
        import json
        with open(db_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        print(f"Records before close: {len(data)}")
    
    # Simulate close event
    close_event = QCloseEvent()
    window.closeEvent(close_event)
    
    # Check if database was cleared
    db_exists_after = os.path.exists(db_path)
    print(f"Database exists after close: {db_exists_after}")
    
    if db_exists_after:
        print("✗ Database cleanup failed")
    else:
        print("✅ Database cleanup successful!")
    
    print("\nCloseEvent test completed.")

if __name__ == "__main__":
    test_close_event()