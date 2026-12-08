
import re

# ---------------------------------
# AI WRITING ASSISTANT
# ---------------------------------

def generate_essay(topic):

    essay = f"""
    TITLE: {topic}

    INTRODUCTION:

    {topic} is an important topic in today's world.
    It has a significant impact on society and human life.
    Understanding this subject helps us gain knowledge
    and develop awareness.

    MAIN BODY:

    There are several aspects of {topic} that need
    to be understood. It provides various opportunities
    for development and improvement.

    It is also important to understand the challenges
    associated with {topic}. Proper planning, awareness
    and effective implementation can help overcome
    these challenges.

    CONCLUSION:

    In conclusion, {topic} plays an important role
    in modern society. A better understanding of
    this subject can contribute to positive development.
    """

    return essay


# ---------------------------------
# GRAMMAR CORRECTION
# ---------------------------------

def grammar_correction(text):

    corrections = {
        r"\bi am\b": "I am",
        r"\bi\b": "I",
        r"\bhe don't\b": "he doesn't",
        r"\bshe don't\b": "she doesn't",
        r"\bthey is\b": "they are",
        r"\bhe are\b": "he is",
        r"\bshe are\b": "she is",
        r"\bwe was\b": "we were",
        r"\bdoesn't knows\b": "doesn't know"
    }

    for wrong, correct in corrections.items():
        text = re.sub(
            wrong,
            correct,
            text,
            flags=re.IGNORECASE
        )

    text = re.sub(r"\s+", " ", text).strip()

    if text:
        text = text[0].upper() + text[1:]

    if text and text[-1] not in ".!?":
        text += "."

    return text


# ---------------------------------
# SENTENCE REWRITING
# ---------------------------------

def rewrite_sentence(text):

    replacements = {
        "very good": "excellent",
        "very bad": "poor",
        "a lot of": "numerous",
        "get better": "improve",
        "find out": "discover",
        "help": "assist"
    }

    for old, new in replacements.items():
        text = re.sub(
            r"\b" + re.escape(old) + r"\b",
            new,
            text,
            flags=re.IGNORECASE
        )

    return text


# ---------------------------------
# TEXT SUMMARIZATION
# ---------------------------------

def summarize_text(text):

    sentences = re.split(r'(?<=[.!?])\s+', text.strip())

    if len(sentences) <= 2:
        return text

    # Select first and last sentences
    summary = sentences[0] + " " + sentences[-1]

    return summary


# ---------------------------------
# PARAGRAPH EXPANSION
# ---------------------------------

def expand_paragraph(text):

    expansion = f"""

    Further Explanation:

    {text}

    This subject can be examined from different
    perspectives. Understanding its advantages,
    limitations and practical applications helps
    develop a broader understanding of the topic.

    Therefore, proper awareness and effective
    implementation are essential.
    """

    return expansion


# ---------------------------------
# MAIN PROGRAM
# ---------------------------------

def main():

    while True:

        print("\n================================")
        print("       AI WRITING ASSISTANT")
        print("================================")

        print("1. Generate Essay")
        print("2. Grammar Correction")
        print("3. Rewrite Sentence")
        print("4. Summarize Text")
        print("5. Expand Paragraph")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            topic = input("\nEnter essay topic: ")

            if topic.strip():
                print("\nGENERATED ESSAY")
                print(generate_essay(topic))
            else:
                print("Please enter a topic.")

        elif choice in ["2", "3", "4", "5"]:

            text = input("\nEnter your text: ")

            if not text.strip():
                print("Please enter some text.")
                continue

            if choice == "2":
                result = grammar_correction(text)

            elif choice == "3":
                result = rewrite_sentence(text)

            elif choice == "4":
                result = summarize_text(text)

            else:
                result = expand_paragraph(text)

            print("\nPROCESSED OUTPUT")
            print(result)

        elif choice == "6":

            print("\nThank you for using AI Writing Assistant!")
            break

        else:

            print("\nInvalid choice. Try again.")


# ---------------------------------
# EXECUTE PROGRAM
# ---------------------------------

if __name__ == "__main__":
    main()
