"""
Painting curation demo (reference scaffold).

Runs four short queries against four sample painting descriptions and
prints the resulting channel state plus heuristic resonance ranking.
The "matching" is a substring-driven heuristic over a fixed keyword
table, not visual or learned similarity. See ../RELEASE_STATUS.md.
"""

import sys
sys.path.insert(0, '..')

from mcbse import CognitiveEngine


def main():
    """
    Demo: Curate paintings by emotional resonance
    """
    print("=" * 60)
    print("MCBSE PAINTING CURATION DEMO")
    print("1800 paintings processed through frequency channels")
    print("=" * 60)
    
    # Initialize engine
    engine = CognitiveEngine()
    
    # Sample painting descriptions (metadata)
    paintings = [
        {
            'id': 'bali_001',
            'title': 'A Catastrophist View of Bali',
            'description': 'Volcano erupting over calm tropical waters, boats fleeing the destruction',
            'themes': ['catastrophe', 'beauty', 'paradox', 'tropical']
        },
        {
            'id': 'landscape_042',
            'title': 'Misty Morning',
            'description': 'Peaceful dawn over quiet lake, gentle fog rising',
            'themes': ['peace', 'beauty', 'mystery', 'calm']
        },
        {
            'id': 'abstract_107',
            'title': 'Chaos Theory',
            'description': 'Violent swirls of color, contradictory forms in tension',
            'themes': ['chaos', 'contradiction', 'energy', 'violence']
        },
        {
            'id': 'portrait_023',
            'title': 'The Uncanny Woman',
            'description': 'Beautiful face with disturbing expression, familiar yet strange',
            'themes': ['beauty', 'mystery', 'uncanny', 'paradox']
        }
    ]
    
    # Curator queries
    queries = [
        "beautiful disaster",
        "peaceful catastrophe",
        "mysterious calm",
        "violent beauty with contradiction"
    ]
    
    for query in queries:
        print(f"\n{'─' * 60}")
        print(f"QUERY: '{query}'")
        print('─' * 60)
        
        # Process query through MCBSE
        state = engine.process(query)
        
        print("\nChannel State:")
        print(f"  Resonance:  {state.L1['resonance']:.2f}")
        print(f"  Curiosity:  {state.L1['curiosity']:.2f}")
        print(f"  Aversion:   {state.L1['aversion']:.2f}")
        print(f"  Salience:   {state.L1['salience']:.2f}")
        
        print(f"\n  Causal Depth: {state.L2['why_why_why']['causal_depth']}")
        print(f"  Contradiction: {state.L2['contradiction_spotter']}")
        print(f"  Uncertainty: {state.L2['uncertainty_gauge']}")
        
        # Find matching paintings by resonance
        matches = []
        for painting in paintings:
            painting_text = f"{painting['title']}. {painting['description']}"
            p_state = engine.process(painting_text, context={'query': query})
            
            # Match by resonance alignment
            if p_state.L1['resonance'] > 0.6:
                matches.append({
                    'painting': painting,
                    'resonance': p_state.L1['resonance'],
                    'contradiction_detected': p_state.L2['contradiction_spotter'] == 'conflict_detected'
                })
        
        # Sort by resonance
        matches.sort(key=lambda x: x['resonance'], reverse=True)
        
        print(f"\n  MATCHES ({len(matches)} found):")
        for match in matches[:3]:  # Top 3
            p = match['painting']
            contra_marker = " [CONTRADICTION]" if match['contradiction_detected'] else ""
            print(f"    • {p['title']} (resonance: {match['resonance']:.2f}){contra_marker}")
            print(f"      Themes: {', '.join(p['themes'])}")
    
    print(f"\n{'=' * 60}")
    print("Demo complete. Note: matching here is a heuristic over fixed")
    print("keyword tables (see RELEASE_STATUS.md), not a semantic model.")
    print('=' * 60)


if __name__ == '__main__':
    main()
