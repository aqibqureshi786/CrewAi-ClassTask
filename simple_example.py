"""
Simple CrewAI Agent Example - Minimal Version
This is a simplified version showing just the basics of creating an agent.
"""

import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew
from langchain_openai import ChatOpenAI

# Load environment variables
load_dotenv()

def create_simple_agent():
    """Create a simple single agent"""
    
    # Initialize the LLM
    llm = ChatOpenAI(
        model="gpt-3.5-turbo",
        temperature=0.7,
        api_key=os.getenv("OPENAI_API_KEY")
    )
    
    # Create a simple agent
    agent = Agent(
        role='Assistant',
        goal='Help users with their questions and tasks',
        backstory="""You are a helpful AI assistant that can answer questions, 
        provide information, and help with various tasks.""",
        verbose=True,
        llm=llm
    )
    
    return agent

def run_simple_task():
    """Run a simple task with the agent"""
    
    agent = create_simple_agent()
    
    # Create a simple task
    task = Task(
        description="Explain what CrewAI is and how it works in simple terms.",
        agent=agent,
        expected_output="A clear, simple explanation of CrewAI and its functionality."
    )
    
    # Create crew with single agent
    crew = Crew(
        agents=[agent],
        tasks=[task],
        verbose=True
    )
    
    # Execute the task
    result = crew.kickoff()
    return result

if __name__ == "__main__":
    print("🤖 Simple CrewAI Agent Example")
    print("=" * 40)
    
    try:
        result = run_simple_task()
        print("\n📄 Result:")
        print("-" * 20)
        print(result)
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        print("\n💡 Make sure to set your OPENAI_API_KEY in a .env file")
