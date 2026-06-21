import matplotlib.pyplot as plt

class Visualizer:

    def plot_feature(
        self,
        real_df,
        synthetic_df,
        feature
    ):

        plt.hist(
            real_df[feature],
            alpha=0.5,
            label="Real"
        )

        plt.hist(
            synthetic_df[feature],
            alpha=0.5,
            label="Synthetic"
        )

        plt.legend()
        plt.title(feature)
        plt.show()