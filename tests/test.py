
from agent.graph import agent

cases = [
    "What is the population of Germany?",
    "What currency does Japan use?",
    "What is the capital and population of Brazil?",
    "Tell me about Narnia",       
    "blah blah blah",                 
]

for q in cases:
    result = agent.invoke({"user_query": q})
    print(f"Q: {q}\nA: {result['answer']}\n")