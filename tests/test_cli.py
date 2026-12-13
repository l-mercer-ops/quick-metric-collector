from metric_collector.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_785454():
    raw = [" amber ", "cobalt\n", "  ", "delta"]
    assert process_data(raw) == ["amber", "cobalt", "delta"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
