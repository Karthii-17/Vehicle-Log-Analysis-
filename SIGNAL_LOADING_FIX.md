# Signal Loading / Filtering Fix

## What Was Wrong
The GUI was displaying signals that were not present in the currently loaded file. This happened because:
- `browse_file()` used the threaded `load_file()` path which relies on parser-provided signals that might persist or include channels not relevant to CSV/ASC files.
- Batch + asynchronous population via `QTimer.singleShot` introduced race conditions and occasional duplication.
- Timestamp columns and generic time columns were treated as signals.

## Fixes Applied (in `src/gui/main_window.py`)
1. Switched `browse_file()` to always call `load_file_simple()` for consistent, synchronous parsing.
2. In `load_signals_enhanced()`:
   - Signals now derived strictly from actual dataframe columns.
   - Excludes any column ending with `_timestamp` and common time markers (`timestamp`, `time`).
   - Removed asynchronous QTimer calls; population happens immediately to avoid stale/duplicate lists.
3. Simplified `populate_signal_list()`:
   - Removed batch loading and progress placeholder logic.
   - Ensures full clear before repopulation; only real signals from the current file are shown.
4. Simplified `populate_signal_combos()`:
   - Removed signal count limiting and notes.
   - Populates every combo directly and only with signals from the current file.
5. Removed `_populate_signals_batch()` method entirely (no longer needed).

## Result
- Signal list now shows ONLY columns actually present in the loaded file.
- No duplicate or phantom signals.
- Filtering (search box) continues to work correctly (`item.setHidden(True/False)` logic unchanged).
- Timestamp/time columns are excluded from display.
 - Large MDF/MF4 or big CSV files (>25MB) now load asynchronously to keep GUI responsive.
 - Large MDF/MF4 files now use a fast header-only path (skip full data loading) for near-instant signal listing.
 - Mixed MDF strategy: small files parsed for full DataFrame columns; large files use filtered channel enumeration (excluding empty/time/meta channels) to avoid showing unwanted signals while staying fast.

## How To Verify
1. Place a test file in `examples/` (e.g. `test_signals.csv`).
2. Launch GUI:
   ```powershell
   python main.py --gui
   ```
3. Browse and select `test_signals.csv`.
4. Confirm that the signal list matches exactly the non-time columns of the file.
5. Type partial names in the search box and verify that only matching signals toggle visibility.

## Notes
- MDF/MF4 files still work; signals are extracted from their actual channels via enhanced parsing path.
- If future support for extremely large (>5000) channel files is needed, a safe batch approach can be reintroduced after adding strict de-duplication and state clearing.
 - Async threshold currently set to 25MB or any `.mdf` / `.mf4` extension; adjust `LARGE_SIZE_THRESHOLD` in `browse_file()` if needed.
 - For MDF/MF4 >25MB the code returns an empty DataFrame with columns only; full samples are fetched lazily when a signal is analyzed.
 - Adjust `LARGE_MDF_THRESHOLD` inside `_parse_mf4` for different performance trade-offs.
 - MDFParser now filters channels: skips time/meta entries and those without sample data to prevent phantom signals.
 - Fast path optimization: for MDF/MF4 files >25MB or >2000 channels, sample validation is skipped to avoid long load times; only metadata is used to list signals.

## Next Suggestions (Optional)
- Add a small status label showing count of currently visible (filtered) vs total signals.
- Cache a per-file signature to avoid re-parsing when reopening the same file.
- Provide an option to include/exclude timestamp in list if desired for advanced workflows.

All changes were focused and isolated—no unrelated logic altered.
