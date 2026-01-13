# |---------------------------------------------------------|
# |                                                         |
# |                 Give Feedback / Get Help                |
# | https://github.com/getbindu/Bindu/issues/new/choose    |
# |                                                         |
# |---------------------------------------------------------|
#
#  Thank you users! We ❤️ you! - 🌻

"""social-media-agent - A Bindu Agent."""

from social_media_agent.__version__ import __version__
from social_media_agent.main import cleanup, handler, initialize_agent, main

__all__ = [
    "__version__",
    "cleanup",
    "handler",
    "initialize_agent",
    "main",
]
