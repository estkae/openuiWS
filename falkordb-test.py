from llama_index.graph_stores.falkordb import FalkorDBGraphStore
import logging
import sys


logging.basicConfig(stream=sys.stdout, level=logging.INFO)

#redis://default:<password>@<host>:<port>/
graph_store = FalkorDBGraphStore(
    "redis://localhost:6379", decode_responses=True
)
print(graph_store)
