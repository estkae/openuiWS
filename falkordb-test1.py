import os
from llama_index.core import Settings
from llama_index.llms.openai import OpenAI
from llama_index.core import StorageContext
from IPython.display import Markdown, display
from llama_index.core import SimpleDirectoryReader, KnowledgeGraphIndex

from llama_index.graph_stores.falkordb import FalkorDBGraphStore
import logging
import sys

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY", "your-api-key-here")


logging.basicConfig(stream=sys.stdout, level=logging.INFO)


graph_store = FalkorDBGraphStore(
    "redis://localhost:6379", decode_responses=True
)

documents = SimpleDirectoryReader("./data").load_data()

llm = OpenAI(temperature=0, model="gpt-3.5-turbo")
Settings.llm = llm
Settings.chunk_size = 512


storage_context = StorageContext.from_defaults(graph_store=graph_store)


# NOTE: can take a while!
index = KnowledgeGraphIndex.from_documents(
    documents,
    max_triplets_per_chunk=20,
    storage_context=storage_context,
)

print('index')

query_engine = index.as_query_engine(
    include_text=True, response_mode="tree_summarize", verbose=True
)

print('Query')

response = query_engine.query(
    "What is mental health?",
)
print(response)

display(Markdown(f"<b>{response}</b>"))
print('Ende')

import gradio as gr


def response_function(message, history):
    resp = query_engine.query(message)
    resp = f"{resp}"
    print(resp)
    return resp


gr.ChatInterface(
    response_function,
    chatbot=gr.Chatbot(height=500),
    textbox=gr.Textbox(placeholder="Ask any question related to mental health", container=False, scale=7),
    title="Mental Health Chatbot",
    description="You can ask this chatbot any question related to mental health",
    theme="soft",
    examples=["What is mental health?", "What is mental health a challenging topic?", "Where should you go to seek help?"],
    cache_examples=True,
    retry_btn=None,
    undo_btn="Delete Previous",
    clear_btn="Clear",
).launch(share=True)

