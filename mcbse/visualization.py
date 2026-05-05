"""
MCBSE Visualization Tools

Real-time and static visualization of channel states
"""

import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.patches import Rectangle
import numpy as np
from typing import Dict, List, Optional
from collections import deque


class ChannelVisualizer:
    """Visualize MCBSE channel states"""
    
    def __init__(self, history_length: int = 100):
        self.history_length = history_length
        self.history = {
            'resonance': deque(maxlen=history_length),
            'curiosity': deque(maxlen=history_length),
            'aversion': deque(maxlen=history_length),
            'salience': deque(maxlen=history_length)
        }
    
    def update(self, state):
        """Record new state"""
        for channel in self.history:
            if channel in state.L1:
                self.history[channel].append(state.L1[channel])
    
    def plot_current(self, state, save_path: Optional[str] = None):
        """Plot current channel state"""
        fig, axes = plt.subplots(2, 2, figsize=(12, 10))
        
        # L1 bars
        ax = axes[0, 0]
        channels = list(state.L1.keys())
        values = [state.L1[c] for c in channels]
        colors = ['green', 'blue', 'red', 'orange']
        bars = ax.bar(channels, values, color=colors, alpha=0.7)
        ax.set_ylim(0, 1)
        ax.set_title('L1 Core Affect')
        ax.set_ylabel('Frequency Amplitude')
        
        # Add value labels
        for bar, val in zip(bars, values):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{val:.2f}', ha='center', va='bottom')
        
        # L2 uncertainty gauge
        ax = axes[0, 1]
        confidence = state.L2['uncertainty_gauge']['confidence']
        entropy = state.L2['uncertainty_gauge']['entropy']
        
        ax.bar(['Confidence', 'Entropy'], [confidence, entropy],
               color=['purple', 'gray'], alpha=0.7)
        ax.set_ylim(0, 1)
        ax.set_title('L2 Uncertainty Gauge')
        ax.axhline(y=0.5, color='red', linestyle='--', alpha=0.5)
        
        # L3 invariants
        ax = axes[1, 0]
        stability = state.L3['invariant_tracker'].get('stability', 0)
        invariant = state.L3['invariant_tracker'].get('invariant', 'none')
        
        ax.bar(['Stability'], [stability], color='teal', alpha=0.7)
        ax.set_ylim(0, 1)
        ax.set_title(f'L3 Invariant: {invariant}')
        
        # History trace
        ax = axes[1, 1]
        for channel, data in self.history.items():
            if len(data) > 0:
                ax.plot(list(data), label=channel, alpha=0.7)
        ax.set_xlim(0, self.history_length)
        ax.set_ylim(0, 1)
        ax.set_title('Channel History')
        ax.legend()
        ax.set_xlabel('Time Step')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=150, bbox_inches='tight')
        else:
            plt.show()
        
        plt.close()
    
    def create_animation(self, states: List, save_path: str):
        """Create animated channel visualization"""
        fig, axes = plt.subplots(2, 2, figsize=(12, 10))
        
        def animate(frame):
            state = states[frame]
            
            # Clear axes
            for ax in axes.flat:
                ax.clear()
            
            # L1 bars
            channels = list(state.L1.keys())
            values = [state.L1[c] for c in channels]
            colors = ['green', 'blue', 'red', 'orange']
            axes[0, 0].bar(channels, values, color=colors, alpha=0.7)
            axes[0, 0].set_ylim(0, 1)
            axes[0, 0].set_title(f'L1 Core Affect (Frame {frame})')
            
            # L2
            confidence = state.L2['uncertainty_gauge']['confidence']
            axes[0, 1].bar(['Confidence'], [confidence], color='purple', alpha=0.7)
            axes[0, 1].set_ylim(0, 1)
            axes[0, 1].set_title('L2 Uncertainty')
            
            # L3
            stability = state.L3['invariant_tracker'].get('stability', 0)
            axes[1, 0].bar(['Stability'], [stability], color='teal', alpha=0.7)
            axes[1, 0].set_ylim(0, 1)
            axes[1, 0].set_title('L3 Stability')
            
            # History up to current frame
            for channel in ['resonance', 'curiosity']:
                data = [s.L1[channel] for s in states[:frame+1]]
                axes[1, 1].plot(data, label=channel, alpha=0.7)
            axes[1, 1].set_ylim(0, 1)
            axes[1, 1].set_title('Trace')
            axes[1, 1].legend()
        
        anim = animation.FuncAnimation(fig, animate, frames=len(states), interval=200)
        anim.save(save_path, writer='pillow')
        plt.close()


class ResonanceGraph:
    """Visualize resonance networks"""
    
    def __init__(self):
        self.connections = []
    
    def add_connection(self, node_a: str, node_b: str, resonance: float):
        """Add resonance connection between nodes"""
        self.connections.append({
            'source': node_a,
            'target': node_b,
            'resonance': resonance
        })
    
    def plot_network(self, save_path: Optional[str] = None):
        """Plot resonance network"""
        import networkx as nx
        
        G = nx.Graph()
        
        for conn in self.connections:
            G.add_edge(conn['source'], conn['target'],
                      weight=conn['resonance'])
        
        pos = nx.spring_layout(G)
        
        plt.figure(figsize=(12, 8))
        
        # Draw nodes
        nx.draw_networkx_nodes(G, pos, node_color='lightblue',
                              node_size=500, alpha=0.9)
        
        # Draw edges with width based on resonance
        edges = G.edges()
        weights = [G[u][v]['weight'] * 5 for u, v in edges]
        nx.draw_networkx_edges(G, pos, width=weights, alpha=0.5)
        
        # Labels
        nx.draw_networkx_labels(G, pos, font_size=10)
        
        plt.title('MCBSE Resonance Network')
        plt.axis('off')
        
        if save_path:
            plt.savefig(save_path, dpi=150, bbox_inches='tight')
        else:
            plt.show()
        
        plt.close()
