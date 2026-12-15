from reviewer import MAX_CODE_CHARS, build_review_prompt, validate_code


def test_validate_code_rejects_empty_input():
    valid, message = validate_code("   ")
    assert valid is False
    assert "paste code" in message.lower()


def test_validate_code_accepts_source():
    valid, message = validate_code("print('Hello')")
    assert valid is True


def test_validate_code_rejects_oversized_input():
    valid, message = validate_code("x" * (MAX_CODE_CHARS + 1))
    assert valid is False
    assert "too long" in message.lower()


def test_prompt_contains_review_preferences_and_code():
    prompt = build_review_prompt(
        code="def add(a, b): return a + b",
        language="Python",
        review_type="Bug detection",
        detail="Detailed",
        context="A calculator function",
    )
    assert "Python" in prompt
    assert "Bug detection" in prompt
    assert "A calculator function" in prompt
    assert "def add" in prompt
