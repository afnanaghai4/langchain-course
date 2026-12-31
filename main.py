from dotenv import load_dotenv
import os
load_dotenv()  # Load environment variables from .env file

def main():
    print("Hello from langchain-course!")
    print(os.environ.get("OPENAI_API_KEY", "No API key found"))

if __name__ == "__main__":
    main()
