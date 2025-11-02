# CrewAi-ClassTask

This project demonstrates how to create and use simple agents in CrewAI, a framework for building AI-powered multi-agent systems.

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- OpenAI API key

### Installation

1. **Clone or download this project**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your API key:**
   - Copy `env_example.txt` to `.env`
   - Add your OpenAI API key:
     ```
     OPENAI_API_KEY=your_actual_api_key_here
     ```

### Running the Examples

#### Option 1: Simple Single Agent
```bash
python simple_example.py
```
This runs a minimal example with one agent that explains what CrewAI is.

#### Option 2: Multi-Agent Crew
```bash
python simple_agent.py
```
This runs a more complex example with two agents (Research Analyst and Content Writer) working together to research and write about AI in business.

## 📁 Project Structure

```
crew-ai/
├── simple_agent.py      # Multi-agent example with research and writing agents
├── simple_example.py    # Minimal single-agent example
├── requirements.txt     # Python dependencies
├── env_example.txt      # Environment variables template
└── README.md           # This file
```

## 🔧 How It Works

### Simple Agent (simple_example.py)
- Creates a single AI agent
- Assigns it a simple task
- Executes the task and returns results

### Multi-Agent Crew (simple_agent.py)
- Creates two specialized agents:
  - **Research Analyst**: Gathers and analyzes information
  - **Content Writer**: Creates engaging content from research
- Uses sequential processing where agents work one after another
- Combines their outputs for a comprehensive result

## 🛠️ Customization

### Creating Your Own Agent

```python
from crewai import Agent, Task, Crew
from langchain_openai import ChatOpenAI

# Initialize LLM
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)

# Create agent
my_agent = Agent(
    role='Your Agent Role',
    goal='What the agent should achieve',
    backstory='Background and personality of the agent',
    verbose=True,
    llm=llm
)

# Create task
my_task = Task(
    description='What the agent should do',
    agent=my_agent,
    expected_output='Description of expected output'
)

# Create and run crew
crew = Crew(agents=[my_agent], tasks=[my_task])
result = crew.kickoff()
```

### Agent Parameters

- **role**: The agent's job title/function
- **goal**: What the agent aims to accomplish
- **backstory**: Agent's background and personality
- **verbose**: Whether to show detailed execution logs
- **allow_delegation**: Whether agent can delegate tasks to other agents
- **llm**: The language model to use

### Task Parameters

- **description**: Detailed task instructions
- **agent**: Which agent should perform the task
- **expected_output**: Description of what the output should look like

## 🔍 Troubleshooting

### Common Issues

1. **API Key Error**
   - Make sure your `.env` file exists and contains a valid OpenAI API key
   - Check that the key has sufficient credits

2. **Import Errors**
   - Ensure all dependencies are installed: `pip install -r requirements.txt`
   - Check Python version compatibility

3. **Rate Limiting**
   - OpenAI has rate limits; if you hit them, wait a moment and try again
   - Consider using a different model or reducing request frequency

### Getting Help

- Check the [CrewAI documentation](https://docs.crewai.com/)
- Review the [LangChain documentation](https://python.langchain.com/) for LLM configuration
- Ensure your OpenAI API key is valid and has credits

## 📚 Next Steps

Once you're comfortable with these examples, you can:

1. **Add more agents** with different specializations
2. **Use different LLMs** (Anthropic, Google, etc.)
3. **Implement tools** for agents to use external APIs
4. **Create complex workflows** with conditional logic
5. **Add memory** so agents can remember previous interactions

## 🤝 Contributing

Feel free to modify these examples and experiment with different agent configurations. The CrewAI framework is very flexible and allows for many creative applications!

---

**Note**: This is a simple example for learning purposes. For production use, consider adding error handling, logging, and more robust configuration management.
