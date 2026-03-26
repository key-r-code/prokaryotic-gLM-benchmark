"""Generate sequences using the Evo 1.5 8k Base model."""

import argparse
import os

# Third-party imports
# import torch
# import yaml
# from evo import Evo


def parse_args():
    parser = argparse.ArgumentParser(description="Generate sequences with Evo 1.5")
    parser.add_argument("--config", type=str, required=True, help="Path to model config YAML")
    parser.add_argument("--prompt-fasta", type=str, required=True, help="Path to prompt FASTA file")
    parser.add_argument("--output-dir", type=str, required=True, help="Output directory for generated sequences")
    parser.add_argument("--num-sequences", type=int, default=200, help="Number of sequences to generate")
    parser.add_argument("--generation-length", type=int, required=True, help="Length of generated sequences in nucleotides")
    return parser.parse_args()


def main():
    args = parse_args()
    # TODO: Implement Evo 1.5 sequence generation
    # 1. Load model config from YAML
    # 2. Load prompt sequences from FASTA
    # 3. Initialize Evo 1.5 model
    # 4. Generate sequences with specified sampling parameters
    # 5. Save generated sequences to output directory


if __name__ == "__main__":
    main()
