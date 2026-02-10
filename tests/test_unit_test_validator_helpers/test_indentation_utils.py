import pytest
import textwrap
from cover_agent.validator_utils.indentation_utils import prepare_test_code_with_indentation

def test_basic_indentation():
    """Test trường hợp cơ bản: Code chưa thụt, cần thụt vào 4 spaces."""
    raw_code = "print('hello')"
    needed_indent = 4
    
    expected = "\n    print('hello')\n"
    
    assert prepare_test_code_with_indentation(needed_indent, raw_code) == expected

def test_multiline_indentation():
    """Test với code nhiều dòng: Phải thụt vào tất cả các dòng."""
    raw_code = textwrap.dedent("""\
    def test_example():
        assert True
    """)
    needed_indent = 4
    
    # Logic: Dòng 1 thụt thêm 4, dòng 2 (vốn đã có 4) thụt thêm 4 -> thành 8
    # Tuy nhiên, hàm của bạn tính initial_indent dựa trên dòng đầu tiên.
    # Dòng 1: indent=0. Delta = 4 - 0 = 4.
    # Kết quả: Cộng thêm 4 space vào đầu MỌI dòng.
    
    expected = "\n    def test_example():\n        assert True\n"
    
    assert prepare_test_code_with_indentation(needed_indent, raw_code) == expected

def test_already_indented_match():
    """Test khi code đã thụt đúng bằng mức yêu cầu -> Không thay đổi gì thêm."""
    raw_code = "    print('hello')"
    needed_indent = 4
    
    # Initial indent = 4. Delta = 4 - 4 = 0.
    # Không vào if, chỉ wrap \n
    expected = "\n    print('hello')\n"
    
    assert prepare_test_code_with_indentation(needed_indent, raw_code) == expected

def test_already_indented_more_than_needed():
    """
    Test trường hợp code đang thụt sâu hơn mức yêu cầu.
    Lưu ý: Logic hiện tại (delta > 0) sẽ KHÔNG giảm thụt đầu dòng (unindent/dedent).
    """
    raw_code = "        print('hello')" # Đang thụt 8
    needed_indent = 4
    
    # Initial = 8. Needed = 4. Delta = -4.
    # Delta < 0 nên không làm gì cả.
    expected = "\n        print('hello')\n"
    
    assert prepare_test_code_with_indentation(needed_indent, raw_code) == expected

def test_increase_indentation():
    """Test trường hợp code đã thụt 1 ít, cần thụt thêm nữa."""
    raw_code = "  print('hello')" # Đang thụt 2
    needed_indent = 4
    
    # Initial = 2. Needed = 4. Delta = 2.
    # Thêm 2 space vào đầu.
    expected = "\n    print('hello')\n"
    
    assert prepare_test_code_with_indentation(needed_indent, raw_code) == expected

def test_zero_needed_indent():
    """Test khi không yêu cầu thụt đầu dòng (needed = 0)."""
    raw_code = "print('hello')"
    needed_indent = 0
    
    expected = "\nprint('hello')\n"
    
    assert prepare_test_code_with_indentation(needed_indent, raw_code) == expected

def test_cleanup_newlines():
    """Test việc hàm tự động xóa dòng trống thừa ở đầu/cuối trước khi wrap."""
    raw_code = "\n\nprint('hello')\n\n"
    needed_indent = 4
    
    # Hàm có .strip('\n') nên các dòng trống thừa sẽ bị bỏ, sau đó mới bọc \n mới
    expected = "\n    print('hello')\n"
    
    assert prepare_test_code_with_indentation(needed_indent, raw_code) == expected

def test_empty_string():
    """Test với chuỗi rỗng."""
    raw_code = ""
    needed_indent = 4
    
    # Code split ra list rỗng hoặc list chứa chuỗi rỗng tùy implementation
    # Nhưng kết quả cuối cùng vẫn là \n + nội dung + \n
    # Với input rỗng, .strip('\n') sẽ ra rỗng.
    expected = "\n\n"
    
    assert prepare_test_code_with_indentation(needed_indent, raw_code) == expected