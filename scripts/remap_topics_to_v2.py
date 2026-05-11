#!/usr/bin/env python3
"""
Remap golden dataset topics to v2 revised grouping.

Usage:
    python remap_topics_to_v2.py --input golden_dataset.csv --output golden_dataset_v2.csv
    python remap_topics_to_v2.py --validate golden_dataset.csv  # Check alignment
"""

import csv
import json
import sys
from argparse import ArgumentParser


def load_correspondence_map(map_file="data/topic_correspondence_map.json"):
    """Load the topic correspondence mapping."""
    with open(map_file, 'r') as f:
        return json.load(f)


def remap_topic(topic, correspondence_map):
    """Apply remapping rules to a single topic string."""
    if not topic or topic == "NULL":
        return topic

    # Handle base topic (everything before >)
    if '>' in topic:
        base, attribute = topic.split('>', 1)
        base = base.strip()
        attribute = attribute.strip()
    else:
        base = topic.strip()
        attribute = None

    # Apply semantic mappings first
    semantic_mappings = correspondence_map.get('semantic_mappings', {})
    if base in semantic_mappings:
        base = semantic_mappings[base]['maps_to_v2']

    # Reconstruct with attribute if present
    if attribute:
        return f"{base}>{attribute}"
    return base


def remap_csv(input_file, output_file, correspondence_map):
    """Remap topics in a CSV file."""
    remapped_count = 0
    unchanged_count = 0

    with open(input_file, 'r') as infile, open(output_file, 'w', newline='') as outfile:
        reader = csv.DictReader(infile)
        fieldnames = reader.fieldnames or []
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)

        writer.writeheader()
        for row in reader:
            original_topic = row['topic']
            remapped_topic = remap_topic(original_topic, correspondence_map)

            if original_topic != remapped_topic:
                remapped_count += 1
            else:
                unchanged_count += 1

            row['topic'] = remapped_topic
            writer.writerow(row)

    return remapped_count, unchanged_count


def validate_alignment(csv_file, correspondence_map):
    """Check topic alignment between golden dataset and v2."""
    v2_topics = set()

    # Collect all v2 topics
    v2_topics.update(correspondence_map['direct_alignments'].values())
    v2_topics.update(m['maps_to_v2'] for m in correspondence_map['semantic_mappings'].values())
    v2_topics.update(correspondence_map['unresolved_v2_topics']['topics'])

    # Collect topics from CSV
    golden_topics = set()
    with open(csv_file, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            topic = row['topic']
            if topic and topic != 'NULL':
                base = topic.split('>')[0].strip()
                golden_topics.add(base)

    # Find alignment
    direct = correspondence_map['direct_alignments']
    semantic = correspondence_map['semantic_mappings']

    aligned_golden = set(direct.keys()) | set(semantic.keys())
    unaligned = golden_topics - aligned_golden

    print("\n" + "="*80)
    print("TOPIC ALIGNMENT VALIDATION")
    print("="*80)
    print(f"\nGolden dataset unique topics: {len(golden_topics)}")
    print(f"V2 topics: {len(v2_topics)}")
    print(f"Aligned golden topics: {len(aligned_golden)}")
    print(f"Alignment: {len(aligned_golden)}/{len(golden_topics)} = {100*len(aligned_golden)/len(golden_topics):.1f}%")

    if unaligned:
        print(f"\n⚠️  Unaligned topics ({len(unaligned)}):")
        for topic in sorted(unaligned):
            print(f"   - {topic}")
    else:
        print("\n✓ All golden topics are aligned!")

    print("\nV2 topics not in golden:")
    unresolved = correspondence_map['unresolved_v2_topics']['topics']
    for topic in sorted(unresolved):
        print(f"   - {topic}")

    print("\n" + "="*80)


if __name__ == '__main__':
    parser = ArgumentParser(description='Remap golden dataset topics to v2')
    parser.add_argument('--input', help='Input CSV file')
    parser.add_argument('--output', help='Output CSV file (for remapping)')
    parser.add_argument('--validate', help='Validate alignment without remapping')
    parser.add_argument('--map', default='data/topic_correspondence_map.json',
                       help='Path to correspondence map JSON')

    args = parser.parse_args()

    try:
        correspondence_map = load_correspondence_map(args.map)
    except FileNotFoundError:
        print(f"Error: Could not find {args.map}")
        sys.exit(1)

    if args.validate:
        validate_alignment(args.validate, correspondence_map)
    elif args.input and args.output:
        print(f"Remapping {args.input} to {args.output}...")
        remapped, unchanged = remap_csv(args.input, args.output, correspondence_map)
        print(f"Done! Remapped {remapped} topics, {unchanged} unchanged.")
        print(f"Output written to {args.output}")
    else:
        parser.print_help()
