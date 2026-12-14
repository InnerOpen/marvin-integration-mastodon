"""Mastodon's character counting."""

import pytest

from marvin_integration_mastodon.text import count_characters


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("", 0),
        ("hello", 5),
        ("héllo 🐘", 7),
        ("https://example.org/a/very/long/path?with=query#and-fragment", 23),
        ("see https://example.org/a/very/long/path now", 4 + 23 + 4),
        ("(https://example.org/x).", 1 + 23 + 2),  # punctuation after a link is the sentence's
        ("http://a.example", 23),
        ("two https://a.example/1 and https://b.example/2", 4 + 23 + 5 + 23),
        ("a=https://example.org/x", len("a=https://example.org/x")),  # not a link: it follows "="
        ("@user", 5),
        ("@user@mastodon.social hi", len("@user hi")),
        ("mail me@example.org", len("mail me@example.org")),  # not a mention: it follows a word character
    ],
)
def test_count_characters(text, expected):
    assert count_characters(text) == expected


def test_the_reserved_url_length_is_a_parameter():
    assert count_characters("https://example.org/x", 10) == 10
