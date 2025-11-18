"""
Main entry point for Vehicle Log Analyzer
Supports both GUI and CLI modes
"""
import sys
import os
import argparse

# Add src to path
src_path = os.path.join(os.path.dirname(__file__), 'src')
if src_path not in sys.path:
    sys.path.insert(0, src_path)


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Vehicle Log Analyzer and Visualizer",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Launch GUI
  python main.py --gui
  
  # Use CLI to list signals
  python main.py --cli list-signals sample.mf4
  
  # Use CLI for periodicity analysis
  python main.py --cli periodicity sample.mf4 --signals "Signal1" --expected-period 0.02
        """
    )
    
    # Mode selection
    mode_group = parser.add_mutually_exclusive_group(required=True)
    mode_group.add_argument('--gui', action='store_true',
                           help='Launch GUI interface')
    mode_group.add_argument('--cli', action='store_true',
                           help='Use CLI interface')
    
    # Parse only known args to allow CLI subcommands
    args, remaining_args = parser.parse_known_args()
    
    if args.gui:
        # Launch GUI
        try:
            from src.gui.main_window import main as gui_main
            gui_main()
        except ImportError as e:
            print(f"Error importing GUI components: {e}")
            print("Make sure PyQt6 is installed: pip install PyQt6")
            sys.exit(1)
        except Exception as e:
            print(f"Error launching GUI: {e}")
            sys.exit(1)
    
    elif args.cli:
        # Launch CLI with remaining arguments
        try:
            from cli.main import main as cli_main
            # Replace sys.argv with remaining args for CLI parser
            original_argv = sys.argv
            sys.argv = ['cli'] + remaining_args
            cli_main()
            sys.argv = original_argv
        except ImportError as e:
            print(f"Error importing CLI components: {e}")
            sys.exit(1)
        except Exception as e:
            print(f"Error in CLI mode: {e}")
            sys.exit(1)


if __name__ == "__main__":
    main()