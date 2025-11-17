
# This is main script python file for project.

# Google search "import os" 
# os is a Python statement that imports built-in os module, allowing script to use operating system-dependent 
# functions. 
# https://www.w3schools.com/python/module_os.asp and https://www.geeksforgeeks.org/python/os-module-python-
# examples/ say os is a built-in module for interacting with operating system. 
# See reference https://docs.python.org/3/library/os.html
# os module provides a portable way of using operating system dependent functionality
import os

# Google search "import sys"
# sys is a Python statement that imports sys module to provide access to system-specific parameters and 
# functions. sys also allows interaction with Python runtime environment and operating system.
# See references https://realpython.com/ref/stdlib/sys/ and https://docs.python.org/3/library/sys.html
import sys


from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# langchain.prompts did not initially work, so changed to below
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# A called function that reads a dot env file for key value pairs and sets them as  
# environment variables. See google search load dotenv()
load_dotenv()

# Step 3 Create a function that builds a LangChain chain:
def build_joke_chain(): 

    # Initialize a ChatGoogleGenerativeAI LLM
    # This large language model talks to Gemini API using my GOOGLE_API_KEY
    llm = ChatGoogleGenerativeAI(
    
        # model tells LangChain which Gemini model to call. This is a known free tier Gemini model
        # currently supported by Google AI Studio. It is lightweight, fast for testing, works with 
        # API keys and supports streaming responses.
        #  Changed to different model that works
        # model="gemini-1.5-flash",  Need a more suitable version, try gemini-pro below
        # model="gemini-pro",  change to a model for my v1beta client version
        # This is a previous model before Gemini
        # model="models/chat-bison-001", to keep gemini, try version 1.0
        # model="models/gemini-1.0-pro", try not using models folder
        #model="gemini-1.0-pro", Found out that this does not work with v1beta api
        #model="models/chat-bison-001", #Does not work try text based bison
        model="models/text-bison-001",
        
        # Controls randomness / Creativity (higher = more creative, lower = more precise).
        temperature=0.7  # Adding some creativity
    )

    # Create a Prompt template that asks for a joke about a specific topic.
    # Prompt defines a template with a placeholder variable {topic} that I will later fill dynamically.
    # Langchain automatically handles inserting variable when chain.invoke({"topic":"topic"}) is called. 
    prompt = ChatPromptTemplate.from_template(
        """You are a comedian specialized in generating jokes.

        Create a funny joke about the following topic: {topic}

        Make sure the joke is appropriate for all audiences.
        """
    )

    # Use LCEL (LangChain Expression Language) to chain prompt the model
    # LCEL is a shorthand syntax for connecting operation blocks (such as pipes | in a shell command).
    # Chain prompt -> model -> output string parser using LCEL
    chain = prompt | llm | StrOutputParser()

    # Return chain 
    return chain

# Step 4 Create a main function Original code below, before this function
# chain = build_joke_chain()
# joke = chain.invoke({"topic": topic})
# print(joke)

# Step 4 Create a main function (I have named function main()
def main():
    # Ensure API Key is loaded, by Checking that GOOGLE_API_KEY environment variable is set 
    if not os.getenv("GOOGLE_API_KEY"):
        # Handles errors gracefully
        print("Error: GOOGLE_API_KEY not found in environment")
        sys.exit(1)

    # Gets a topic from command line arguments or user input prompt
    if len(sys.argv) > 1:
        topic = sys.argv[1]
    else:
        topic = input("Enter a topic for your joke: ")

    # Use a chain to generate a joke about a topic
    # Build a langchain chain to start with.
    chain = build_joke_chain()

    # Create a joke variable that is generated with that chain and takes a value from a dictionary.
    joke = chain.invoke({"topic": topic})

    # Print joke to console with some nice formatting
    # Use escaped characters on new lines with smiley face emojis
    print("\n😂 Here's your joke: 😂\n")
    # Use a joke variable that has a joke from a generated chain 
    print(joke)
    # Use escaped characters on new lines and --- for readability
    print("\n--- End of Joke ---\n")

# Step 5 Python entry point
# Google search Python script entry point: if __name__ == "__main__": main()
# https://www.datacamp.com/tutorial/if-name-equals-main-python and
# https://www.geeksforgeeks.org/python/what-does-the-if-__name__-__main__-do/

# If statement below is an entry point because it tells python where to start by only running this block
# when block when main.py is main script.
# These special variables (__name__ and __main__) use a naming convention called "dunder", which is 
# short for double underscore and are part of Python's interpreter internal system, so not used
# for normal user variables. 
# When Python runs a script, it automatically sets a built-in python variable called __name__.
# If you run file directly (e.g. python main.py), then __name__ is automatically set to "__main__".
# If you import file into another module (e.g. import main), then __name__ is set to "main" (file name).
if __name__ == "__main__":
    main()
    # Specifies a main() function to be used as an entry point for main part of program,
    # when file is run directly.
    # If this file is being run directly (not imported), then execute main() function.