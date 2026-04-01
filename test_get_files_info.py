from functions.get_files_info import get_files_info

def test():
   
    tests =[
        ("current directory", "calculator", "."),
        ("'pkg' directory", "calculator", "pkg"),
        ("'/bin' directory", "calculator", "/bin"),
        ("'../' directory", "calculator", "../")
    ]

    for name, dir, target_dir in tests:

        result = get_files_info(dir, target_dir)    
        print(f"Result for {name}:")
        print(result)
        print("-"*30)

if __name__ == "__main__":
    test()