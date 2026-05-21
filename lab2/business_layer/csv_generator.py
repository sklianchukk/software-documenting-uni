import pandas as pd
from faker import Faker
import random

fake = Faker()


class CsvGenerator:

    def generate_data(self):

        rows = []

        categories = ["Games", "Education", "Finance", "Music", "Health", "Shopping"]

        for _ in range(1000):

            rows.append(
                {
                    "title": fake.word() + " app",
                    "category": random.choice(categories),
                    "developer": fake.company(),
                    "rating": round(random.uniform(1, 5), 1),
                    "downloads": random.randint(1000, 5000000),
                }
            )

        return pd.DataFrame(rows)
