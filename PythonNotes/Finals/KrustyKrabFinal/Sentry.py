# Sentry.py

class Sentry:
    # Returns the string of the matching valid input to what the user typed in
    # Valid inputs should all be strings formatted in Title Case
    @staticmethod
    def getValidUserInput(question: str, validResponses: list[str]):
        userInput = input(question).strip().title() # Remove leading and trailing spaces and turn into Title Case

        # While what the user has typed in is invalid, ask for it again
        while not userInput in validResponses:
            print(f"Arg! Ye must be a wee bit confused in yer noggin.\nLet's try that again.")
            userInput = input(question).strip().title()
        
        return userInput