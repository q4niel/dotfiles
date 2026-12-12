import os
import pathlib
import subprocess

def main() -> None:
    os.chdir(pathlib.Path(__file__).parent)

    systems: list[str] = os.listdir("systems")

    index: int = 0
    for system in systems:
        print(f"{index}: {system}")
        index += 1

    linkSystem(systems [
        int(input("\nSelect System: "))
    ])

    linkGlobal(input("\nWho are you, local user: "))

    return#main

def linkSystem(system: str) -> None:
    print(f"\nCreating symlinks for {system}...")

    for program in os.scandir(parent:= f"systems/{system}"):
        for entry in os.scandir(f"{parent}/{program.name}"):
            createSymlink (
                f"{os.getcwd()}/systems/{system}/{program.name}/{entry.name}",
                f"{os.getcwd()}/global/{program.name}/{entry.name}"
            )

    return#link

def linkGlobal(user: str) -> None:
    print(f"\nCreating symlinks for {user}...")

    for program in os.scandir("global"):
        createSymlink (
            absProg:= f"{os.getcwd()}/global/{program.name}",
            f"/home/{user}/.config/{program.name}"
        )

        if os.path.exists(onLink:= f"{absProg}/_on_link.sh"):
            subprocess.run(["sh", onLink])

    return#linkGlobal

def createSymlink(target: str, link: str) -> None:
    if os.path.exists(link):
        os.remove(link)

    subprocess.run ([
        "ln",
        "-s",
        target,
        link
    ])

    return#createSymlink

if __name__ == "__main__": main()