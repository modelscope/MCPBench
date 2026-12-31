import json

import pytest

from langProBe.program_utils import response_parsing


def test_literal_closing_tag_inside_search_argument():
    calls = []
    queries = ['How do I write "</tool>"?', 'another search']
    for query in queries:
        payload = {"server_name": "web", "tool_name": "search", "inputs": {"q": query}}
        calls.append("<tool>\n" + json.dumps(payload) + "\n</tool>")
    text = "Searching...\n" + "\n".join(calls)
    parsed = response_parsing(text)
    assert not parsed.shutdown
    assert parsed.raw_content == text
    assert [call.mcp_args["q"] for call in parsed.mcps] == queries


def test_final_answer_and_invalid_payload():
    assert response_parsing("Final answer").shutdown
    with pytest.raises(json.JSONDecodeError):
        response_parsing("<tool>{} trailing data</tool>")
