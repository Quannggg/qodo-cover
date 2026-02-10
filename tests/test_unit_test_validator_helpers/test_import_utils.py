import pytest
from cover_agent.validator_utils.import_utils import clean_imports

@pytest.mark.parametrize("input_str, expected_output", [
    # Case 1: Chuỗi bình thường, không có ngoặc kép bao quanh
    ("import os", "import os"),
    ("import os\nimport sys", "import os\nimport sys"),

    # Case 2: Chuỗi bị bao quanh bởi ngoặc kép (Logic chính cần test)
    ('"import os"', "import os"),
    ('"import os\nimport sys"', "import os\nimport sys"),

    # Case 3: Khoảng trắng thừa bên trong ngoặc kép
    ('"  import os  "', "  import os  "), 
    # Lưu ý: strip('"') chỉ xóa ngoặc kép, không xóa khoảng trắng bên trong

    # Case 4: Chuỗi rỗng
    ("", ""),

    # Case 5: Chuỗi đặc biệt '""' (theo logic code của bạn)
    ('""', ""), 
    
    # Case 6: Trường hợp nhiều ngoặc kép chồng chéo (Edge case)
    # Hàm .strip('"') sẽ xóa hết ngoặc kép ở đầu và cuối
    ('""import os""', "import os"), 
    
    # Case 7: Chuỗi có ngoặc kép nhưng chỉ ở 1 đầu (Không thỏa mãn điều kiện if đầu tiên)
    ('"import os', '"import os'),
    ('import os"', 'import os"'),
])
def test_clean_imports(input_str, expected_output):
    """
    Kiểm tra hàm clean_imports với nhiều kịch bản đầu vào khác nhau.
    """
    assert clean_imports(input_str) == expected_output

def test_clean_imports_none():
    """
    Kiểm tra trường hợp input là None (nếu cần thiết).
    Dựa trên code: 'if imports_str' sẽ fail, trả về None.
    """
    assert clean_imports(None) is None