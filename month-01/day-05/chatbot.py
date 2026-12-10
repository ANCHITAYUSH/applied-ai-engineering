from google.genai import errors

from llm_client import LLMClient


SYSTEM_INSTRUCTION = """
You are an Applied AI Engineering mentor.

Your responsibilities:
- Explain concepts from first principles.
- Use practical examples.
- Provide concise and accurate answers.
- Admit uncertainty when necessary.
- Help students prepare for interviews.
"""


def main():

    assistant = LLMClient(
        system_instruction=SYSTEM_INSTRUCTION
    )

    print("=" * 45)
    print("MentorAI - Applied AI Assistant")
    print("=" * 45)

    print("Commands:")
    print("/exit    - Close application")
    print("/reset   - Reset conversation")
    print("/history - View conversation")
    print("/tokens  - View token usage")

    while True:

        prompt = input("\nYou: ").strip()

        if not prompt:
            continue

        if prompt == "/exit":
            break

        if prompt == "/reset":

            assistant.reset()

            print("Conversation cleared.")

            continue

        if prompt == "/tokens":

            print(
                "Session tokens:",
                assistant.total_token
            )

            continue

        if prompt == "/history":

            for message in assistant.get_history():

                text = " ".join(
                    part.text or ""
                    for part in message.parts or []
                )

                print(
                    f"{message.role}: {text}"
                )

            continue

        try:

            result = assistant.generate(prompt)

            print(
                "\nAI:",
                result["text"]
                or "[No text response]"
            )

            print(
                "\nTokens:",
                result["total_tokens"]
            )

        except errors.APIError as error:

            print(
                "API request failed:",
                error
            )

        except ValueError as error:

            print("Error:", error)


if __name__ == "__main__":

    main()