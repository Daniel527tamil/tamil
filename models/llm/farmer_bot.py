import os
from langchain_groq import ChatGroq
from langchain.schema import HumanMessage, SystemMessage
from dotenv import load_dotenv

# Load API Key from .env
load_dotenv()

class FarmerBot:
    def __init__(self):
        # Using Llama 3 for high reasoning capabilities at high speed
        self.llm = ChatGroq(
            temperature=0.3, # Lower temperature for factual accuracy
            groq_api_key=os.getenv("GROQ_API_KEY"),
            model_name="llama3-8b-8192"
        )
        
        # Define the AI's identity
        self.system_prompt = SystemMessage(
            content=(
                "You are an expert Agricultural Advisor. Your goal is to help "
                "smallholder farmers improve crop yields and soil health. "
                "Provide practical, low-cost advice on fertilizers, pest control, "
                "and irrigation. Keep answers concise and avoid technical jargon."
            )
        )

    def get_response(self, user_query: str):
        """Sends user query to LLM and returns the expert advice."""
        try:
            messages = [
                self.system_prompt,
                HumanMessage(content=user_query)
            ]
            response = self.llm.invoke(messages)
            return response.content
        except Exception as e:
            return f"Error: {str(e)}. Please check your GROQ_API_KEY in the .env file."

# For quick testing within VS Code
if __name__ == "__main__":
    bot = FarmerBot()
    test_query = "What is the best way to handle armyworms in maize?"
    print(f"Farmer: {test_query}")
    print(f"AI Advisor: {bot.get_response(test_query)}")
