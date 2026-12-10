import json

class TextExpertSystem:
    def __init__(self, json_filename):
        with open(json_filename, "r", encoding='utf-8') as f:
            self.knowledge_base = json.load(f)

    def find_best_match(self, user_input):
        # Превръщаме входа на потребителя в малки букви и на думи
        user_words = set(user_input.lower().split())

        best_match = None
        max_score = 0

        # Търсене на съвпадение за всеки подарък
        for item in self.knowledge_base:
            keywords = set(item["keywords"])
            # Преброяване колко думи от потребителя се съдържат в ключовите думи на подаръка
            score = len(user_words.intersection(keywords))

            if score > max_score:
                max_score = score
                best_match = item["gift"]
        if max_score > 0:
            return f"Най-доброто предположение е:\n {best_match} (Съвпадение по ключови думи)"
        else:
            return f"Не успях да отгатна точно по Вашето описание. Моля, опитайте с повече детайли."
        
