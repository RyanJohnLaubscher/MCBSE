"""
MCBSE Command Line Interface

Direct command-line access to MCBSE engine
"""

import argparse
import json
import sys
from pathlib import Path

from .engine import CognitiveEngine


def main():
    """MCBSE CLI entry point"""
    parser = argparse.ArgumentParser(
        prog='mcbse',
        description='Multi-Channel Biosemiotic Engine - Command Line Interface',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  mcbse process "The volcano erupted beautifully"
  mcbse process -f input.txt --json
  mcbse report
  mcbse demo
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Commands')
    
    # Process command
    process_parser = subparsers.add_parser('process', help='Process input through MCBSE')
    process_parser.add_argument('input', nargs='?', help='Input text to process')
    process_parser.add_argument('-f', '--file', help='Read input from file')
    process_parser.add_argument('--json', action='store_true', help='Output as JSON')
    process_parser.add_argument('-c', '--context', help='Context JSON file')
    
    # Report command
    report_parser = subparsers.add_parser('report', help='Show channel report')
    report_parser.add_argument('--history', type=int, default=1, help='Show last N states')
    
    # Demo command (self-contained; does not import from examples/)
    demo_parser = subparsers.add_parser('demo', help='Run a small built-in demo')
    
    # Config command
    config_parser = subparsers.add_parser('config', help='Show/edit configuration')
    config_parser.add_argument('--show', action='store_true', help='Show current config')
    
    # Version
    parser.add_argument('--version', action='version', version='%(prog)s 0.1.0')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    # Initialize engine
    engine = CognitiveEngine()
    
    if args.command == 'process':
        cmd_process(args, engine)
    elif args.command == 'report':
        cmd_report(args, engine)
    elif args.command == 'demo':
        cmd_demo(args)
    elif args.command == 'config':
        cmd_config(args)


def cmd_process(args, engine):
    """Process command implementation"""
    # Get input
    if args.file:
        with open(args.file, 'r') as f:
            input_text = f.read()
    elif args.input:
        input_text = args.input
    else:
        # Read from stdin
        input_text = sys.stdin.read()
    
    if not input_text.strip():
        print("Error: No input provided", file=sys.stderr)
        sys.exit(1)
    
    # Get context
    context = None
    if args.context:
        with open(args.context, 'r') as f:
            context = json.load(f)
    
    # Process
    state = engine.process(input_text, context)
    
    # Output
    if args.json:
        output = {
            'L1': state.L1,
            'L2': state.L2,
            'L3': state.L3,
            'timestamp': state.timestamp
        }
        print(json.dumps(output, indent=2))
    else:
        print(engine.get_channel_report())


def cmd_report(args, engine):
    """Report command implementation"""
    print(engine.get_channel_report())


def cmd_demo(args):
    """
    Self-contained demo. Runs three short inputs through the engine and
    prints the resulting channel state. No external example files.
    """
    engine = CognitiveEngine()
    samples = [
        "The beautiful volcano erupted in catastrophic destruction",
        "A peaceful morning over a quiet lake",
        "It was both calm and chaotic at once",
    ]
    print("MCBSE reference scaffold - channel state demo")
    print("(channels are heuristic; see RELEASE_STATUS.md)")
    print("-" * 60)
    for s in samples:
        state = engine.process(s)
        print(f"\n>>> {s}")
        print(f"  L1.resonance         = {state.L1['resonance']:.3f}")
        print(f"  L1.curiosity         = {state.L1['curiosity']:.3f}")
        print(f"  L1.salience          = {state.L1['salience']:.3f}")
        print(f"  L2.contradiction     = {state.L2['contradiction_spotter']}")
        print(f"  L2.uncertainty.conf  = {state.L2['uncertainty_gauge']['confidence']:.3f}")
        print(f"  L3.invariant         = {state.L3['invariant_tracker'].get('invariant')}")


def cmd_config(args):
    """Config command implementation"""
    config = {
        'eigenfrequencies': {
            'catastrophe': 0.9,
            'beauty': 0.85,
            'contradiction': 0.8,
            'mystery': 0.75,
            'novelty': 0.7,
            'familiarity': 0.6
        },
        'decay_rates': {
            'curiosity': 0.15,
            'resonance': 0.05,
            'aversion': 0.08,
            'salience': 0.10
        },
        'modulation_weights': {
            'resonance_amplifies_salience': 0.3,
            'aversion_suppresses_curiosity': 0.5
        }
    }
    
    if args.show:
        print(json.dumps(config, indent=2))
    else:
        print("MCBSE Configuration")
        print("=" * 50)
        print(f"Eigenfrequencies: {len(config['eigenfrequencies'])} defined")
        print(f"Decay rates: {len(config['decay_rates'])} channels")
        print(f"Modulation weights: {len(config['modulation_weights'])} rules")
        print("\nUse --show for full configuration")


if __name__ == '__main__':
    main()
