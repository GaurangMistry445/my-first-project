import pytest
import sys

def main():
    """
    Entry point to run pytest with optional arguments.
    Usage examples:
      python mainrunner.py                # run all tests
      python mainrunner.py tests/test_config.py   # run only test_config.py
      python mainrunner.py -m smoke       # run tests marked as 'smoke'
    """
    # Collect command-line arguments (excluding script name)
    pytest_args = sys.argv[1:]

    if not pytest_args:
        # Default: run all tests in tests/ folder
        pytest_args = ["-v", "--tb=short", "tests/"]

    # Run pytest with arguments
    pytest.main(pytest_args)

if __name__ == "__main__":
    main()
