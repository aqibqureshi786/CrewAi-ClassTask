"""
Simple CrewAI Agent Example
This script demonstrates how to create and use a basic agent in CrewAI.
"""

import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI

# Load environment variables
load_dotenv()

# Initialize the LLM
llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0.7,
    api_key=os.getenv("OPENAI_API_KEY")
)

# Create a simple research agent
research_agent = Agent(
    role='Research Analyst',
    goal='Gather and analyze information on given topics',
    backstory="""You are an experienced research analyst with a keen eye for detail. 
    You excel at finding relevant information, summarizing key points, and providing 
    clear insights on various topics.""",
    verbose=True,
    allow_delegation=False,
    llm=llm
)

# Create a writing agent
writing_agent = Agent(
    role='Content Writer',
    goal='Create engaging and informative content based on research',
    backstory="""You are a skilled content writer who can transform research findings 
    into compelling articles, reports, and summaries. You have a talent for making 
    complex information accessible and engaging for readers.""",
    verbose=True,
    allow_delegation=False,
    llm=llm
)

# Define tasks
research_task = Task(
    description="""Research the topic: 'The impact of artificial intelligence on modern businesses'. 
    Focus on:
    1. Current AI applications in business
    2. Benefits and challenges
    3. Future trends and predictions
    4. Real-world examples and case studies
    
    Provide a comprehensive overview with key findings.""",
    agent=research_agent,
    expected_output="A detailed research report with key findings, statistics, and insights about AI in business."
)

writing_task = Task(
    description="""Based on the research findings, create an engaging article titled 
    'How AI is Transforming Modern Business: A Comprehensive Analysis'. 
    
    The article should:
    1. Have a compelling introduction
    2. Present the research findings in an organized manner
    3. Include practical examples
    4. End with actionable insights for business leaders
    5. Be approximately 800-1000 words
    
    Make it engaging and accessible to a general business audience.""",
    agent=writing_agent,
    expected_output="A well-structured, engaging article about AI's impact on business."
)

# Create the crew
crew = Crew(
    agents=[research_agent, writing_agent],
    tasks=[research_task, writing_task],
    process=Process.sequential,
    verbose=2
)

def main():
    """Main function to run the crew"""
    print("🤖 Starting CrewAI Simple Agent Example")
    print("=" * 50)
    
    try:
        # Execute the crew
        result = crew.kickoff()
        
        print("\n" + "=" * 50)
        print("✅ Task completed successfully!")
        print("=" * 50)
        print("\n📄 Final Output:")
        print("-" * 30)
        print(result)
        
    except Exception as e:
        print(f"❌ Error occurred: {str(e)}")
        print("\n💡 Make sure you have:")
        print("1. Set your OPENAI_API_KEY in a .env file")
        print("2. Installed all required packages (pip install -r requirements.txt)")
        print("3. Sufficient OpenAI API credits")

if __name__ == "__main__":
    main()
