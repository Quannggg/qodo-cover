import pytest
from cover_agent.validator_utils.insert_utils import insert_test_code

# Case 1: Trường hợp hoàn hảo (Happy Path)
# Chèn cả import và test code vào đúng chỗ
def test_insert_imports_and_code_success():
    original = """import os
def main():
    print("Hello")"""
    
    new_imports = "import sys"
    new_test = """def test_main():
    assert True"""
    
    # Kịch bản: Chèn import vào dòng 1 (sau import os)
    # Chèn test vào dòng 3 (sau hàm main)
    # Lưu ý: Khi chèn import, dòng chèn test sẽ bị đẩy xuống 1 dòng
    result = insert_test_code(
        original_content=original,
        test_code_indented=new_test,
        additional_imports=new_imports,
        import_index=1, 
        test_index=3 
    )

    expected = """import os
import sys
def main():
    print("Hello")
def test_main():
    assert True"""
    
    assert result.strip() == expected.strip()

# Case 2: Tự động lọc import trùng lặp (Deduplication)
def test_skip_duplicate_imports():
    original = "import os\nimport sys"
    
    # 'import os' đã có, 'import json' chưa có
    new_imports = "import os\nimport json"
    new_test = "def test_x(): pass"
    
    result = insert_test_code(
        original_content=original,
        test_code_indented=new_test,
        additional_imports=new_imports,
        import_index=0,
        test_index=2
    )
    
    # Mong đợi: Chỉ chèn thêm 'import json', không chèn lại 'import os'
    assert "import json" in result
    assert result.count("import os") == 1 # Chỉ xuất hiện 1 lần

# Case 3: Tính toán lại vị trí (Index Shifting)
# Đây là logic quan trọng nhất cần test
def test_index_shifting_logic():
    original = """line1
line2
line3"""
    
    # Chèn 2 dòng imports vào đầu (index 0)
    new_imports = "import A\nimport B"
    new_test = "TEST_CODE"
    
    # Muốn chèn test sau line2 (vốn là index 2)
    # Nhưng vì chèn 2 dòng import ở trên, test phải nằm ở index 4 mới đúng
    result = insert_test_code(
        original_content=original,
        test_code_indented=new_test,
        additional_imports=new_imports,
        import_index=0,
        test_index=2
    )
    
    lines = result.split("\n")
    # Cấu trúc mong đợi:
    # 0: import A
    # 1: import B
    # 2: line1
    # 3: line2
    # 4: TEST_CODE  <-- Phải nằm ở đây
    # 5: line3
    
    assert lines[4] == "TEST_CODE"

# Case 4: Không có imports (Chỉ chèn test)
def test_insert_only_test_code():
    original = "line1"
    new_test = "test"
    
    result = insert_test_code(
        original_content=original,
        test_code_indented=new_test,
        additional_imports="", # Rỗng
        import_index=0,
        test_index=1
    )
    
    expected = "line1\ntest"
    assert result.strip() == expected.strip()

# Case 5: Input rỗng hoặc sai (Edge Cases)
def test_missing_test_code_returns_empty_or_original():
    # Tùy thuộc vào logic hàm của bạn xử lý thế nào khi test_code rỗng
    # Ở hàm gốc của bạn, nó return ""
    result = insert_test_code("content", "", "import a", 0, 0)
    assert result == ""