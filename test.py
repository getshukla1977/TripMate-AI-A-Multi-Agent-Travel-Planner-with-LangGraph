from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights

#res = tavily_search("Best hotels in India?")
#print(res)

res1 = search_flights("plan 7 days trip to JAPAN from India in December 2026")
print(res1)