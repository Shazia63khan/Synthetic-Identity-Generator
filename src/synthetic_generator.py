from sklearn.mixture import GaussianMixture

class SyntheticDataGenerator:

    def __init__(self, n_components=3):
        self.model = GaussianMixture(
            n_components=n_components,
            random_state=42
        )

    def train(self, data):
        self.model.fit(data)

    def generate(self, n_samples):
        synthetic_data, _ = self.model.sample(n_samples)
        return synthetic_data