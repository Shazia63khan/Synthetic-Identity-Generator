import pandas as pd

from data_loader import DataLoader
from synthetic_generator import SyntheticDataGenerator
from validator import Validator


def main():

    loader = DataLoader()

    real_data = loader.load_data()

    generator = SyntheticDataGenerator()

    generator.train(real_data)

    synthetic_data = generator.generate(
        len(real_data)
    )

    synthetic_df = pd.DataFrame(
        synthetic_data,
        columns=real_data.columns
    )

    validator = Validator()

    results = validator.compare_distributions(
        real_data,
        synthetic_df
    )

    print("\nValidation Results\n")
    print(results)

    synthetic_df.to_csv(
        "synthetic_data.csv",
        index=False
    )

    print("\nSynthetic dataset saved.")


if __name__ == "__main__":
    main()