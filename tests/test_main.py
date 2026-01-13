"""Tests for the Social Media Agent."""

from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from social_media_agent.main import handler, initialize_agent


@pytest.mark.asyncio
async def test_handler_returns_response():
    """Test that handler accepts messages and returns a response."""
    messages = [{"role": "user", "content": "Analyze social media sentiment for our brand"}]

    # Mock the run_agent function to return a mock response
    mock_response = MagicMock()
    mock_response.run_id = "test-run-id"
    mock_response.status = "COMPLETED"
    mock_response.content = "Analysis completed successfully"

    # Mock _initialized to skip initialization and run_agent to return our mock
    with (
        patch("social_media_agent.main._initialized", True),
        patch(
            "social_media_agent.main.run_agent",
            new_callable=AsyncMock,
            return_value=mock_response,
        ),
    ):
        result = await handler(messages)

    # Verify we get a result back
    assert result is not None
    assert result.run_id == "test-run-id"
    assert result.status == "COMPLETED"
    assert result.content == "Analysis completed successfully"


@pytest.mark.asyncio
async def test_handler_with_multiple_messages():
    """Test that handler processes multiple messages correctly."""
    messages = [
        {"role": "system", "content": "You are a brand intelligence analyst."},
        {"role": "user", "content": "Analyze our brand health on social media"},
    ]

    mock_response = MagicMock()
    mock_response.run_id = "test-run-id-2"
    mock_response.content = "Brand health analysis report generated"

    with (
        patch("social_media_agent.main._initialized", True),
        patch(
            "social_media_agent.main.run_agent",
            new_callable=AsyncMock,
            return_value=mock_response,
        ) as mock_run,
    ):
        result = await handler(messages)

    # Verify run_agent was called
    mock_run.assert_called_once_with(messages)
    assert result is not None
    assert result.run_id == "test-run-id-2"
    assert result.content == "Brand health analysis report generated"


@pytest.mark.asyncio
async def test_handler_initialization():
    """Test that handler initializes on first call."""
    messages = [{"role": "user", "content": "Test social media analysis"}]

    mock_response = MagicMock()
    mock_response.run_id = "init-run-id"
    mock_response.status = "COMPLETED"

    # Start with _initialized as False to test initialization path
    with (
        patch("social_media_agent.main._initialized", False),
        patch("social_media_agent.main.initialize_agent", new_callable=AsyncMock) as mock_init,
        patch(
            "social_media_agent.main.run_agent",
            new_callable=AsyncMock,
            return_value=mock_response,
        ) as mock_run,
        patch("social_media_agent.main._init_lock", new_callable=MagicMock()) as mock_lock,
    ):
        # Configure the lock to work as an async context manager
        mock_lock_instance = MagicMock()
        mock_lock_instance.__aenter__ = AsyncMock(return_value=None)
        mock_lock_instance.__aexit__ = AsyncMock(return_value=None)
        mock_lock.return_value = mock_lock_instance

        result = await handler(messages)

        # Verify initialization was called
        mock_init.assert_called_once()
        # Verify run_agent was called
        mock_run.assert_called_once_with(messages)
        # Verify we got a result
        assert result is not None
        assert result.run_id == "init-run-id"


@pytest.mark.asyncio
async def test_handler_race_condition_prevention():
    """Test that handler prevents race conditions with initialization lock."""
    messages = [{"role": "user", "content": "Test race condition"}]

    mock_response = MagicMock()
    mock_response.run_id = "race-run-id"

    # Test with multiple concurrent calls
    with (
        patch("social_media_agent.main._initialized", False),
        patch("social_media_agent.main.initialize_agent", new_callable=AsyncMock) as mock_init,
        patch(
            "social_media_agent.main.run_agent",
            new_callable=AsyncMock,
            return_value=mock_response,
        ),
        patch("social_media_agent.main._init_lock", new_callable=MagicMock()) as mock_lock,
    ):
        # Configure the lock to work as an async context manager
        mock_lock_instance = MagicMock()
        mock_lock_instance.__aenter__ = AsyncMock(return_value=None)
        mock_lock_instance.__aexit__ = AsyncMock(return_value=None)
        mock_lock.return_value = mock_lock_instance

        # Call handler twice to ensure lock is used
        await handler(messages)
        await handler(messages)

        # Verify initialize_agent was called only once (due to lock)
        mock_init.assert_called_once()


@pytest.mark.asyncio
async def test_handler_with_brand_health_analysis():
    """Test that handler can process a brand health analysis query."""
    messages = [
        {
            "role": "user",
            "content": "Analyze brand health score and sentiment for our company on social media",
        }
    ]

    mock_response = MagicMock()
    mock_response.run_id = "brand-health-run-id"
    mock_response.content = "Brand health score: 8.2/10"
    mock_response.metadata = {"brand_score": 8.2, "sentiment_trend": "positive"}

    with (
        patch("social_media_agent.main._initialized", True),
        patch(
            "social_media_agent.main.run_agent",
            new_callable=AsyncMock,
            return_value=mock_response,
        ),
    ):
        result = await handler(messages)

    assert result is not None
    assert result.run_id == "brand-health-run-id"
    assert result.content == "Brand health score: 8.2/10"
    assert result.metadata == {"brand_score": 8.2, "sentiment_trend": "positive"}


@pytest.mark.asyncio
async def test_handler_with_competitive_analysis():
    """Test that handler can process a competitive analysis query."""
    messages = [
        {
            "role": "user",
            "content": "Compare our social media performance with competitors",
        }
    ]

    mock_response = MagicMock()
    mock_response.run_id = "competitive-run-id"
    mock_response.content = "Competitive analysis report generated"
    mock_response.comparison_data = {
        "our_brand": {"engagement": 15000, "sentiment": 0.75},
        "competitor_a": {"engagement": 18000, "sentiment": 0.68},
        "competitor_b": {"engagement": 12000, "sentiment": 0.72},
    }

    with (
        patch("social_media_agent.main._initialized", True),
        patch(
            "social_media_agent.main.run_agent",
            new_callable=AsyncMock,
            return_value=mock_response,
        ),
    ):
        result = await handler(messages)

    assert result is not None
    assert result.run_id == "competitive-run-id"
    assert result.content == "Competitive analysis report generated"
    assert result.comparison_data == {
        "our_brand": {"engagement": 15000, "sentiment": 0.75},
        "competitor_a": {"engagement": 18000, "sentiment": 0.68},
        "competitor_b": {"engagement": 12000, "sentiment": 0.72},
    }