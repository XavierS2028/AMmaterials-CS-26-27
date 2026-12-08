# Sentry.py

class Sentry:
    # Valid inputs should all be strings formatted in Title Case
    def getValidUserInput(question: str, validResponses: list[str]):
        userInput = input(question).strip().title() # Remove leading and trailing spaces and turn into Title Case
        
        while not userInput in validResponses:
            print(f"Arg! Ye must be a wee bit confused in yer noggin.\nLet's try that again.")
            userInput = input(question).strip().title()
        
        return userInput