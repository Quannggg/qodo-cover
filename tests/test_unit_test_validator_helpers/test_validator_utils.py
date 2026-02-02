import pytest
from unittest.mock import patch
from cover_agent.validator_utils.validator_utils import validate_initialization_params

# ==========================================
# 1. Test trường hợp thành công (Happy Path)
# ==========================================

@patch("os.path.exists")
def test_validate_params_success(mock_exists):
    """
    Test trường hợp mọi tham số đều hợp lệ.
    """
    # Giả lập file luôn tồn tại
    mock_exists.return_value = True

    # Gọi hàm với các tham số chuẩn
    # Không có exception nào được raise nghĩa là test pass
    validate_initialization_params(
        source_file_path="valid_file.py",
        desired_coverage=80,      # 0 <= 80 <= 100
        max_run_time_sec=10,      # > 0
        num_attempts=3,           # > 0
        max_fix_attempts=0        # >= 0 (0 là hợp lệ)
    )

# ==========================================
# 2. Test lỗi không tìm thấy file
# ==========================================

@patch("os.path.exists")
def test_source_file_not_found(mock_exists):
    """
    Test trường hợp file không tồn tại -> Phải raise FileNotFoundError.
    """
    # Giả lập file KHÔNG tồn tại
    mock_exists.return_value = False

    with pytest.raises(FileNotFoundError) as exc_info:
        validate_initialization_params(
            source_file_path="ghost_file.py",
            desired_coverage=80,
            max_run_time_sec=10,
            num_attempts=3,
            max_fix_attempts=2
        )
    
    assert "Source file not found" in str(exc_info.value)

# ==========================================
# 3. Test các lỗi giá trị (Validation Logic)
# ==========================================

# Sử dụng parametrize để test nhiều trường hợp sai mà không cần viết nhiều hàm
@pytest.mark.parametrize("coverage, runtime, attempts, fix_attempts, error_msg_fragment", [
    # Case: Coverage < 0
    (-1, 10, 1, 1, "desired_coverage must be between"),
    # Case: Coverage > 100
    (101, 10, 1, 1, "desired_coverage must be between"),
    # Case: Runtime = 0 (Lỗi vì phải > 0)
    (50, 0, 1, 1, "max_run_time_sec must be positive"),
    # Case: Runtime < 0
    (50, -5, 1, 1, "max_run_time_sec must be positive"),
    # Case: Num attempts = 0
    (50, 10, 0, 1, "num_attempts must be positive"),
    # Case: Fix attempts < 0
    (50, 10, 1, -1, "max_fix_attempts must be non-negative"),
])
@patch("os.path.exists")
def test_validate_params_value_errors(mock_exists, coverage, runtime, attempts, fix_attempts, error_msg_fragment):
    """
    Test tổng hợp các trường hợp tham số sai phạm vi.
    """
    # Luôn giả lập file tồn tại để vượt qua check đầu tiên
    mock_exists.return_value = True

    with pytest.raises(ValueError) as exc_info:
        validate_initialization_params(
            source_file_path="dummy.py",
            desired_coverage=coverage,
            max_run_time_sec=runtime,
            num_attempts=attempts,
            max_fix_attempts=fix_attempts
        )
    
    # Kiểm tra xem thông báo lỗi có đúng với từng trường hợp không
    assert error_msg_fragment in str(exc_info.value)

# ==========================================
# 4. Test các giá trị biên (Boundary Values)
# ==========================================

@patch("os.path.exists")
def test_boundary_values(mock_exists):
    """
    Test các giá trị nằm ngay sát mép giới hạn (vẫn hợp lệ).
    """
    mock_exists.return_value = True
    
    # Coverage = 0 (Biên dưới)
    validate_initialization_params("f.py", 0, 1, 1, 0)
    
    # Coverage = 100 (Biên trên)
    validate_initialization_params("f.py", 100, 1, 1, 0)
    
    # Fix attempts = 0 (Biên dưới, cho phép số 0)
    validate_initialization_params("f.py", 50, 1, 1, 0)