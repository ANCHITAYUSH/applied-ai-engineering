from google import genai
from google.genai import types

from config import MODEL_NAME,API_KEY

class LLMClient:

    # initialize SDK and cofiguration
    def __init__(
            self,
            system_instruction: str,
            temperature: float=0.3
    ):

        self.client = genai.Client(
            api_key = API_KEY
        )

        self.config = types.GenerateContentConfig(
            system_instruction = system_instruction,
            temperature = temperature,
            max_output_tokens = 1024
        )

        self.chat = self.create_chat()

        self.total_token = 0

        
    # creates a conversation session
    def create_chat(self):

        return self.client.chats.create(
            model = MODEL_NAME,
            config = self.config
        )

    # Send a message and extracts the response
    def generate(self, prompt: str):

        if not prompt.strip():
            raise ValueError(
                "Prompt cannot be empty"
            )

        response = self.chat.send_message(
            prompt
        )

        usage = response.usage_metadata

        if usage:

            input_tokens = (
                usage.prompt_token_count or 0
            )

            output_tokens = (
                usage.candidates_token_count or 0
            )

            total_tokens = (
                usage.total_token_count or 0
            )

        else:

            input_tokens = 0
            output_tokens = 0
            total_tokens = 0

        self.total_token += total_tokens

        return{
            "text": response.text,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "total_tokens": total_tokens
        }

    # Clears the cirrent session
    def reset(self):

        self.chat = self.create_chat()
        self.total_token = 0

    # Returns the conversation history
    def get_history(self):

        return self.chat.get_history()






