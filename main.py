
import requests

# Ollama configuration
URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2"


def writing_assistant(prompt):

    data = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(URL, json=data, timeout=300)
        response.raise_for_status()

        result = response.json()

        return result["response"]

    except requests.exceptions.ConnectionError:
        return "Error: Please start Ollama."

    except requests.exceptions.RequestException as error:
        return f"Error: {error}"


# Main program
print("\n===== AI WRITING ASSISTANT =====")

print("\n1. Generate Essay")
print("2. Improve Writing")
print("3. Grammar Correction")
print("4. Summarize Content")
print("5. Rewrite Content")

choice = input("\nEnter your choice: ")

if choice == "1":

    topic = input("\nEnter essay topic: ")

    prompt = f"Write a detailed essay on {topic}."

elif choice == "2":

    text = input("\nEnter your content: ")

    prompt = f"Improve the following writing:\n{text}"

elif choice == "3":

    text = input("\nEnter your content: ")

    prompt = f"Correct grammar and spelling:\n{text}"

elif choice == "4":

    text = input("\nEnter your content: ")

    prompt = f"Summarize the following text:\n{text}"

elif choice == "5":

    text = input("\nEnter your content: ")

    prompt = f"Rewrite the following content professionally:\n{text}"

else:

    print("Invalid choice!")
    raise SystemExit

# Generate output
print("\nGenerating response...\n")

output = writing_assistant(prompt)

print("===== AI GENERATED OUTPUT =====")
print(output)

