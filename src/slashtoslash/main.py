from slashtoslash.core.replace_backslashes_with_forward_slashes import replace_backslashes_with_forward_slashes

def main():
    print("-- SlashToSlash --")

    path = input("Enter the Path \n> ").strip()
    result: str = replace_backslashes_with_forward_slashes(path)

    print()
    print(result)

if __name__ == "__main__":
    main()