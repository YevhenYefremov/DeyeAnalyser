from config import INPUT_DIR
from core.loader import load_excel


def main():

    files = sorted(INPUT_DIR.glob("*.xlsx"))

    if len(files) == 0:
        print("No Excel files found.")
        return

    datasets = []

    for file in files:
        datasets.append(load_excel(file))

    print()

    print("Loaded datasets:")

    for data in datasets:

        print(
            f"{data.name}: "
            f"{len(data.dataframe)} rows"
        )


if __name__ == "__main__":
    main()
