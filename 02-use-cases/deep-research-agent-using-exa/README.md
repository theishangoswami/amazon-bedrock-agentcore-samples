# Deep Research Agent

An AI-powered research assistant that conducts comprehensive, multi-step investigations on any topic using Exa web search and OpenAI GPT-4o.

## What It Does

The Deep Research Agent automatically:
1. **Searches** for high-quality sources on your topic (10-100 sources)
2. **Analyzes** content from all sources using AI
3. **Identifies** gaps and follow-up research areas
4. **Conducts** additional targeted investigations (3-50 follow-ups)
5. **Combines** everything into a comprehensive research report

## Quick Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Get API Keys
- **Exa API Key**: Get free key at [dashboard.exa.ai](https://dashboard.exa.ai/api-keys)
- **OpenAI API Key**: Get key at [platform.openai.com](https://platform.openai.com/api-keys)

### 3. Set Environment Variables
```bash
export EXA_API_KEY="your_exa_api_key"
export OPENAI_API_KEY="your_openai_api_key"
```

Or create a `.env` file:
```
EXA_API_KEY=your_exa_api_key
OPENAI_API_KEY=your_openai_api_key
```

## How to Run

### Interactive Mode (Recommended)
```bash
python3 deep_research_agent.py
```
Then type your research question when prompted.

### Single Query Mode
```bash
python3 deep_research_agent.py --query "your research topic"
```

### Custom Research Depth
```bash
# Quick research (10 sources, 3 follow-ups)
python3 deep_research_agent.py --query "AI safety" --max-sources 10 --max-follow-ups 3

# Deep research (25 sources, 10 follow-ups) 
python3 deep_research_agent.py --query "quantum computing" --max-sources 25 --max-follow-ups 10

# Maximum research (100 sources, 50 follow-ups)
python3 deep_research_agent.py --query "climate change" --max-sources 100 --max-follow-ups 50
```

## Example Research Topics

**Technology:**
- "Latest developments in quantum computing"
- "AI safety research and regulations 2024"
- "Future of autonomous vehicles"

**Business:**
- "Impact of remote work on productivity"
- "Sustainable investing trends"
- "Blockchain applications beyond crypto"

**Science:**
- "Recent advances in cancer treatment"
- "Climate change adaptation strategies"
- "Renewable energy storage solutions"

**Society:**
- "AI regulation developments globally"
- "Future of work and automation"
- "Social media impact on democracy"

## Research Settings

| Setting | Minimum | Default | Maximum |
|---------|---------|---------|---------|
| **Sources per search** | 10 | 10 | 100 |
| **Follow-up steps** | 3 | 10 | 50 |
| **Total sources analyzed** | 40+ | 110+ | 5,100+ |

## What You Get

Each research report includes:

### Executive Summary
- Key findings in 2-3 sentences

### Comprehensive Findings
- Main insights from initial research
- Additional insights from follow-up investigations

### Research Journey Summary
- What was investigated in each step
- Why each follow-up was chosen
- Key insights from the multi-step approach

### Strategic Recommendations
- Actionable suggestions based on all findings

### Areas for Continued Research
- Specific topics for even deeper investigation

## Performance

**Typical Research Times:**
- **Quick** (10 sources, 3 follow-ups): 30-60 seconds
- **Standard** (10 sources, 10 follow-ups): 2-3 minutes
- **Deep** (25 sources, 15 follow-ups): 5-8 minutes
- **Maximum** (100 sources, 50 follow-ups): 15-30 minutes

## Configuration Options

You can customize the research by setting environment variables:

```bash
# Research depth
export RESEARCH_MAX_SOURCES=25        # Sources per search (default: 10)
export RESEARCH_MAX_FOLLOW_UPS=15     # Follow-up investigations (default: 10)

# Logging
export LOG_LEVEL=INFO                 # DEBUG, INFO, WARNING, ERROR
```

## Testing

Run the test suite to verify everything works:

```bash
# Basic test
python3 test_research_agent.py --basic

# Test multiple topics
python3 test_research_agent.py --comprehensive

# Performance test
python3 test_research_agent.py --benchmark
```

## Example Research Session

```bash
$ python3 deep_research_agent.py

🔬 Deep Research Agent
Ready to conduct comprehensive research!

🤔 Research Query: latest developments in quantum computing

🔬 Starting DEEP Multi-Step Research
Topic: latest developments in quantum computing
Initial Sources: 10
Follow-up Steps: Up to 10

🔍 Searching: 'latest developments in quantum computing' (10 sources)
✅ Found 10 sources
🧠 Analyzing sources with AI...
✅ Analysis completed!
🧠 Identifying areas for deeper research...
✅ Identified 5 follow-up research areas
🔍 Follow-up 1: quantum computing hardware breakthroughs...
🔍 Follow-up 2: commercial applications and partnerships...
🔍 Follow-up 3: challenges and limitations...
🧩 Synthesizing comprehensive research report...
✅ Deep research synthesis completed!

📋 RESEARCH REPORT
[Comprehensive multi-step research report with 40+ sources analyzed]
```

## Troubleshooting

**"EXA_API_KEY not found"**
- Get your key at: https://dashboard.exa.ai/api-keys
- Set it: `export EXA_API_KEY="your_key"`

**"OPENAI_API_KEY not found"**  
- Get your key at: https://platform.openai.com/api-keys
- Set it: `export OPENAI_API_KEY="your_key"`

**"Import errors"**
- Run: `pip install -r requirements.txt`

## Files

- `deep_research_agent.py` - Main research agent
- `test_research_agent.py` - Test suite
- `example_queries.py` - Example research topics
- `requirements.txt` - Required packages
- `env.example` - Configuration template

## Technology Stack

- **Exa API** - Neural web search and content extraction
- **OpenAI GPT-4o** - Advanced AI analysis and synthesis
- **Python 3.9+** - Core implementation
- **Rich** - Beautiful console interface


Part of Amazon Bedrock AgentCore Samples.

<br>

Made with love by team Exa.ai