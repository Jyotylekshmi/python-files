import sys


def ft_command_quest() -> None:
    argv = sys.argv
    argc = len(argv)
    print("=== Command Quest ===")
    if (argc == 1):
        print("No arguments provided!")
    else:
        print(f"Program name: {argv[0]}")
        print(f"Arguments received:{argc}")
    i = 0
    while (i < argc-1):
        print(f"Argument {i+1}:{argv[i+1]}")
        i = i+1
    print(f"Total arguments: {argc}\n")


if __name__ == "__main__":
    ft_command_quest()
