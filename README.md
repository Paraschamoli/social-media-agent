<p align="center">
  <img src="https://raw.githubusercontent.com/getbindu/create-bindu-agent/refs/heads/main/assets/light.svg" alt="bindu Logo" width="200">
</p>

<h1 align="center">Social Media Agent</h1>
<h3 align="center">AI Brand Intelligence Analyst</h3>

<p align="center">
  <strong>Senior Brand Intelligence Analyst specializing in social media listening and executive intelligence reporting</strong><br/>
  Transform raw social media data into actionable business insights with comprehensive analysis, risk assessment, and strategic recommendations
</p>

<p align="center">
  <a href="https://github.com/ParasChamoli/social-media-agent/actions">
    <img src="https://img.shields.io/github/actions/workflow/status/ParasChamoli/social-media-agent/main.yml?branch=main" alt="Build Status">
  </a>
  <a href="https://pypi.org/project/social-media-agent/">
    <img src="https://img.shields.io/pypi/v/social-media-agent" alt="PyPI Version">
  </a>
  <img src="https://img.shields.io/badge/python-3.12+-blue.svg" alt="Python Version">
  <a href="https://github.com/ParasChamoli/social-media-agent/blob/main/LICENSE">
    <img src="https://img.shields.io/github/license/ParasChamoli/social-media-agent" alt="License">
  </a>
</p>

---

## 🎯 What is Social Media Agent?

A senior Brand Intelligence Analyst specializing in social-media listening on X (Twitter). This agent transforms raw tweet content and engagement metrics into executive-ready intelligence reports that help product, marketing, and support teams make data-driven decisions.

### Key Features
*   **📊 Brand Health Scoring** - Comprehensive brand health analysis with 1-10 scoring
*   **🎯 Executive Intelligence Reports** - Ready-to-present analysis for leadership
*   **🔍 Competitive Intelligence** - Benchmark against competitors with detailed comparisons
*   **🚨 Risk Assessment** - Early detection of potential crises and PR risks
*   **📈 Strategic Recommendations** - Actionable insights with immediate, short-term, and long-term plans
*   **📋 Response Playbooks** - Template responses for high-impact social media situations
*   **⚡ Lazy Initialization** - Fast boot times, initializes on first request
*   **🔐 Secure API Handling** - No API keys required at startup

---

## 🛠️ Tools & Capabilities

### Built-in Tools
*   **XTools** - Advanced X/Twitter API integration for comprehensive social listening
*   **Executive Reporting** - Structured markdown reports for business leadership
*   **Competitive Analysis** - Multi-competitor benchmarking and market positioning

### Analysis Methodology
1.  **Data Collection** - Retrieve tweets with engagement metrics (likes, retweets, replies)
2.  **Sentiment Classification** - Weighted sentiment analysis with verified account influence
3.  **Pattern Detection** - Viral advocacy, controversy signals, influence concentration
4.  **Thematic Analysis** - Feature praise, pain points, competitor mentions, emerging trends
5.  **Risk Assessment** - Crisis detection, churn indicators, trust concerns
6.  **Strategic Planning** - Immediate, short-term, and long-term recommendations

---

> **🌐 Join the Internet of Agents**
> Register your agent at [bindus.directory](https://bindus.directory) to make it discoverable worldwide and enable agent-to-agent collaboration. It takes 2 minutes and unlocks the full potential of your agent.

---

## 🚀 Quick Start

### 1. Clone and Setup

```bash
# Clone the repository
git clone https://github.com/ParasChamoli/social-media-agent.git
cd social-media-agent

# Set up virtual environment with uv
uv venv --python 3.12
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
uv sync
```

### 2. Configure Environment

```bash
# Copy environment template
cp .env.example .env

# Edit .env and add your API keys:
# Choose ONE LLM provider:
# OPENAI_API_KEY=sk-...      # For OpenAI GPT-4o
# OPENROUTER_API_KEY=sk-...  # For OpenRouter (cheaper alternative)

# REQUIRED: Add X/Twitter API credentials
# Get credentials from: https://developer.twitter.com/en/portal/dashboard
X_CONSUMER_KEY=your_consumer_key
X_CONSUMER_SECRET=your_consumer_secret
X_ACCESS_TOKEN=your_access_token
X_ACCESS_TOKEN_SECRET=your_access_token_secret
X_BEARER_TOKEN=your_bearer_token
```

### 3. Run Locally

```bash
# Start the social media agent
python social_media_agent/main.py

# Or using uv
uv run python social_media_agent/main.py
```

### 4. Test with Docker

```bash
# Build and run with Docker Compose
docker-compose up --build

# Access at: http://localhost:3775
```

---

## 🔧 Configuration

### Environment Variables
Create a `.env` file:

```env
# Choose ONE provider (both can be set, OpenAI takes priority)
OPENAI_API_KEY=sk-...      # OpenAI API key
OPENROUTER_API_KEY=sk-...  # OpenRouter API key (alternative)

# REQUIRED: X/Twitter API credentials
X_CONSUMER_KEY=your_consumer_key
X_CONSUMER_SECRET=your_consumer_secret
X_ACCESS_TOKEN=your_access_token
X_ACCESS_TOKEN_SECRET=your_access_token_secret
X_BEARER_TOKEN=your_bearer_token

# Optional
DEBUG=true                # Enable debug logging
MODEL_NAME=openai/gpt-4o  # Model selection (OpenRouter only)
```

### Port Configuration
Default port: `3775` (can be changed in `agent_config.json`)

---

## 💡 Usage Examples

### Via HTTP API

```bash
curl -X POST http://localhost:3775/chat \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {
        "role": "user",
        "content": "Analyze the sentiment of Agno and AgnoAGI on X (Twitter) for past 10 tweets"
      }
    ]
  }'
```

### Sample Analysis Queries
*   "Generate a comprehensive brand health report from social media activity"
*   "Perform competitive analysis comparing our brand with competitors on social media"
*   "Identify potential PR crises and risk factors from social media conversations"
*   "Provide strategic recommendations for improving brand perception on social platforms"
*   "Analyze engagement patterns and influencer impact for our brand"

### Expected Output Format
The agent returns structured markdown intelligence reports:

```markdown
# Social Media Intelligence Report

### 1 · Executive Snapshot
• Brand-health score: 7.8/10
• Net sentiment: 65%
• Top 3 positive drivers: feature_x, support_quality, innovation
• Top 3 negative drivers: pricing, bug_reports, response_time
• Red-flag issues: viral_complaint_trend, competitor_advantage

### 2 · Quantitative Dashboard
| Sentiment | #Posts | % | Avg Likes | Avg Retweets | Avg Replies | Notes |
|-----------|-------:|---:|----------:|-------------:|------------:|------|
| Positive  | 45 | 60% | 250 | 45 | 15 | Strong feature praise |
| Negative  | 15 | 20% | 180 | 25 | 35 | Pricing concerns |
| Neutral   | 10 | 13% | 120 | 18 | 8 | Informational posts |
| Mixed     | 5 | 7% | 300 | 60 | 20 | Feature requests |

### 3 · Key Themes & Representative Quotes
**Product Feature Feedback** (Positive, 25 posts, 3200 engagement)
"Love the new dashboard update!" - @user123

### 4 · Competitive & Market Signals
• Market position: strong_contender
• Share of voice: 35%
• Sentiment comparison: Our brand 0.78 vs Competitor A 0.65

### 5 · Risk Assessment
• Risk score: 3/10
• Critical issues: None detected
• Monitoring recommendations: Watch negative sentiment cluster

### 6 · Strategic Recommendations
**Immediate (≤48 h)**
• Address pricing concerns in FAQ
• Respond to top negative tweets

**Short-term (1-2 wks)**
• Launch influencer partnership program
• Create feature highlight content

**Long-term (1-3 mo)**
• Develop thought leadership content series
• Implement customer feedback loop

### 7 · Response Playbook
**High Priority Tweet** (#123456789)
• Suggested response: Template addressing concern
• Recommended responder: Support team
• Goal: Defuse and educate
```

---

## 🐳 Docker Deployment

### Quick Docker Setup

```bash
# Build the image
docker build -t social-media-agent .

# Run container
docker run -d \
  -p 3775:3775 \
  -e OPENAI_API_KEY=your_key_here \
  -e X_CONSUMER_KEY=your_consumer_key \
  -e X_CONSUMER_SECRET=your_consumer_secret \
  -e X_ACCESS_TOKEN=your_access_token \
  -e X_ACCESS_TOKEN_SECRET=your_access_token_secret \
  -e X_BEARER_TOKEN=your_bearer_token \
  --name social-media-agent \
  social-media-agent

# Check logs
docker logs -f social-media-agent
```

### Docker Compose (Recommended)
`docker-compose.yml`

```yaml
version: '3.8'
services:
  social-media-agent:
    build: .
    ports:
      - "3775:3775"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - X_CONSUMER_KEY=${X_CONSUMER_KEY}
      - X_CONSUMER_SECRET=${X_CONSUMER_SECRET}
      - X_ACCESS_TOKEN=${X_ACCESS_TOKEN}
      - X_ACCESS_TOKEN_SECRET=${X_ACCESS_TOKEN_SECRET}
      - X_BEARER_TOKEN=${X_BEARER_TOKEN}
    restart: unless-stopped
```

Run with Compose:
```bash
# Start with compose
docker-compose up -d

# View logs
docker-compose logs -f
```

---

## 📁 Project Structure

```text
social-media-agent/
├── social_media_agent/
│   ├── skills/
│   │   └── social-media/
│   │       └── skill.yaml          # Skill configuration
│   ├── __init__.py                 # Package initialization
│   ├── __version__.py              # Version information
│   └── main.py                     # Main agent implementation
├── agent_config.json               # Bindu agent configuration
├── pyproject.toml                  # Python dependencies
├── Dockerfile.agent                # Multi-stage Docker build
├── docker-compose.yml              # Docker Compose setup
├── README.md                       # This documentation
├── .env.example                    # Environment template
└── tests/                          # Test files
    └── test_main.py
```

---

## 🔌 API Reference

### Health Check
```bash
GET http://localhost:3775/health
```
Response:
```json
{"status": "healthy", "agent": "Social Media Agent"}
```

### Chat Endpoint
```bash
POST http://localhost:3775/chat
Content-Type: application/json

{
  "messages": [
    {"role": "user", "content": "Your social media analysis query here"}
  ]
}
```

---

## 🧪 Testing

### Local Testing

```bash
# Install test dependencies
uv sync --group dev

# Run tests
pytest tests/

# Test with specific API key
OPENAI_API_KEY=test_key python -m pytest
```

### Integration Test

```bash
# Start agent
python social_media_agent/main.py &

# Test API endpoint
curl -X POST http://localhost:3775/chat \
  -H "Content-Type: application/json" \
  -d '{"messages": [{"role": "user", "content": "Analyze brand health for our company"}]}'
```

---

## 🚨 Troubleshooting

### Common Issues & Solutions

**"ModuleNotFoundError"**
```bash
uv sync --force
```

**"Port 3775 already in use"**
Change port in `agent_config.json` or kill the process:
```bash
lsof -ti:3775 | xargs kill -9
```

**"No API key provided"**
Check if `.env` exists and variable names match. Or set directly:
```bash
export OPENAI_API_KEY=your_key
```

**"X/Twitter API credentials missing"**
Ensure all 5 X/Twitter credentials are set in `.env`:
```bash
X_CONSUMER_KEY, X_CONSUMER_SECRET, X_ACCESS_TOKEN, X_ACCESS_TOKEN_SECRET, X_BEARER_TOKEN
```

**"API rate limit exceeded"**
The agent implements exponential backoff. Wait and try again.

**"Verified account weighting not working"**
Ensure X/Twitter API has elevated access for verified account data.

**Docker build fails**
```bash
docker system prune -a
docker-compose build --no-cache
```

---

## 📊 Dependencies

### Core Packages
*   **bindu** - Agent deployment framework
*   **agno** - AI agent framework
*   **openai** - OpenAI client
*   **tweepy** - X/Twitter API client
*   **requests** - HTTP requests
*   **rich** - Console output
*   **python-dotenv** - Environment management

### Development Packages
*   **pytest** - Testing framework
*   **ruff** - Code formatting/linting
*   **pre-commit** - Git hooks

---

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1.  Fork the repository
2.  Create a feature branch: `git checkout -b feature/improvement`
3.  Make your changes following the code style
4.  Add tests for new functionality
5.  Commit with descriptive messages
6.  Push to your fork
7.  Open a Pull Request

**Code Style:**
*   Follow PEP 8 conventions
*   Use type hints where possible
*   Add docstrings for public functions
*   Keep functions focused and small

---

## 📄 License
MIT License - see [LICENSE](LICENSE) file for details.

---

## 🙏 Credits & Acknowledgments
*   **Developer:** Paras Chamoli
*   **Framework:** Bindu - Agent deployment platform
*   **Agent Framework:** Agno - AI agent toolkit
*   **Twitter API:** X/Twitter Developer Platform
*   **Analysis Methodology:** Based on enterprise brand intelligence practices

### 🔗 Useful Links
*   🌐 **Bindu Directory:** [bindus.directory](https://bindus.directory)
*   📚 **Bindu Docs:** [docs.getbindu.com](https://docs.getbindu.com)
*   🐙 **GitHub:** [github.com/ParasChamoli/social-media-agent](https://github.com/ParasChamoli/social-media-agent)
*   💬 **Discord:** Bindu Community

---

<p align="center">
  <strong>Built with ❤️ by Paras Chamoli</strong><br/>
  <em>Transforming social media data into strategic business intelligence with AI</em>
</p>

<p align="center">
  <a href="https://github.com/ParasChamoli/social-media-agent/stargazers">⭐ Star on GitHub</a> •
  <a href="https://bindus.directory">🌐 Register on Bindu</a> •
  <a href="https://github.com/ParasChamoli/social-media-agent/issues">🐛 Report Issues</a>
</p>

> **Note:** This agent follows the Bindu pattern with lazy initialization and secure API key handling. It boots without API keys and only fails at runtime if keys are needed but not provided. Verified accounts receive 1.5x weighting in influence calculations.
