import dashboard


def test_print_hello_output_message(capsys):
    dashboard.print_Hello()
    captured = capsys.readouterr()
    assert captured.out.strip() == "Hello world"
