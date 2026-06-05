from agno.agent import Agent
from agno.llms.openai import OpenAIChat
from agno.os import AgentOS
from agno.tools.mcp import MCPTools
from dotenv import load_dotenv

load_dotenv()

# Configurar MCPTools corretamente
mcp = MCPTools(
    url="http://127.0.0.1:8000/mcp",  # Corrigido: "http://" em vez de "httpp://"
    # Removido transport incorreto - use transport correto se necessário:
    # transport="streamable-http",  # Corrigido nome se for necessário
)

# Criar agente
agent = Agent(
    model=OpenAIChat(id="gpt-4o-mini"),  # Corrigido nome do modelo
    tools=[mcp],
    instructions=["Use as ferramentas do MCP sempre que precisar"],
    stream=True,
)

# Configurar AgentOS
agent_os = AgentOS(agents=[agent])  # Corrigido: "agents" plural
app = agent_os.get_app()
