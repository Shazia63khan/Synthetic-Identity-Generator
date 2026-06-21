import pandas as pd
from scipy.stats import ks_2samp

class Validator:

    def compare_distributions(self, real_df, synthetic_df):

        results = []

        for col in real_df.columns:

            ks_stat, p_value = ks_2samp(
                real_df[col],
                synthetic_df[col]
            )

            results.append({
                "Feature": col,
                "KS Statistic": round(ks_stat, 4),
                "P Value": round(p_value, 4)
            })

        return pd.DataFrame(results)