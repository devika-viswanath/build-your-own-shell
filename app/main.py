import sys
import os

def main():
    while True:
        sys.stdout.write("$ ")
        sys.stdout.flush()

        command = input()

        if command == "exit":
            break

        elif command.startswith("echo "):
            print(command[5:])

        elif command.startswith("type "):
            arg = command[5:]

            # Step 1: check builtins
            if arg in ["echo", "exit", "type"]:
                print(f"{arg} is a shell builtin")

            else:
                # Step 2: search in PATH
                path = os.environ.get("PATH", "")
                dirs = path.split(":")

                found = False

                for d in dirs:
                    full_path = os.path.join(d, arg)

                    if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
                        print(f"{arg} is {full_path}")
                        found = True
                        break

                # Step 3: not found
                if not found:
                    print(f"{arg}: not found")

        else:
            print(f"{command}: command not found")

if __name__ == "__main__":
    main()
