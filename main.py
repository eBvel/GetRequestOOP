import random
import requests


class TestJoke:

    url="https://api.chucknorris.io"

    def test_create_random_joke(self, category):
        print("\nСТАРТ ТЕСТА")
        name = "Chuck"
        request_url = f"{self.url}/jokes/random?category={category}"
        response = requests.get(request_url)
        print(f"RESPONSE:\n{response.json()}")

        assert response.status_code == 200, ""
        print(f"PASSED: Статус код: {response.status_code} - корректен.")

        assert response.json()['categories'] == [category]
        print(f"PASSED: Категория '{category}' - корректная.")

        joke = response.json()['value']
        assert name in joke
        print(f"PASSED: Шутка содержит имя: {name}\nШУТКА: {joke}")

        print("КОНЕЦ ТЕСТА")


categories = [
    "animal",
    "career",
    "celebrity",
    "dev",
    "explicit",
    "fashion",
    "food",
    "history",
    "money",
    "movie",
    "music",
    "political",
    "religion",
    "science",
    "sport",
    "travel"
]
# Выбираем случайную категорию из списка категорий.
random_category = categories[random.randint(0, len(categories) - 1)]
test_joke = TestJoke()
test_joke.test_create_random_joke(random_category)