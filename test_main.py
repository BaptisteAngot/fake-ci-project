"""
Unit tests for the get_greeting function.
"""

from main import get_greeting


def test_default_greeting():
    assert get_greeting() == "Hello, world!"


def test_custom_greeting():
    assert get_greeting("ChatGPT") == "Hello, ChatGPT!"