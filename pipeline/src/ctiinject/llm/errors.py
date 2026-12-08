"""Error types for LLM calls."""


class Pending(Exception):
    """The answer is not in the cache and the client is only collecting requests (batch mode)."""


class BudgetExceeded(Exception):
    """The spending limit for this stage is used up. Nothing more is sent."""


class FatalLLMError(Exception):
    """A problem that retrying cannot fix: bad key, no credits, unknown model, bad request."""


class TransientLLMError(Exception):
    """The call kept failing for temporary reasons. The run is left unfinished; run the command again."""
