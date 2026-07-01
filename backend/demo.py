import json
from dotenv import load_dotenv

load_dotenv()
import phi
from phi.agent import Agent
from phi.model.groq import Groq

agent = phi.agent.Agent(model=Groq(id="llama-3.3-70b-versatile"))
prompt="Who is the captain of the Chennai Super kings"
response=agent.run(prompt)
print(response.content)
