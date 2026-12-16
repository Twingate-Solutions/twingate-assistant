"""Unit tests for summarize_docs module."""

from unittest.mock import MagicMock, patch

import pytest
import requests

from summarize_docs import (
    REQUEST_HEADERS,
    _is_safe_url,
    content_hash,
    extract_summary_text,
    extract_text_from_html,
    fetch_doc_html,
    normalize_for_hash,
    summarize_doc,
)


# ── Fixture HTML payloads ────────────────────────────────────────────────────

SIMPLE_HTML = """\
<!DOCTYPE html>
<html>
<head><title>Test Page</title></head>
<body>
  <header><nav>Navigation links</nav></header>
  <main>
    <h1>Connector Deployment</h1>
    <p>Deploy connectors on Docker or Kubernetes.</p>
  </main>
  <footer>Footer content</footer>
</body>
</html>
"""

HTML_WITH_SCRIPTS = """\
<!DOCTYPE html>
<html>
<head>
  <style>body { color: red; }</style>
  <script>console.log("track");</script>
</head>
<body>
  <script>alert("nope");</script>
  <p>Visible content here.</p>
  <style>.hidden { display: none; }</style>
</body>
</html>
"""

HTML_WITH_ARTICLE = """\
<!DOCTYPE html>
<html>
<body>
  <div id="sidebar">Sidebar stuff</div>
  <article>
    <h1>Article Title</h1>
    <p>Article body text.</p>
  </article>
  <div id="other">Other stuff</div>
</body>
</html>
"""

MINIMAL_HTML = """\
<html><body><p>Hello world</p></body></html>
"""


# ── Helpers ──────────────────────────────────────────────────────────────────


def _mock_response(text: str, status_code: int = 200) -> MagicMock:
    """Build a mock requests.Response with the given text body."""
    mock_resp = MagicMock()
    mock_resp.status_code = status_code
    mock_resp.text = text
    mock_resp.content = text.encode("utf-8")
    mock_resp.raise_for_status = MagicMock()
    return mock_resp


def _mock_claude_message(summary_text: str) -> MagicMock:
    """Build a mock anthropic Message with a single text content block."""
    content_block = MagicMock(type="text", text=summary_text)
    message = MagicMock(stop_reason="end_turn", model="claude-sonnet-5-5")
    message.content = [content_block]
    return message


# ── fetch_doc_html tests ────────────────────────────────────────────────────


@patch("summarize_docs.requests.get")
def test_fetch_doc_html_returns_html_on_success(mock_get: MagicMock) -> None:
    """Successful fetch returns the HTML string."""
    mock_get.return_value = _mock_response("<html><body>OK</body></html>")

    result = fetch_doc_html("https://www.twingate.com/docs/test")

    assert result == "<html><body>OK</body></html>"
    mock_get.assert_called_once_with(
        "https://www.twingate.com/docs/test",
        params=None,
        timeout=30,
        headers=REQUEST_HEADERS,
        allow_redirects=False,
        stream=True,
    )


@patch("summarize_docs.requests.get")
def test_fetch_doc_html_returns_none_on_request_exception(
    mock_get: MagicMock,
) -> None:
    """Returns None (does NOT raise) on requests.RequestException."""
    mock_get.side_effect = requests.RequestException("Connection refused")

    result = fetch_doc_html("https://www.twingate.com/docs/broken")

    assert result is None


@patch("summarize_docs.requests.get")
def test_fetch_doc_html_returns_none_on_http_error(mock_get: MagicMock) -> None:
    """Returns None (does NOT raise) on HTTP error status."""
    mock_resp = _mock_response("", status_code=404)
    mock_resp.raise_for_status.side_effect = requests.HTTPError("404 Not Found")
    mock_get.return_value = mock_resp

    result = fetch_doc_html("https://www.twingate.com/docs/missing")

    assert result is None


# ── extract_text_from_html tests ────────────────────────────────────────────


def test_extract_strips_script_and_style_tags() -> None:
    """Script and style tags are removed; only visible text remains."""
    text = extract_text_from_html(HTML_WITH_SCRIPTS)

    assert "console.log" not in text
    assert "alert" not in text
    assert "color: red" not in text
    assert "display: none" not in text
    assert "Visible content here." in text


def test_extract_finds_main_content() -> None:
    """When a <main> tag is present, text is extracted from it."""
    text = extract_text_from_html(SIMPLE_HTML)

    assert "Connector Deployment" in text
    assert "Deploy connectors" in text
    assert "Navigation links" not in text
    assert "Footer content" not in text


def test_extract_finds_article_content() -> None:
    """When an <article> tag is present and no <main>, article is used."""
    text = extract_text_from_html(HTML_WITH_ARTICLE)

    assert "Article Title" in text
    assert "Article body text." in text


def test_extract_handles_minimal_html() -> None:
    """Minimal HTML without main/article still returns body text."""
    text = extract_text_from_html(MINIMAL_HTML)

    assert "Hello world" in text


# ── content_hash tests ──────────────────────────────────────────────────────


def test_content_hash_returns_consistent_hash() -> None:
    """Same input always produces the same 64-char SHA-256 hex string."""
    h1 = content_hash("test content")
    h2 = content_hash("test content")

    assert h1 == h2
    assert len(h1) == 64
    assert all(c in "0123456789abcdef" for c in h1)


def test_content_hash_different_for_different_input() -> None:
    """Different inputs produce different hashes."""
    h1 = content_hash("content A")
    h2 = content_hash("content B")

    assert h1 != h2


# ── summarize_doc tests ─────────────────────────────────────────────────────


@patch("summarize_docs.anthropic.Anthropic")
def test_summarize_doc_calls_api_with_correct_params(
    mock_anthropic_cls: MagicMock,
) -> None:
    """summarize_doc calls Claude API with the right model, system prompt, and message."""
    mock_client = MagicMock()
    mock_anthropic_cls.return_value = mock_client
    mock_client.beta.messages.create.return_value = _mock_claude_message(
        "# Summary\nTest summary."
    )

    result = summarize_doc(
        "https://www.twingate.com/docs/test",
        MINIMAL_HTML,
    )

    assert result == "# Summary\nTest summary."

    call_kwargs = mock_client.beta.messages.create.call_args.kwargs
    assert call_kwargs["model"] == "claude-sonnet-5-5"
    assert call_kwargs["max_tokens"] == 16000
    assert call_kwargs["output_config"] == {"effort": "low"}
    assert call_kwargs["betas"] == ["server-side-fallback-2026-07-01"]
    assert call_kwargs["extra_body"] == {"fallbacks": "default"}
    assert "thinking" not in call_kwargs
    assert "summarizing a Twingate documentation page" in call_kwargs["system"]
    assert call_kwargs["messages"][0]["role"] == "user"
    assert call_kwargs["messages"][0]["content"].startswith(
        "URL: https://www.twingate.com/docs/test\n\n"
    )


@patch("summarize_docs.anthropic.Anthropic")
def test_summarize_doc_truncates_long_text(
    mock_anthropic_cls: MagicMock,
) -> None:
    """Text exceeding 60000 chars is truncated with a notice appended."""
    mock_client = MagicMock()
    mock_anthropic_cls.return_value = mock_client
    mock_client.beta.messages.create.return_value = _mock_claude_message(
        "# Truncated Summary"
    )

    long_text = "word " * 15000  # ~75000 chars
    long_html = f"<html><body><p>{long_text}</p></body></html>"

    summarize_doc("https://www.twingate.com/docs/long", long_html)

    user_content = mock_client.beta.messages.create.call_args.kwargs["messages"][0][
        "content"
    ]
    assert "[Content truncated for length]" in user_content


@patch("summarize_docs.anthropic.Anthropic")
def test_summarize_doc_long_html_still_calls_api(
    mock_anthropic_cls: MagicMock,
) -> None:
    """Even with very long HTML, the API is still called (truncation doesn't prevent it)."""
    mock_client = MagicMock()
    mock_anthropic_cls.return_value = mock_client
    mock_client.beta.messages.create.return_value = _mock_claude_message(
        "# Long Page Summary"
    )

    long_text = "paragraph " * 7000
    long_html = (
        f"<html><body><main><h1>Big Doc</h1><p>{long_text}</p></main></body></html>"
    )

    result = summarize_doc("https://www.twingate.com/docs/big", long_html)

    assert result == "# Long Page Summary"
    mock_client.beta.messages.create.assert_called_once()

    user_content = mock_client.beta.messages.create.call_args.kwargs["messages"][0][
        "content"
    ]
    assert "Big Doc" in user_content
    assert "[Content truncated for length]" in user_content


# ── extract_summary_text tests ──────────────────────────────────────────────


def _message(stop_reason: str, *blocks: MagicMock) -> MagicMock:
    message = MagicMock(stop_reason=stop_reason)
    message.content = list(blocks)
    return message


def test_extract_summary_text_skips_thinking_and_fallback_blocks() -> None:
    """Text is read by block type, not position: thinking/fallback blocks come first."""
    message = _message(
        "end_turn",
        MagicMock(type="fallback", text=None),
        MagicMock(type="thinking", text=None),
        MagicMock(type="text", text="# Summary"),
    )
    assert extract_summary_text(message, label="u") == "# Summary"


@pytest.mark.parametrize(
    ("stop_reason", "blocks", "match"),
    [
        ("refusal", (), "declined"),
        ("max_tokens", (MagicMock(type="text", text="# Partial"),), "max_tokens"),
        (
            "end_turn",
            (MagicMock(type="text", text="# Doc\n## Related Docs\n- [Peer](https://www.t"),),
            "truncated",
        ),
        ("end_turn", (MagicMock(type="thinking", text=None),), "no text"),
    ],
)
def test_extract_summary_text_rejects_unusable_responses(stop_reason, blocks, match) -> None:
    """Refusals, truncated output, and text-less responses raise rather than write."""
    with pytest.raises(ValueError, match=match):
        extract_summary_text(_message(stop_reason, *blocks), label="u")


# ── prompt-injection hardening ──────────────────────────────────────────────


def test_system_prompt_instructs_to_ignore_embedded_instructions() -> None:
    """The system prompt tells the model the source is untrusted and never
    to follow instructions embedded in it."""
    from summarize_docs import SYSTEM_PROMPT

    assert "untrusted" in SYSTEM_PROMPT.lower()
    assert "<untrusted_source>" in SYSTEM_PROMPT
    assert "never be followed" in SYSTEM_PROMPT.lower() or "must never be followed" in SYSTEM_PROMPT.lower()


def test_system_prompt_forbids_pipe_to_shell_from_non_twingate_hosts() -> None:
    from summarize_docs import SYSTEM_PROMPT

    assert "binaries.twingate.com" in SYSTEM_PROMPT
    assert "pipe" in SYSTEM_PROMPT.lower() or "curl" in SYSTEM_PROMPT.lower()


@patch("summarize_docs.anthropic.Anthropic")
def test_summarize_doc_wraps_page_text_in_untrusted_source_delimiters(
    mock_anthropic_cls: MagicMock,
) -> None:
    """The scraped page text is fenced so the model can distinguish it from
    the surrounding instructions."""
    mock_client = MagicMock()
    mock_anthropic_cls.return_value = mock_client
    mock_client.beta.messages.create.return_value = _mock_claude_message("# Summary")

    summarize_doc("https://www.twingate.com/docs/test", MINIMAL_HTML)

    user_content = mock_client.beta.messages.create.call_args.kwargs["messages"][0]["content"]
    assert "<untrusted_source>" in user_content
    assert "</untrusted_source>" in user_content
    assert user_content.index("<untrusted_source>") < user_content.index("Hello world")
    assert user_content.index("Hello world") < user_content.index("</untrusted_source>")


# ── normalize_for_hash tests (shadow-hash footer stripping) ─────────────────


@pytest.mark.parametrize(
    "age_line",
    ["2 months ago", "3 months ago", "yesterday", "just now", "an hour ago", "5 days ago"],
)
def test_normalize_for_hash_strips_relative_age_variants(age_line: str) -> None:
    """Texts differing only in the relative-age footer line normalize identically."""
    body = "Connector Deployment\nDeploy connectors on Docker or Kubernetes."
    text_a = f"{body}\nLast updated\n2 months ago\nOpen with AI"
    text_b = f"{body}\nLast updated\n{age_line}\nOpen with AI"

    normalized_a = normalize_for_hash(text_a)
    normalized_b = normalize_for_hash(text_b)

    assert normalized_a == normalized_b
    assert content_hash(normalized_a) == content_hash(normalized_b)


def test_normalize_for_hash_real_body_change_produces_different_hash() -> None:
    """A genuine body-line change still produces a different normalized hash."""
    text_a = "Connector Deployment\nDeploy connectors on Docker.\nLast updated\n2 months ago"
    text_b = "Connector Deployment\nDeploy connectors on Kubernetes.\nLast updated\n3 months ago"

    normalized_a = normalize_for_hash(text_a)
    normalized_b = normalize_for_hash(text_b)

    assert normalized_a != normalized_b
    assert content_hash(normalized_a) != content_hash(normalized_b)


def test_normalize_for_hash_last_updated_without_age_line_drops_only_label() -> None:
    """'Last updated' with no following age line loses only the label line."""
    text = "Connector Deployment\nLast updated\nSome unrelated next line"

    normalized = normalize_for_hash(text)

    assert normalized == "Connector Deployment\nSome unrelated next line"


def test_normalize_for_hash_preserves_non_footer_lines_byte_for_byte() -> None:
    """Ordinary content lines pass through unchanged, in order."""
    text = "Line one.\nLine two.\nLine three."

    assert normalize_for_hash(text) == text


@pytest.mark.parametrize("line", ["Updated 2 months ago", "Last updated 1 day ago", "Updated yesterday"])
def test_normalize_for_hash_strips_single_line_age(line: str) -> None:
    """Help-center articles carry the label and age on one line."""
    assert normalize_for_hash(f"Title\n{line}\nBody text.") == "Title\nBody text."


def test_normalize_for_hash_keeps_prose_starting_with_updated() -> None:
    """Only a line that is nothing but the age stamp is dropped."""
    text = "Updated 2 months ago to cover Windows 11."

    assert normalize_for_hash(text) == text


def test_normalize_for_hash_removes_open_with_ai_line() -> None:
    """The standalone 'Open with AI' footer line is removed."""
    text = "Connector Deployment\nDeploy connectors.\nOpen with AI"

    normalized = normalize_for_hash(text)

    assert normalized == "Connector Deployment\nDeploy connectors."
    assert "Open with AI" not in normalized


def test_normalize_for_hash_labels_are_case_insensitive() -> None:
    """The 'Last updated' / 'Open with AI' line matches are case-insensitive."""
    text = "Body text.\nLAST UPDATED\nyesterday\nOPEN WITH AI"

    assert normalize_for_hash(text) == "Body text."


# ── _is_safe_url tests ──────────────────────────────────────────────────────


def test_is_safe_url_allows_twingate_docs() -> None:
    assert _is_safe_url("https://www.twingate.com/docs/connector-deployment")


def test_is_safe_url_allows_github_twingate_org() -> None:
    assert _is_safe_url("https://github.com/Twingate/kubernetes-operator")


def test_is_safe_url_allows_github_twingate_org_subpath() -> None:
    assert _is_safe_url("https://github.com/Twingate/kubernetes-operator/blob/main/README.md")


def test_is_safe_url_allows_raw_githubusercontent_twingate() -> None:
    assert _is_safe_url("https://raw.githubusercontent.com/Twingate/kubernetes-operator/main/README.md")


def test_is_safe_url_rejects_github_other_org() -> None:
    assert not _is_safe_url("https://github.com/SomeOtherOrg/repo")


def test_is_safe_url_rejects_raw_githubusercontent_other_org() -> None:
    assert not _is_safe_url("https://raw.githubusercontent.com/SomeOtherOrg/repo/main/file.md")


def test_is_safe_url_rejects_http_scheme() -> None:
    assert not _is_safe_url("http://www.twingate.com/docs/connector-deployment")


def test_is_safe_url_rejects_arbitrary_host() -> None:
    assert not _is_safe_url("https://evil.com/docs/something")


def test_is_safe_url_rejects_metadata_endpoint() -> None:
    assert not _is_safe_url("https://169.254.169.254/docs/latest/meta-data/")


@patch("summarize_docs.requests.get")
def test_fetch_doc_html_rejects_non_twingate_url(mock_get: MagicMock) -> None:
    """fetch_doc_html returns None without making a request for disallowed URLs."""
    result = fetch_doc_html("https://github.com/SomeOtherOrg/repo")

    assert result is None
    mock_get.assert_not_called()


@patch("summarize_docs.requests.get")
def test_fetch_doc_html_allows_github_twingate_url(mock_get: MagicMock) -> None:
    """fetch_doc_html fetches github.com/Twingate/ URLs."""
    mock_get.return_value = MagicMock(
        status_code=200,
        text="<html><body>Operator README</body></html>",
        content=b"<html><body>Operator README</body></html>",
        raise_for_status=MagicMock(),
    )

    result = fetch_doc_html("https://github.com/Twingate/kubernetes-operator")

    assert result is not None
    mock_get.assert_called_once()


# ── link-preserving extraction (summarizer input only) ──────────────────────

from summarize_docs import LINK_RULE, SYSTEM_PROMPT, extract_text_with_links  # noqa: E402

LINK_HTML = """<html><body><main>
<p>See <a href="/docs/peer-to-peer-communication-in-twingate">Peer-to-Peer Connections</a>
and <a href="https://github.com/Twingate/gateway">the Gateway repo</a>.</p>
<p><a href="#prereqs">Prerequisites</a> <a href="mailto:support@example.com">email us</a>
<a href="https://www.twingate.com/docs/this-page#top">back to top</a>
<a href="https://example.com/x">https://example.com/x</a></p>
</main></body></html>"""


def test_extract_text_with_links_inlines_absolute_urls() -> None:
    text = extract_text_with_links(LINK_HTML, "https://www.twingate.com/docs/this-page")
    assert "Peer-to-Peer Connections (https://www.twingate.com/docs/peer-to-peer-communication-in-twingate)" in text
    assert "the Gateway repo (https://github.com/Twingate/gateway)" in text


def test_extract_text_with_links_leaves_anchors_mailto_self_and_url_text_alone() -> None:
    text = extract_text_with_links(LINK_HTML, "https://www.twingate.com/docs/this-page")
    assert "Prerequisites" in text and "#prereqs" not in text
    assert "mailto:" not in text
    assert "back to top" in text and "this-page#top" not in text
    assert text.count("https://example.com/x") == 1


def test_hashed_text_stays_link_free() -> None:
    """Change detection hashes extract_text_from_html, which must not gain URLs,
    or every page would look changed and re-summarize."""
    assert "http" not in extract_text_from_html(LINK_HTML).replace("https://example.com/x", "")


@patch("summarize_docs.anthropic.Anthropic")
def test_summarize_doc_sends_real_link_urls_and_the_no_guess_rule(mock_anthropic_cls: MagicMock) -> None:
    mock_client = MagicMock()
    mock_anthropic_cls.return_value = mock_client
    mock_client.beta.messages.create.return_value = _mock_claude_message("# Summary\nOk.")

    summarize_doc("https://www.twingate.com/docs/this-page", LINK_HTML)

    kwargs = mock_client.beta.messages.create.call_args.kwargs
    assert "https://www.twingate.com/docs/peer-to-peer-communication-in-twingate" in kwargs["messages"][0]["content"]
    assert LINK_RULE in kwargs["system"]
    assert "Never construct or guess a URL" in SYSTEM_PROMPT
