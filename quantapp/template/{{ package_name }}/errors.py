"""Errors QuantApp raises on purpose (Chapter 2)."""


class QuantAppError(Exception):
    """Base class for errors QuantApp raises on purpose."""


class MissingDataError(QuantAppError):
    """The data needed for an analysis is not there."""
