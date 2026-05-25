import os
from hashing import calculate_hash


def save_baseline(filepath, file_hash):

    with open("baseline.txt", "a") as baseline:

        baseline.write(f"{filepath}={file_hash}\n")


def get_baseline_hash(filepath):

    with open("baseline.txt", "r") as baseline:

        for line in baseline:

            saved_path, saved_hash = line.strip().split("=")

            if saved_path == filepath:

                return saved_hash

    return None


def initialize_baseline():

    open("baseline.txt", "w").close()

    folder = "important-files"

    for filename in os.listdir(folder):

        filepath = os.path.join(folder, filename)

        if os.path.isfile(filepath):

            file_hash = calculate_hash(filepath)

            save_baseline(filepath, file_hash)

            print(f"Baseline added: {filepath}")