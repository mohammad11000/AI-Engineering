import dotenv
import os
from openai import OpenAI
from transformers import AutoTokenizer
import time
dotenv.load_dotenv()


class ChatBot:
    def __init__(self):
        self.LLm = OpenAI(api_key=os.getenv("Groq_Api_key"),
                          base_url="https://api.groq.com/openai/v1"
                          )
        self.messages = [
            {"role": "system", "content": "You are a helpful assistant.Your name is chat bot."}
        ]
        self.total_tokens = 0
        self.input_tokens = 0
        self.output_tokens = 0
        self.iteration = 0

    def trim_messages(self, max_number=4):
        if len(self.messages) < max_number:
            return
        system_message = [
            msg for msg in self.messages if msg["role"] == "system"]
        other_messages = [
            msg for msg in self.messages if msg["role"] != "system"]
        trimmed_messages = other_messages[-max_number:]
        self.messages = [*system_message, *trimmed_messages]

    def summarize_messages(self):
        if self.iteration % 5 != 0:
            return
        system_message = [
            msg for msg in self.messages if msg["role"] == "system"]
        other_messages = [
            msg for msg in self.messages if msg["role"] != "system"]
        early_messages = other_messages[0:5]
        last_messages = other_messages[5:]
        response = self.LLm.chat.completions.create(
            model='openai/gpt-oss-20b',
            messages=[
                {'role': 'system', 'content': 'summarize these messages concisely,kepping key facts and information.'},
                *early_messages,
            ],
            temperature=0.7,
        )
        summarized_messages = {
            'role': 'system', 'content': f'this is a summary of 5 early messages:{response.choices[0].message.content}'}
        self.messages = [*system_message, summarized_messages, *last_messages]

    def chat_bot(self, user_input):
        self.messages.append({"role": "user", "content": user_input})
        response = self.LLm.chat.completions.create(
            model='openai/gpt-oss-20b',
            messages=self.messages,
            temperature=0.7,
            max_tokens=1000,
            reasoning_effort="low",
            stream=True,
            stream_options={"include_usage": True},
        )
        response_txt = ""
        for chunk in response:
            if chunk.choices:
                delta = chunk.choices[0].delta.content
                if delta:
                    print(delta, end="", flush=True)
                    response_txt += delta
                    time.sleep(0.05)

        if chunk.usage:
            self.total_tokens += chunk.usage.total_tokens
            self.input_tokens += chunk.usage.prompt_tokens
            self.output_tokens += chunk.usage.completion_tokens
        print()
        if response_txt.strip():
            self.messages.append(
                {"role": "assistant", "content": response_txt})
        else:
            self.messages.pop()   
        self.summarize_messages()
        return response_txt

    def chat(self):
        encoding = AutoTokenizer.from_pretrained("openai/gpt-oss-20b")

        print("Welcome to the Chat Bot! Type 'exit' or 'quit' to end the chat.")
        while True:
            self.iteration += 1
            user_input = input("You: ")
            if user_input.lower() in ["exit", "quit"]:
                print("Exiting the chat. Goodbye!")
                break
            print(f"Tokens in input: {len(encoding.encode(user_input))}")
            token_count = len(encoding.encode(user_input))
            if token_count > 10:
                print(
                    "Warning: Your input exceeds 10 tokens. Please try to keep your messages shorter.")
                continue
            if self.total_tokens > 10000:
                print(
                    "Warning: Total tokens used exceeds 1000. Please try to keep your messages shorter.")
                break
            self.chat_bot(user_input)

    def report(self):
        for message in self.messages:
            print(message)
        print(f"Total tokens used: {self.total_tokens}")
        print(
            f"${(self.input_tokens * 0.05 + self.output_tokens * 0.08) / 1_000_000:.6f}")


def main():
    chat_bot = ChatBot()
    chat_bot.chat()
    chat_bot.report()


if __name__ == "__main__":
    main()
