from morse_data import MORSE_CODE

def text_to_morse(text):
    # Convert text to uppercase consistently.
    text = text.upper()

    # Loop through each character and replace by morse code, if does not exist use "?".
    morse_list = [MORSE_CODE.get(char, "?") for char in text]
    return " ".join(morse_list)

