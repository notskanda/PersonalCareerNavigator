# 🚀 Personal Career Navigator

## An Agentic AI Career Co-Pilot

### What Makes This Agentic?

This is **not a chatbot**. It's an autonomous agent that:

1. **Multi-step Reasoning**: Chains analysis → gap detection → personalized planning
2. **Autonomous Decision-Making**: Prioritizes skills without human input at each step
3. **Adaptive Design**: Roadmap evolves based on user progress and market changes

### The Problem

Students face:
- Generic, one-size-fits-all career advice
- Static skill roadmaps that don't adapt
- No clear path from current skills → dream job
- Overwhelming amount of learning resources

### The Solution

An AI agent that:
- ✅ Analyzes your GitHub, LinkedIn, or resume
- ✅ Understands requirements of your "dream role"
- ✅ Identifies concrete skill gaps (technical + soft skills)
- ✅ Generates adaptive 30-day learning roadmap
- ✅ Curates real projects, resources, and checkpoints

---

## 🏗️ Architecture

### Agent Workflow:
```
INPUT → EXTRACT → ANALYZE → REASON → PLAN → OUTPUT
  ↓        ↓         ↓         ↓       ↓       ↓
Resume  Skills   Job Reqs   Gaps   Roadmap  Learning
                                            Tree
```

### Multi-Step Reasoning Chain:

1. **Skills Extraction Agent**: Parses resume/profile → extracts technical & soft skills
2. **Role Analysis Agent**: Queries job market data → identifies dream role requirements
3. **Gap Analysis Agent**: Compares current vs required → prioritizes learning needs
4. **Roadmap Generation Agent**: Creates day-by-day adaptive plan → curates resources

### Why This is Truly Agentic:

- **Autonomous Goal Pursuit**: Agent independently determines what skills matter most
- **Multi-Agent Coordination**: Different specialized agents collaborate
- **Reasoning Transparency**: Shows its thinking at each step
- **Adaptive Behavior**: Re-plans when user progress changes

---

## 🚀 Quick Start

### Installation
```bash
# Clone the repo
git clone <your-repo>
cd career-navigator

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Add your API key to .env
echo "ANTHROPIC_API_KEY=your_key_here" > .env
```

### Run the App
```bash
streamlit run app.py
```

### Demo Flow

1. **Paste your resume** in the sidebar
2. **Select dream role** (AI Engineer, Full Stack Dev, etc.)
3. **Click "Analyze & Generate Plan"**
4. Watch the agent:
   - Extract your skills
   - Compare against job requirements
   - Identify critical gaps
   - Generate personalized 30-day roadmap

---

## 🎯 Key Features

### 1. Skills Extraction
- Parses resume text using Claude AI
- Categorizes technical vs non-technical skills
- Identifies experience level

### 2. Intelligent Gap Analysis
- Multi-step reasoning to prioritize gaps
- Considers: market demand, prerequisite skills, learning time
- Separates critical vs nice-to-have skills

### 3. Adaptive 30-Day Roadmap
- Day-by-day learning plan
- Real resources (courses, projects, docs)
- Checkpoints to verify progress
- Adapts based on completion

### 4. Resource Curation
- Curated courses from top platforms
- Hands-on project suggestions
- Official documentation links
- Community learning paths

---

## 📊 Expected Outcomes (Met)

✅ **Working agent prototype with multi-step reasoning**  
✅ **Personalized 30-day learning tree**  
✅ **Clear explanation of agent adaptation**

---

## 🔮 Future Enhancements

- [ ] Real-time GitHub profile integration
- [ ] LinkedIn API for automatic skill extraction
- [ ] Live job market data scraping
- [ ] Progress tracking dashboard
- [ ] Peer comparison & benchmarking
- [ ] AI mentor chat for Q&A on roadmap

---

## 🛠️ Tech Stack

- **Agent Framework**: Claude AI (Anthropic)
- **Frontend**: Streamlit
- **Language**: Python 3.9+
- **Data**: Curated role requirements + resource database

---

## 📝 License

MIT License - feel free to use for your career growth!

---

## 👤 Author

Built in 8 hours for [Your Hackathon/Project Name]

**Contact**: [Your Email/LinkedIn]