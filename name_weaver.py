#!/usr/bin/env python3
"""
🌟 Name Weaver - Creative Name Generator for Projects

Generate unique, meaningful names for your projects, startups, and bots!

Usage:
    python name_weaver.py                    # Generate random name
    python name_weaver.py --vibe tech        # Tech vibe names
    python name_weaver.py --vibe fun         # Fun names
    python name_weaver.py --vibe serious     # Professional names
    python name_weaver.py --count 5          # Generate 5 names
"""

import random
import sys
import argparse

# Name components
PREFIXES = {
    "tech": ["Code", "Data", "Logic", "Pixel", "Cyber", "Neural", "Cloud", "Byte", "Logic", "Cyber", "System", "Meta", "Quantum", "Auto"],
    "fun": ["Happy", "Sunny", "Jolly", "Bouncy", "Snazzy", "Zippy", "Witty", "Peppy", "Cheery", "Jazzy", "Groovy", "Funky", "Snappy"],
    "serious": ["Prime", "Core", "Nexus", "Vertex", "Axis", "Focus", "Alpha", "Omega", "Titan", "Apex", "Summit", "Pinnacle", "Key"],
    "mysterious": ["Void", "Echo", "Shadow", "Nova", "Prism", "Flux", "Pulse", "Orbit", "Horizon", "Eclipse", "Nebula", "Phantom"]
}

SUFFIXES = {
    "tech": ["Flow", "Hub", "Nest", "Forge", "Lab", "Stack", "Core", "Base", "Node", "Sync", "Grid", "Link", "Net", "Zone"],
    "fun": ["Spark", "Blast", "Wave", "Vibe", "Jump", "Buzz", "Pop", "Zing", "Flare", "Burst", "Glow", "Dazzle"],
    "serious": ["Works", "Systems", "Solutions", "Platform", "Services", "Studio", "Labs", "Group", "Corp", "Tech"],
    "mysterious": ["Core", "Realm", "Verse", "Sphere", "Domain", "Gate", "Portal", "Chamber", "Sanctum", "Void"]
}

def generate_name(vibe="mixed", separator=""):
    """Generate a creative name based on vibe"""
    
    if vibe == "mixed":
        all_vibes = list(PREFIXES.keys())
        vibe = random.choice(all_vibes)
    
    prefix = random.choice(PREFIXES.get(vibe, PREFIXES["tech"]))
    suffix = random.choice(SUFFIXES.get(vibe, SUFFIXES["tech"]))
    
    return f"{prefix}{separator}{suffix}"

def generate_names(count=5, vibe="mixed", separator=""):
    """Generate multiple names"""
    names = []
    seen = set()
    
    for _ in range(count * 3):  # Generate more, then filter uniques
        name = generate_name(vibe, separator)
        if name not in seen:
            seen.add(name)
            names.append(name)
        if len(names) == count:
            break
    
    return names

def main():
    parser = argparse.ArgumentParser(description="🌟 Name Weaver - Creative Name Generator")
    parser.add_argument("--count", type=int, default=3, help="Number of names to generate")
    parser.add_argument("--vibe", type=str, default="mixed", 
                        choices=["tech", "fun", "serious", "mysterious", "mixed"],
                        help="Name vibe: tech, fun, serious, mysterious, or mixed")
    parser.add_argument("--separator", type=str, default="", help="Separator between prefix and suffix")
    
    args = parser.parse_args()
    
    print("🌟 Name Weaver - Creative Name Generator")
    print("=" * 50)
    print(f"🎨 Vibe: {args.vibe}")
    print(f"📊 Generating {args.count} names...\n")
    
    names = generate_names(args.count, args.vibe, args.separator)
    
    for i, name in enumerate(names, 1):
        print(f"  {i}. {name}")
    
    print("\n" + "=" * 50)
    print("✨ Done! Your perfect name is out there...")

if __name__ == "__main__":
    main()
