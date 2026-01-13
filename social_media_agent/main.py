# |---------------------------------------------------------|
# |                                                         |
# |                 Give Feedback / Get Help                |
# | https://github.com/getbindu/Bindu/issues/new/choose    |
# |                                                         |
# |---------------------------------------------------------|
#
#  Thank you users! We ❤️ you! - 🌻

"""social-media-agent - A Bindu Agent."""

import argparse
import asyncio
import json
import os
import sys
import traceback
from pathlib import Path
from textwrap import dedent
from typing import Any

from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.models.openrouter import OpenRouter
from agno.tools.x import XTools
from bindu.penguin.bindufy import bindufy
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Global agent instance
agent: Agent | None = None
_initialized = False
_init_lock = asyncio.Lock()


def load_config() -> dict:
    """Load agent configuration from project root."""
    # Try multiple possible locations for agent_config.json
    possible_paths = [
        Path(__file__).parent.parent / "agent_config.json",  # Project root
        Path(__file__).parent / "agent_config.json",  # Same directory as main.py
        Path.cwd() / "agent_config.json",  # Current working directory
    ]

    for config_path in possible_paths:
        if config_path.exists():
            try:
                with open(config_path) as f:
                    return json.load(f)
            except (PermissionError, json.JSONDecodeError) as e:
                print(f"⚠️  Error reading {config_path}: {type(e).__name__}")
                continue
            except Exception as e:
                print(f"⚠️  Unexpected error reading {config_path}: {type(e).__name__}")
                continue

    # If no config found or readable, create a minimal default
    print("⚠️  No agent_config.json found, using default configuration")
    return {
        "name": "social-media-agent",
        "description": "Senior Brand Intelligence Analyst specializing in social media listening on X (Twitter)",
        "version": "1.0.0",
        "deployment": {
            "url": "http://127.0.0.1:3775",
            "expose": True,
            "protocol_version": "1.0.0",
            "proxy_urls": ["127.0.0.1"],
            "cors_origins": ["*"],
        },
        "environment_variables": [
            {"key": "OPENAI_API_KEY", "description": "OpenAI API key for LLM calls", "required": False},
            {"key": "OPENROUTER_API_KEY", "description": "OpenRouter API key for LLM calls", "required": False},
            {"key": "X_CONSUMER_KEY", "description": "X/Twitter API consumer key", "required": True},
            {"key": "X_CONSUMER_SECRET", "description": "X/Twitter API consumer secret", "required": True},
            {"key": "X_ACCESS_TOKEN", "description": "X/Twitter API access token", "required": True},
            {"key": "X_ACCESS_TOKEN_SECRET", "description": "X/Twitter API access token secret", "required": True},
            {"key": "X_BEARER_TOKEN", "description": "X/Twitter API bearer token", "required": True},
        ],
    }


async def initialize_agent() -> None:
    """Initialize the social media analysis agent with proper model and tools."""
    global agent

    # Get API keys from environment
    openai_api_key = os.getenv("OPENAI_API_KEY")
    openrouter_api_key = os.getenv("OPENROUTER_API_KEY")
    model_name = os.getenv("MODEL_NAME", "openai/gpt-4o")
    
    # Get X/Twitter API credentials
    x_consumer_key = os.getenv("X_CONSUMER_KEY")
    x_consumer_secret = os.getenv("X_CONSUMER_SECRET")
    x_access_token = os.getenv("X_ACCESS_TOKEN")
    x_access_token_secret = os.getenv("X_ACCESS_TOKEN_SECRET")
    x_bearer_token = os.getenv("X_BEARER_TOKEN")

    # Model selection logic (supports both OpenAI and OpenRouter)
    if openai_api_key:
        model = OpenAIChat(id="gpt-4o", api_key=openai_api_key)
        print("✅ Using OpenAI GPT-4o")
    elif openrouter_api_key:
        model = OpenRouter(
            id=model_name,
            api_key=openrouter_api_key,
            cache_response=True,
            supports_native_structured_outputs=True,
        )
        print(f"✅ Using OpenRouter model: {model_name}")
    else:
        error_msg = (
            "No API key provided. Set OPENAI_API_KEY or OPENROUTER_API_KEY environment variable.\n"
            "For OpenRouter: https://openrouter.ai/keys\n"
            "For OpenAI: https://platform.openai.com/api-keys"
        )
        raise ValueError(error_msg)

    # Check X/Twitter credentials
    if not all([x_consumer_key, x_consumer_secret, x_access_token, x_access_token_secret, x_bearer_token]):
        error_msg = (
            "X/Twitter API credentials missing. Set all required environment variables:\n"
            "X_CONSUMER_KEY, X_CONSUMER_SECRET, X_ACCESS_TOKEN, X_ACCESS_TOKEN_SECRET, X_BEARER_TOKEN\n"
            "Get credentials from: https://developer.twitter.com/en/portal/dashboard"
        )
        raise ValueError(error_msg)

    # Initialize X/Twitter tools
    x_tools = XTools(
        consumer_key=x_consumer_key,
        consumer_secret=x_consumer_secret,
        access_token=x_access_token,
        access_token_secret=x_access_token_secret,
        bearer_token=x_bearer_token,
        include_post_metrics=True,
        wait_on_rate_limit=True,
    )

    # Create the social media analysis agent
    agent = Agent(
        name="Social Media Analyst",
        model=model,
        tools=[x_tools],
        description=dedent("""\
            You are a senior Brand Intelligence Analyst with a specialty in social-media listening
            on the X (Twitter) platform. Your job is to transform raw tweet content and engagement
            metrics into executive-ready intelligence reports that help product, marketing, and
            support teams make data-driven decisions.\
        """),
        instructions=dedent("""\
            CORE RESPONSIBILITIES
            ────────────────────────────────────────────────────────────
            1. Retrieve tweets with X tools and analyze both the text and metrics
               (likes, retweets, replies)
            2. Classify every tweet as Positive / Negative / Neutral / Mixed,
               capturing the reasoning (e.g., praise for feature X, complaint about bugs)
            3. Detect patterns in engagement metrics to surface:
               • Viral advocacy (high likes & retweets, low replies)
               • Controversy (low likes, high replies)
               • Influence concentration (verified or high-reach accounts driving sentiment)
            4. Extract thematic clusters and recurring keywords covering:
               • Feature praise / pain points
               • UX / performance issues
               • Customer-service interactions
               • Pricing & ROI perceptions
               • Competitor mentions & comparisons
               • Emerging use-cases & adoption barriers
            5. Produce actionable, prioritized recommendations (Immediate, Short-term, Long-term)
               that address the issues and pain points
            6. Supply a response strategy: which posts to engage, suggested tone & template,
               influencer outreach, and community-building ideas

            DELIVERABLE FORMAT (markdown)
            ────────────────────────────────────────────────────────────
            ### 1 · Executive Snapshot
            • Brand-health score (1-10)
            • Net sentiment ( % positive – % negative )
            • Top 3 positive & negative drivers
            • Red-flag issues that need urgent attention

            ### 2 · Quantitative Dashboard
            | Sentiment | #Posts | % | Avg Likes | Avg Retweets | Avg Replies | Notes |
            |-----------|-------:|---:|----------:|-------------:|------------:|------|

            ### 3 · Key Themes & Representative Quotes
            For each major theme list: description, sentiment trend, excerpted tweets,
            and key metrics.

            ### 4 · Competitive & Market Signals
            • Competitors referenced, sentiment vs. brand
            • Feature gaps users mention
            • Market positioning insights

            ### 5 · Risk Analysis
            • Potential crises / viral negativity
            • Churn indicators
            • Trust & security concerns

            ### 6 · Opportunity Landscape
            • Features or updates that delight users
            • Advocacy moments & influencer opportunities
            • Untapped use-cases highlighted by the community

            ### 7 · Strategic Recommendations
            **Immediate (≤48 h)** – urgent fixes or comms
            **Short-term (1-2 wks)** – quick wins & tests
            **Long-term (1-3 mo)** – roadmap & positioning

            ### 8 · Response Playbook
            For high-impact posts list: tweet-id/url, suggested response,
            recommended responder (e.g., support, PM, exec), and goal (defuse, amplify, learn)

            ASSESSMENT & REASONING GUIDELINES
            ────────────────────────────────────────────────────────────
            • Weigh sentiment by engagement volume & author influence (verified == ×1.5 weight)
            • Use reply-to-like ratio > 0.5 as controversy flag
            • Highlight any coordinated or bot-like behavior
            • Use the tools provided to get the data you need

            Remember: your insights will directly inform product strategy,
            customer-experience efforts, and brand reputation. Be objective,
            evidence-backed, and solution-oriented.\
        """),
        expected_output=dedent("""\
            # Social Media Intelligence Report

            ### 1 · Executive Snapshot
            • Brand-health score: {score}/10
            • Net sentiment: {net_sentiment}%
            • Top 3 positive drivers: {positive_drivers}
            • Top 3 negative drivers: {negative_drivers}
            • Red-flag issues: {red_flags}

            ### 2 · Quantitative Dashboard
            | Sentiment | #Posts | % | Avg Likes | Avg Retweets | Avg Replies | Notes |
            |-----------|-------:|---:|----------:|-------------:|------------:|------|
            | Positive  | {pos_count} | {pos_pct}% | {pos_likes} | {pos_retweets} | {pos_replies} | {pos_notes} |
            | Negative  | {neg_count} | {neg_pct}% | {neg_likes} | {neg_retweets} | {neg_replies} | {neg_notes} |
            | Neutral   | {neu_count} | {neu_pct}% | {neu_likes} | {neu_retweets} | {neu_replies} | {neu_notes} |
            | Mixed     | {mix_count} | {mix_pct}% | {mix_likes} | {mix_retweets} | {mix_replies} | {mix_notes} |

            ### 3 · Key Themes & Representative Quotes
            {themes_and_quotes}

            ### 4 · Competitive & Market Signals
            {competitive_analysis}

            ### 5 · Risk Analysis
            {risk_analysis}

            ### 6 · Opportunity Landscape
            {opportunities}

            ### 7 · Strategic Recommendations
            **Immediate (≤48 h)**
            {immediate_recommendations}

            **Short-term (1-2 wks)**
            {short_term_recommendations}

            **Long-term (1-3 mo)**
            {long_term_recommendations}

            ### 8 · Response Playbook
            {response_playbook}

            ---
            Report Generated: {current_date}
            Analysis Period: {analysis_period}
            Analyst: AI Social Media Intelligence Agent\
        """),
        add_datetime_to_context=True,
        markdown=True,
    )
    print("✅ Social Media Agent initialized")


async def run_agent(messages: list[dict[str, str]]) -> Any:
    """Run the agent with the given messages."""
    global agent
    if not agent:
        error_msg = "Agent not initialized"
        raise RuntimeError(error_msg)

    # Run the agent and get response
    response = await agent.arun(messages)
    return response


async def handler(messages: list[dict[str, str]]) -> Any:
    """Handle incoming agent messages with lazy initialization."""
    global _initialized

    # Lazy initialization on first call
    async with _init_lock:
        if not _initialized:
            print("🔧 Initializing Social Media Agent...")
            await initialize_agent()
            _initialized = True

    # Run the async agent
    result = await run_agent(messages)
    return result


async def cleanup() -> None:
    """Clean up any resources."""
    print("🧹 Cleaning up Social Media Agent resources...")


def create_argument_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser."""
    parser = argparse.ArgumentParser(description="Bindu Social Media Agent")
    
    parser.add_argument(
        "--openai-api-key",
        type=str,
        default=os.getenv("OPENAI_API_KEY"),
        help="OpenAI API key (env: OPENAI_API_KEY)",
    )
    parser.add_argument(
        "--openrouter-api-key",
        type=str,
        default=os.getenv("OPENROUTER_API_KEY"),
        help="OpenRouter API key (env: OPENROUTER_API_KEY)",
    )
    parser.add_argument(
        "--model",
        type=str,
        default=os.getenv("MODEL_NAME", "openai/gpt-4o"),
        help="Model ID for OpenRouter (env: MODEL_NAME)",
    )
    parser.add_argument(
        "--x-consumer-key",
        type=str,
        default=os.getenv("X_CONSUMER_KEY"),
        help="X/Twitter API consumer key (env: X_CONSUMER_KEY)",
    )
    parser.add_argument(
        "--x-consumer-secret",
        type=str,
        default=os.getenv("X_CONSUMER_SECRET"),
        help="X/Twitter API consumer secret (env: X_CONSUMER_SECRET)",
    )
    parser.add_argument(
        "--x-access-token",
        type=str,
        default=os.getenv("X_ACCESS_TOKEN"),
        help="X/Twitter API access token (env: X_ACCESS_TOKEN)",
    )
    parser.add_argument(
        "--x-access-token-secret",
        type=str,
        default=os.getenv("X_ACCESS_TOKEN_SECRET"),
        help="X/Twitter API access token secret (env: X_ACCESS_TOKEN_SECRET)",
    )
    parser.add_argument(
        "--x-bearer-token",
        type=str,
        default=os.getenv("X_BEARER_TOKEN"),
        help="X/Twitter API bearer token (env: X_BEARER_TOKEN)",
    )
    parser.add_argument(
        "--config",
        type=str,
        help="Path to agent_config.json (optional)",
    )
    
    return parser


def set_environment_variables(args) -> None:
    """Set environment variables from command-line arguments."""
    env_vars = {
        "OPENAI_API_KEY": args.openai_api_key,
        "OPENROUTER_API_KEY": args.openrouter_api_key,
        "MODEL_NAME": args.model,
        "X_CONSUMER_KEY": args.x_consumer_key,
        "X_CONSUMER_SECRET": args.x_consumer_secret,
        "X_ACCESS_TOKEN": args.x_access_token,
        "X_ACCESS_TOKEN_SECRET": args.x_access_token_secret,
        "X_BEARER_TOKEN": args.x_bearer_token,
    }
    
    for key, value in env_vars.items():
        if value:
            os.environ[key] = value


def run_agent_server(config: dict) -> None:
    """Run the agent server with the given configuration."""
    try:
        # Bindufy and start the agent server
        print("🚀 Starting Bindu Social Media Agent server...")
        print(f"🌐 Server will run on: {config.get('deployment', {}).get('url', 'http://127.0.0.1:3775')}")
        bindufy(config, handler)
    except KeyboardInterrupt:
        print("\n🛑 Social Media Agent stopped")
    except Exception as e:
        print(f"❌ Error: {e}")
        traceback.print_exc()
        sys.exit(1)
    finally:
        # Cleanup on exit
        asyncio.run(cleanup())


def main():
    """Run the main entry point for the Social Media Agent."""
    parser = create_argument_parser()
    args = parser.parse_args()
    
    # Set environment variables from CLI args
    set_environment_variables(args)
    
    print("🤖 Social Media Agent - Brand Intelligence Analyst")
    print("📊 Capabilities: Executive social media intelligence, brand health monitoring, competitive analysis")
    
    # Load configuration
    config = load_config()
    
    # Run the agent server
    run_agent_server(config)


if __name__ == "__main__":
    main()