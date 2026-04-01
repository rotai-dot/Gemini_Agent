from functions.get_file_content import get_file_content
from config import MAX_CHARS

def test():
    print ("Testing Lorem.txt")
    result = get_file_content("calculator", "lorem.txt")
    truncated_msg = f'[...File "lorem.txt" truncated at {MAX_CHARS} characters]'
    truncated_msg_lenght = len(truncated_msg)

    if len(result) >= MAX_CHARS + truncated_msg_lenght and truncated_msg in result:
        print("Test passed:") 
        print(f'length: {len(result)}')
        print('truncation message is included in the output')
    
    elif len(result) >= MAX_CHARS + truncated_msg_lenght and not truncated_msg in result:
      print("test failed:")
      print(f"length correct but the truncation message is NOT in the output")
    
    elif not MAX_CHARS < len(result) < MAX_CHARS + truncated_msg_lenght:
      print(f"test failed, number of characters not correct: {len(result)}")
    
    else:
      print("Test failed, reason unknown")

    test_cases = [
        ("calculator", "main.py"),
        ("calculator", "pkg/calculator.py"),
        ("calculator", "/bin/cat"),
        ("calculator", "pkg/does_not_exist.py")
    ]

    for path, file in test_cases:
       print("-" * 30)
       print(f"testing {file}:" )
       print(get_file_content(path, file))

if __name__ == "__main__":
    test()