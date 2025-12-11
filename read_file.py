# with open("raise.txt", "a+") as f:
#     f.write("\nYou raise me up, to more than I can be.")
#     f.seek(0)  # Move the file pointer to the beginning
#     content = f.read()
#     print(content)

with open("raise.txt") as f:
    for line in f:
        print(line.strip())  # 使用 strip() 去除行末的换行符