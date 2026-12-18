import socket
import os

from start import parse_args, is_port_in_use, resolve_python_path


def test_parse_args_defaults():
    args = parse_args([])
    assert args.no_backend is False
    assert args.no_frontend is False
    assert args.no_daemon is False
    assert args.no_open is False
    assert args.port_backend == 8000
    assert args.port_frontend == 3000


def test_parse_args_overrides():
    args = parse_args(["--no-frontend", "--no-daemon", "--port-backend", "9000"])
    assert args.no_backend is False
    assert args.no_frontend is True
    assert args.no_daemon is True
    assert args.port_backend == 9000


def test_is_port_in_use():
    # Bind and listen on a dummy socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.bind(("127.0.0.1", 0))
    sock.listen(1)
    port = sock.getsockname()[1]
    
    assert is_port_in_use(port) is True
    sock.close()
    assert is_port_in_use(port) is False


def test_resolve_python_path():
    py_path = resolve_python_path()
    assert os.path.exists(py_path)
