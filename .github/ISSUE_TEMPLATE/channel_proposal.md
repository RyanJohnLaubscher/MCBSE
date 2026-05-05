---
name: New Channel Proposal
about: Propose a new L2 or L3 channel for MCBSE
title: '[CHANNEL] '
labels: enhancement, architecture
assignees: ''
---

**Channel Name**
Proposed name following MCBSE conventions (snake_case, descriptive)

**Channel Layer**
- [ ] L2: Specialist
- [ ] L3: Meta-Cognitive

**Function**
Clear description of what this channel would compute or detect.

**Biological/Semiotic Motivation**
What biological or semiotic process does this channel model?

**Input**
What data does this channel process?

**Output**
What does this channel return? Include type and structure.

**Example Usage**
```python
# How would this channel be used?
state = engine.process("example input")
result = state.L2['proposed_channel']
# Expected: {...}
```

**Cross-Channel Interactions**
How does this channel interact with existing channels?

**Implementation Notes**
Any thoughts on implementation approach.

**References**
Academic papers, biological sources, or prior art that support this channel.