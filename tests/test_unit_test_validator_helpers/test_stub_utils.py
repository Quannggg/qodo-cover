import pytest
import textwrap
from cover_agent.validator_utils.stub_utils import is_trivial_stub

def test_basic_pass_stub():
    """Test trường hợp chỉ có đúng lệnh pass."""
    code = textwrap.dedent("""
        def test_example():
            pass
    """)
    assert is_trivial_stub(code) is True

def test_pass_with_comments():
    """Test trường hợp pass kèm comment (vẫn là stub)."""
    code = textwrap.dedent("""
        def test_todo():
            # TODO: Implement later
            # This is just a placeholder
            pass
    """)
    assert is_trivial_stub(code) is True

def test_pass_with_print():
    """Test trường hợp có 1 dòng print và 1 pass (Vẫn coi là stub vì <= 2 dòng logic)."""
    code = textwrap.dedent("""
        def test_log():
            print("Running test")
            pass
    """)
    assert is_trivial_stub(code) is True

def test_empty_function_body():
    """Test hàm rỗng hoàn toàn (không có code logic)."""
    code = textwrap.dedent("""
        def test_empty():
            
    """)
    assert is_trivial_stub(code) is True

def test_real_assertion():
    """Test code có logic kiểm thử thật."""
    code = textwrap.dedent("""
        def test_math():
            x = 1 + 1
            assert x == 2
    """)
    assert is_trivial_stub(code) is False

def test_only_assertion():
    """Test code chỉ có 1 dòng nhưng là assertion (Quan trọng)."""
    code = textwrap.dedent("""
        def test_simple():
            assert True
    """)
    assert is_trivial_stub(code) is False

def test_variable_named_password():
    """
    Test biến chứa chữ 'pass' (ví dụ 'password').
    Code cũ bị lỗi chỗ này (trả về True). Code mới phải trả về False.
    """
    code = textwrap.dedent("""
        def test_login():
            password = "123" 
            assert login(password)
    """)
    assert is_trivial_stub(code) is False

def test_variable_passed():
    """Test biến tên là 'passed'."""
    code = textwrap.dedent("""
        def test_status():
            is_passed = True
            assert is_passed
    """)
    assert is_trivial_stub(code) is False

def test_empty_string_input():
    """Test đầu vào là chuỗi rỗng."""
    assert is_trivial_stub("") is True

def test_input_with_only_comments():
    """Test đầu vào chỉ toàn comment."""
    code = """
    # Just a comment
    # Another comment
    """
    assert is_trivial_stub(code) is True

def test_input_without_def():
    """Test đoạn code không có 'def' (chỉ có body)."""
    code = "pass"
    assert is_trivial_stub(code) is True

def test_input_without_def_real_code():
    """Test đoạn code không có 'def' nhưng là code thật."""
    code = "x = 1\nassert x"
    assert is_trivial_stub(code) is False