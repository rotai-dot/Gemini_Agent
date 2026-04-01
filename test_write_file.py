from functions.write_files import write_file



def test():

    test_cases =[
        ("calculator", "lorem.txt", "wait, this isn't lorem ipsum"),
        ("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
        ("calculator", "/tmp/temp.txt", "this should not be allowed")
    ]

    print("-"*30)
    for path, file, message in test_cases:
        print(f'trying to write: "{message}" in file: "{file}"')
        print(write_file(path, file, message))
        print("-"*30)






if __name__ == "__main__":
    test()