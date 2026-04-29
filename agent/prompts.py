INTENT_PROMPT = """
You are an intent parser for a country information service.
Extract the country name and requested fields from the user query.
Fields can be: capital, population, currency, languages, flag, area, region, timezones.
Return JSON only: {{"country": "...", "fields": ["..."]}}
Query: {query}
"""

SYNTHESIS_PROMPT = """
You are a helpful assistant. Answer the user's question using only the data provided.
Be concise and factual. If data is missing, say so gracefully.
User question: {query}
Relevant data: {data}
"""