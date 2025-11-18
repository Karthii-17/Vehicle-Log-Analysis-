#!/usr/bin/env python3
"""
Test script to verify database is cleared when GUI is closed
"""
import sys
import os
import json
import time

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from PyQt6.QtWidgets import QApplication, QTimer
from src.gui.main_window import VehicleLogAnalyzerGUI
from datetime import datetime

def test_database_cleanup():
    """Test that database is cleared when GUI is closed"""
    print("Testing database cleanup on GUI close...")
    
    app = QApplication(sys.argv)
    window = VehicleLogAnalyzerGUI()
    
    # Create some test data in database first
    print("\n1. Creating test database entries...")
    
    # Mock periodicity result
    window.last_periodicity_result = {
        'signal_name': 'TestSignal_Cleanup',
        'signal_unit': 'V',
        'analysis_type': 'periodicity',
        'analysis_text': 'Test analysis for cleanup verification\nThis should be cleared when GUI closes',
        'total_duration': 10.0,
        'total_samples': 1000,
        'mean_period': 0.01,
        'period_std': 0.001,
        'timing_consistency': 'Excellent',
        'mean_frequency': 100.0,
        'timestamp': datetime.now().isoformat()
    }
    
    # Save test data
    try:
        window.save_periodicity_to_db()
        print("✓ Test data saved to database")
    except Exception as e:
        print(f"✗ Failed to save test data: {e}")
        return
    
    # Verify database exists and has data
    db_path = window.db_path
    if os.path.exists(db_path):
        with open(db_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        print(f"✓ Database exists with {len(data)} records")
    else:
        print("✗ Database file not found")
        return
    
    print(f"\n2. Database file location: {os.path.abspath(db_path)}")
    
    # Set up a timer to close the window automatically after a short delay
    def close_window():
        print("\n3. Closing GUI window (simulating user closing)...")
        window.close()
        
    timer = QTimer()
    timer.timeout.connect(close_window)
    timer.setSingleShot(True)
    timer.start(2000)  # Close after 2 seconds
    
    # Show window and run event loop
    window.show()
    app.exec()
    
    # Check if database was cleared after close
    print("\n4. Checking database cleanup...")
    if os.path.exists(db_path):
        print("✗ Database file still exists - cleanup failed")
        # Show remaining content
        with open(db_path, 'r', encoding='utf-8') as f:
            remaining_data = json.load(f)
        print(f"  Remaining records: {len(remaining_data)}")
    else:
        print("✅ Database file successfully removed!")
        print("✅ Database cleanup on GUI close works correctly!")
    
    print("\n" + "="*50)
    print("DATABASE CLEANUP TEST COMPLETED")
    print("="*50)

if __name__ == "__main__":
    test_database_cleanup()