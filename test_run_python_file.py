from functions.run_python_file import run_python_file

def test():
   
    tests =[
        ("calculator", "main.py"),               #should print the calculator's usage instructions
        ("calculator", "main.py", ["3 + 5"]),    #should run the calculator... which gives a kinda nasty rendered result
        ("calculator", "tests.py"),              #should run the calculator's tests successfully
        ("calculator", "../main.py"),            #this should return an error
        ("calculator", "nonexistent.py"),        #this should return an error
        ("calculator", "lorem.txt")             #this should return an error
    ]
    i = 1
    for dir, file, *args in tests:

        if args and isinstance(args[0], list):
            real_args = args[0]
        else:
            real_args = args if args else None

        result = run_python_file(dir, file, real_args)    
        print(f"Result for test {i} {tests[i-1]}:\n")
        print(result)
        print("-"*30)
        i+=1
if __name__ == "__main__":
    test()