from scripts.evaluate_asr import error_rate, normalize


def test_persian_normalization_unifies_arabic_characters():
    assert normalize("كريم يحيى") == normalize("کریم یحیی")


def test_error_rate_returns_zero_for_identical_text():
    text = normalize("سلام دنیا")
    assert error_rate(text, text, "word") == 0
    assert error_rate(text, text, "char") == 0


def test_error_rate_detects_word_substitution():
    assert error_rate("سلام دنیا", "سلام ایران", "word") == 0.5
