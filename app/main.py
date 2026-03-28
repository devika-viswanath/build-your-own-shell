import sys
import os
import subprocess

def find_executable(cmd):
    path = os.environ.get("PATH", "")
    dirs = path.split(":")

    for d in dirs:
        full_path = os.path.join(d, cmd)
        if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
            return full_path

    return None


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

            if arg in ["echo", "exit", "type"]:
                print(f"{arg} is a shell builtin")
            else:
                path = find_executable(arg)
                if path:
                    print(f"{arg} is {path}")
                else:
                    print(f"{arg}: not found")

        else:
            # 🔥 NEW PART: RUN PROGRAM

            parts = command.split()
            cmd = parts[0]

            path = find_executable(cmd)

            if path:
                try:
                    subprocess.run(parts)
                except Exception:
                    print(f"{cmd}: command not found")
            else:
                print(f"{cmd}: command not found")


if __name__ == "__main__":
    main()
