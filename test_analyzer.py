"""
Test script for Vehicle Log Analyzer
Creates synthetic test data and demonstrates all features
"""
import sys
import os
sys.path.insert(0, 'src')

import numpy as np
from parsers.base_parser import SignalInfo, SignalData
from analysis.periodicity import PeriodicityAnalyzer
from analysis.edt_eht import EDTEHTAnalyzer
from analysis.comparison import SignalComparator


def create_test_signal_data():
    """Create synthetic test data for demonstration"""
    print("Creating synthetic test data...")
    
    # Create timestamp-based signal with some jitter
    duration = 10.0  # 10 seconds
    expected_period = 0.02  # 20ms
    
    timestamps = []
    current_time = 0.0
    
    # Add some realistic jitter
    np.random.seed(42)  # For reproducible results
    
    while current_time < duration:
        # Add small random jitter (±0.5ms)
        jitter = np.random.uniform(-0.0005, 0.0005)
        current_time += expected_period + jitter
        timestamps.append(current_time)
    
    timestamps = np.array(timestamps)
    values = np.sin(2 * np.pi * 0.5 * timestamps)  # 0.5 Hz sine wave
    
    signal_info = SignalInfo("Test_TimeStamp_Signal", "s", "CAN", "bus")
    return SignalData(timestamps, values, signal_info)


def create_error_fault_signals():
    """Create synthetic error and fault signals for EDT/EHT testing"""
    print("Creating error/fault test signals...")
    
    duration = 20.0
    dt = 0.001  # 1ms sampling
    timestamps = np.arange(0, duration, dt)
    
    # Error signal: goes to 0 (error state) at certain times
    error_values = np.ones(len(timestamps))
    
    # Create error events at t=2s, t=8s, t=15s
    error_times = [2.0, 8.0, 15.0]
    error_durations = [1.0, 0.5, 2.0]  # Duration of each error
    
    for error_time, error_duration in zip(error_times, error_durations):
        start_idx = int(error_time / dt)
        end_idx = int((error_time + error_duration) / dt)
        if end_idx < len(error_values):
            error_values[start_idx:end_idx] = 0
    
    # Fault signal: goes to 47 (fault active) shortly after error detection
    fault_values = np.zeros(len(timestamps))
    
    for error_time, error_duration in zip(error_times, error_durations):
        # Fault detection delay: 0.1s after error start
        fault_start_time = error_time + 0.1
        # Fault healing delay: 0.2s after error end
        fault_end_time = error_time + error_duration + 0.2
        
        start_idx = int(fault_start_time / dt)
        end_idx = int(fault_end_time / dt)
        if end_idx < len(fault_values):
            fault_values[start_idx:end_idx] = 47
    
    error_info = SignalInfo("CRC_STRG_10_P", "", "CAN", "bus")
    fault_info = SignalInfo("Dem_AllEventsStatusByte", "", "CAN", "bus")
    
    error_data = SignalData(timestamps, error_values, error_info)
    fault_data = SignalData(timestamps, fault_values, fault_info)
    
    return error_data, fault_data


def create_comparison_signals():
    """Create XCP and Bus signals for comparison testing"""
    print("Creating XCP/Bus comparison signals...")
    
    duration = 5.0
    dt = 0.01
    timestamps = np.arange(0, duration, dt)
    
    # XCP signal (software variable)
    xcp_values = np.ones(len(timestamps))
    # Engine start request: active from t=1s to t=4s
    start_idx = int(1.0 / dt)
    end_idx = int(4.0 / dt)
    xcp_values[start_idx:end_idx] = 1
    
    # Bus signal (with slight delay and noise)
    bus_values = np.zeros(len(timestamps))
    # Slight delay (50ms) and some noise
    delay_samples = int(0.05 / dt)
    bus_start_idx = start_idx + delay_samples
    bus_end_idx = end_idx + delay_samples
    if bus_end_idx < len(bus_values):
        bus_values[bus_start_idx:bus_end_idx] = 1
    
    # Add some noise to bus signal
    noise = np.random.normal(0, 0.05, len(bus_values))
    bus_values = bus_values + noise
    
    xcp_info = SignalInfo("locEngineStartRequestState_en", "", "XCP", "xcp")
    bus_info = SignalInfo("FuSa_EngineStartRequestState", "", "CAN", "bus")
    
    xcp_data = SignalData(timestamps, xcp_values, xcp_info)
    bus_data = SignalData(timestamps, bus_values, bus_info)
    
    return xcp_data, bus_data


def test_periodicity_analysis():
    """Test periodicity analysis functionality"""
    print("\\n" + "="*60)
    print("TESTING PERIODICITY ANALYSIS")
    print("="*60)
    
    signal_data = create_test_signal_data()
    analyzer = PeriodicityAnalyzer(tolerance_percentage=10.0)
    
    result = analyzer.analyze_signal_periodicity(signal_data, 0.02)
    
    print(f"Signal: {result.signal_name}")
    print(f"Status: {result.status}")
    print(f"Expected Period: {result.expected_period:.6f}s")
    print(f"Actual Mean Period: {result.actual_mean_period:.6f}s")
    print(f"Jitter: {result.jitter_percentage:.2f}%")
    print(f"Pass Rate: {result.pass_rate:.1f}%")
    print(f"Total Samples: {result.total_samples}")
    
    return result


def test_edt_eht_analysis():
    """Test EDT/EHT analysis functionality"""
    print("\\n" + "="*60)
    print("TESTING EDT/EHT ANALYSIS")
    print("="*60)
    
    error_data, fault_data = create_error_fault_signals()
    analyzer = EDTEHTAnalyzer()
    
    result = analyzer.analyze_edt_eht(
        error_data, fault_data, 
        error_trigger_value=0, 
        fault_active_value=47
    )
    
    print(f"Error Signal: {result.error_signal_name}")
    print(f"Fault Signal: {result.fault_signal_name}")
    print(f"Status: {result.status}")
    print(f"Total Error Events: {result.total_error_events}")
    print(f"Detection Rate: {result.detection_rate:.1f}%")
    print(f"Healing Rate: {result.healing_rate:.1f}%")
    
    if result.mean_edt:
        print(f"Mean EDT: {result.mean_edt:.6f}s")
    if result.mean_eht:
        print(f"Mean EHT: {result.mean_eht:.6f}s")
    
    print(f"\\nFirst {min(3, len(result.events))} Events:")
    for i, event in enumerate(result.events[:3]):
        print(f"  Event {i+1}:")
        print(f"    Error Start: {event.error_start_time:.3f}s")
        if event.edt:
            print(f"    EDT: {event.edt:.6f}s")
        if event.eht:
            print(f"    EHT: {event.eht:.6f}s")
    
    return result


def test_signal_comparison():
    """Test signal comparison functionality"""
    print("\\n" + "="*60)
    print("TESTING SIGNAL COMPARISON")
    print("="*60)
    
    xcp_data, bus_data = create_comparison_signals()
    comparator = SignalComparator()
    
    result = comparator.compare_signals(xcp_data, bus_data)
    
    print(f"XCP Signal: {result.signal1_name}")
    print(f"Bus Signal: {result.signal2_name}")
    print(f"Status: {result.status}")
    print(f"Correlation: {result.correlation:.4f}")
    print(f"Similarity Score: {result.similarity_score:.1f}%")
    print(f"Time Offset: {result.time_offset:.6f}s")
    print(f"RMSE: {result.rmse:.6f}")
    
    return result


def main():
    """Run all tests"""
    print("Vehicle Log Analyzer - Test Suite")
    print("="*60)
    print("This script demonstrates all core functionality with synthetic data")
    
    try:
        # Test periodicity analysis
        periodicity_result = test_periodicity_analysis()
        
        # Test EDT/EHT analysis
        edt_eht_result = test_edt_eht_analysis()
        
        # Test signal comparison
        comparison_result = test_signal_comparison()
        
        print("\\n" + "="*60)
        print("ALL TESTS COMPLETED SUCCESSFULLY!")
        print("="*60)
        print("\\nSummary:")
        print(f"- Periodicity Analysis: {periodicity_result.status}")
        print(f"- EDT/EHT Analysis: {edt_eht_result.status}")
        print(f"- Signal Comparison: {comparison_result.status}")
        
        print("\\nThe Vehicle Log Analyzer is ready for use!")
        print("\\nUsage:")
        print("- GUI mode: python main.py --gui")
        print("- CLI mode: python main.py --cli <command> <args>")
        
    except Exception as e:
        print(f"\\nTest failed with error: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)