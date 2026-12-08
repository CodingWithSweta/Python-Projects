# 1. importin the required librar
from spellchecker import SpellChecker

# 2. creating app class
class SpellCheckerApp:
    def __init__(self):
        self.spell = SpellChecker()

    def correct_text(self,text):
        words = text.split()     # hello world ['hello' 'world']
        corrected_words = []

        for word in words:
            corrected_word = self.spell.correction(word)
            if corrected_word != word.lower():
                print(f'Correcting "{word}" to "{corrected_word}"')
                corrected_words.append(corrected_word)

# 3. returning the corrected text
        return ''.join(corrected_words)
    
# 4. running the cirrected app
    def run(self):
        print("\n---Spell Checker---")

        while True:
            text = input('Enter text to check ( or type "exit" to quit):')

            if text.lower() == "exit":
                print('Closing the program....')
                break

            corrected_text = self.correct_text(text)
            print(f'Corrected Text : {corrected_text}')

# 5. running the main program
if __name__== "__main__":
    SpellCheckerApp().run()
    




