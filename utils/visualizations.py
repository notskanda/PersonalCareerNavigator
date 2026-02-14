"""
Visualization utilities for the Career Navigator
"""

def create_skill_gap_chart(gap_analysis):
    """
    Create a text-based visualization of skill gaps
    
    Args:
        gap_analysis (dict): Gap analysis from gap_analyzer
    
    Returns:
        str: Formatted text chart
    """
    chart = "## Skill Gap Overview\n\n"
    
    critical_gaps = gap_analysis.get('critical_gaps', [])
    important_gaps = gap_analysis.get('important_gaps', [])
    nice_to_have = gap_analysis.get('nice_to_have_gaps', [])
    
    chart += f"🔴 **Critical Gaps**: {len(critical_gaps)}\n"
    chart += f"🟡 **Important Gaps**: {len(important_gaps)}\n"
    chart += f"🟢 **Nice-to-Have**: {len(nice_to_have)}\n\n"
    
    chart += "### Priority Breakdown:\n\n"
    
    for gap in critical_gaps[:5]:  # Top 5 critical
        skill = gap.get('skill', 'Unknown')
        days = gap.get('estimated_learning_days', '?')
        chart += f"- 🔴 **{skill}** ({days} days)\n"
    
    return chart


def create_learning_tree_mermaid(roadmap):
    """
    Create a Mermaid diagram for the learning tree
    
    Args:
        roadmap (dict): Roadmap from roadmap_generator
    
    Returns:
        str: Mermaid diagram code
    """
    mermaid = "graph TD\n"
    mermaid += "    Start[Current Skills] --> Week1[Week 1: Foundations]\n"
    mermaid += "    Week1 --> Week2[Week 2: Core Skills]\n"
    mermaid += "    Week2 --> Week3[Week 3: Advanced Topics]\n"
    mermaid += "    Week3 --> Week4[Week 4: Capstone Project]\n"
    mermaid += "    Week4 --> Ready[Dream Role Ready!]\n"
    
    # Add specific skills if available
    days = roadmap.get('days', [])
    if len(days) >= 7:
        week1_skill = days[3].get('focus_skill', 'Skills')
        mermaid += f"    Week1 -.-> Skill1[{week1_skill}]\n"
    
    if len(days) >= 14:
        week2_skill = days[10].get('focus_skill', 'Skills')
        mermaid += f"    Week2 -.-> Skill2[{week2_skill}]\n"
    
    # Styling
    mermaid += "\n    classDef current fill:#e1f5ff,stroke:#01579b\n"
    mermaid += "    classDef future fill:#fff9c4,stroke:#f57f17\n"
    mermaid += "    classDef complete fill:#c8e6c9,stroke:#2e7d32\n"
    
    mermaid += "    class Start current\n"
    mermaid += "    class Week1,Week2,Week3,Week4 future\n"
    mermaid += "    class Ready complete\n"
    
    return mermaid


def format_day_card(day_data):
    """
    Format a single day's plan as a card
    
    Args:
        day_data (dict): Single day from roadmap
    
    Returns:
        str: Formatted card HTML/Markdown
    """
    day_num = day_data.get('day_number', '?')
    skill = day_data.get('focus_skill', 'Unknown')
    goal = day_data.get('learning_goal', '')
    
    card = f"### Day {day_num}: {skill}\n\n"
    card += f"**Goal**: {goal}\n\n"
    
    morning = day_data.get('morning_session', {})
    if morning:
        card += "**Morning (Theory)**:\n"
        card += f"- {morning.get('activity', 'Study')}\n"
        resources = morning.get('resources', [])
        if resources:
            card += "  - Resources: " + ", ".join(resources) + "\n"
    
    afternoon = day_data.get('afternoon_session', {})
    if afternoon:
        card += "\n**Afternoon (Practice)**:\n"
        card += f"- {afternoon.get('activity', 'Build')}\n"
    
    checkpoint = day_data.get('checkpoint', '')
    if checkpoint:
        card += f"\n**Checkpoint**: {checkpoint}\n"
    
    return card