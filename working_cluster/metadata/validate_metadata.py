#!/usr/bin/env python3
"""
Validate all metadata files against the schema.

Usage:
    python3 validate_metadata.py                 # Validate all files
    python3 validate_metadata.py <filename>      # Validate specific file
"""

import json
import sys
from pathlib import Path

from models import load_metadata, validate_metadata, ClusterMetadataFile


def validate_single_file(file_path: Path) -> tuple[bool, str, dict]:
    """Validate a single metadata file."""
    is_valid, message = validate_metadata(str(file_path))

    details = {}
    if is_valid:
        try:
            metadata = load_metadata(str(file_path))
            details = {
                "cluster": metadata.cluster.name,
                "topics_count": len(metadata.topics),
                "topic_names": [t.name for t in metadata.topics],
                "ambiguities": len(metadata.cluster.ambiguities or []),
            }
        except Exception as e:
            return False, f"✗ Error loading metadata: {str(e)}", {}

    return is_valid, message, details


def main():
    """Main validation function."""
    metadata_dir = Path(__file__).parent
    json_files = sorted(metadata_dir.glob("*.json"))

    # Filter out schema.json itself
    metadata_files = [f for f in json_files if f.name != "schema.json"]

    if not metadata_files:
        print("✗ No metadata files found")
        return 1

    print("="*80)
    print("METADATA VALIDATION REPORT")
    print("="*80)

    results = []
    all_valid = True

    for file_path in metadata_files:
        is_valid, message, details = validate_single_file(file_path)
        results.append((file_path.name, is_valid, message, details))
        all_valid = all_valid and is_valid

        # Print result
        status = "✓" if is_valid else "✗"
        print(f"\n{status} {file_path.name}")
        print(f"  {message}")

        if details:
            print(f"  Cluster: {details.get('cluster', 'N/A')}")
            print(f"  Topics: {details.get('topics_count', 0)}")
            if details.get('ambiguities', 0) > 0:
                print(f"  Ambiguities: {details['ambiguities']}")

    # Summary
    print("\n" + "="*80)
    print("SUMMARY")
    print("="*80)

    valid_count = sum(1 for _, is_valid, _, _ in results if is_valid)
    total_count = len(results)

    print(f"Files validated: {valid_count}/{total_count}")

    if all_valid:
        print("\n✓ All metadata files are valid!")

        # Print metadata overview
        print("\n" + "="*80)
        print("METADATA OVERVIEW")
        print("="*80)

        total_topics = 0
        for file_name, _, _, details in results:
            if details:
                cluster = details.get('cluster', 'Unknown')
                topics = details.get('topics_count', 0)
                total_topics += topics
                print(f"{cluster:30} | {topics} topics")

        print(f"\n{'TOTAL':30} | {total_topics} topics across {total_count} clusters")
        return 0
    else:
        print("\n✗ Some metadata files have errors. See details above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
