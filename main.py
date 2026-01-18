import os
import sys

class Text_info:

    def __init__(self, file_path):
        self.text = self.read_file(file_path)
        self.text_words_number()
        self.text_letters_number()
        self.average_words_length()
        self.get_most_common_word()

    def text_words_number(self):
        words = 0
        counter = {}
        clean_text = self.text.replace(",", "").replace(".", "")
        for word in clean_text.split():
            words += 1
            if word in counter:
                counter[word] += 1
                continue
            counter[word] = 1
        self.words = words
        self.words_counter = counter

    
    def text_letters_number(self):
        self.formated_text = self.text.replace(" ", "").replace(",", "").replace(".", "")
        letters = 0
        for _ in self.formated_text:
            letters += 1
        self.letters = letters

    def average_words_length(self):
        if not self.formated_text:
            return 0
        self.average_length = round((self.letters / self.words), 1)

    def get_most_common_word(self):
        
        the_highest = 0
        for number in self.words_counter.values():
            if number > the_highest:
                the_highest = number

        for word, count in self.words_counter.items():
            if count == the_highest:
                self.most_common_word = [word, count]
                break

    def read_file(self, file_path):
        if os.path.exists(file_path):
            if not file_path.endswith(".txt"):
                print("Sciezka musi prowadzic to pliku .txt")
                sys.exit()

            with open(file_path, "r", encoding="utf-8") as file:
                return file.read().lower()

        else:
            print("Niepoprawna sciezka. Plik nie istnieje.")
            sys.exit()
    
    def show_text_stats(self):
        if not self.formated_text:
            print("Plik tekstowy jest pusty")
            return
        print("--- STATYSTYKI ---")
        print(f"Liczba słów: {self.words}")
        print(f"Liczba liter: {self.letters}")
        print(f"Najczęstsze słowo: {self.most_common_word[0]} (wystąpiło {self.most_common_word[1]} razy)")
        print(f"Średnia długość słowa: {self.average_length}")
        print("------------------")

if __name__ == "__main__":
    print("="*10 + " Smart Word Counter " + "="*10)

    file_path = input("\nPodaj sciezkę do pliku .txt: ").strip()
    text_info = Text_info(file_path)
    text_info.show_text_stats()