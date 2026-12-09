import os
import shutil
from pathlib import Path
import argparse
import re

BLIND75 = Path(__file__).parent.absolute() / "leetcode" / "blind75"
EXCLUSIONS = ["in", "a", "of", "with"]
TEMPLATE_DIR = BLIND75 / "00_template"

CURR_NUM = max(folder.split("_")[0] for folder in os.listdir(BLIND75))
NEW_NUM = str(int(CURR_NUM) + 1).zfill(2)


def main() -> None:

    parser = argparse.ArgumentParser(description="Specify the leetcode problem here")
    parser.add_argument("-n", "--name", type=str, required=False)
    args = parser.parse_args()

    USER_INPUT = (
        args.name if args.name else input("Enter the name of the folder / problem: ")
    )
    USER_INPUT = re.sub(r"\s{2,}", " ", USER_INPUT)
    USER_INPUT = " ".join(
        word.title() if word not in EXCLUSIONS else word.lower()
        for word in USER_INPUT.strip().split()
    )
    ABBRV_INPUT = USER_INPUT.lower().replace(" ", "_")
    NEW_DIR = BLIND75 / f"{NEW_NUM}_{ABBRV_INPUT}"

    # make the new folder and copy files over
    os.makedirs(NEW_DIR)

    for file_name in os.listdir(TEMPLATE_DIR):
        src_file = TEMPLATE_DIR / file_name
        dest_file = NEW_DIR / file_name
        shutil.copy(src_file, dest_file)

    # convert file contents and names
    with open(NEW_DIR / "template.py", "r") as file:
        contents = file.read()

    update_py = contents.replace("template", ABBRV_INPUT)

    with open(NEW_DIR / "template.py", "w") as file:
        file.write(update_py)

    shutil.move(NEW_DIR / "template.py", NEW_DIR / f"{ABBRV_INPUT}.py")

    with open(NEW_DIR / "test_template.py", "r") as file:
        test_contents = file.read()

    update_test = test_contents.replace("template", ABBRV_INPUT)

    with open(NEW_DIR / "test_template.py", "w") as file:
        file.write(update_test)

    shutil.move(NEW_DIR / "test_template.py", NEW_DIR / f"test_{ABBRV_INPUT}.py")

    with open(NEW_DIR / "README.md", "r") as file:
        doc_contents = file.read()

    update_doc = doc_contents.replace("template", USER_INPUT)

    with open(NEW_DIR / "README.md", "w") as file:
        file.write(update_doc)

    return


if __name__ == "__main__":
    main()
