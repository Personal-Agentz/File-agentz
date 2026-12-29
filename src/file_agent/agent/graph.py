import os 
from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, ToolMessage
from langgraph.graph import START,END,StateGraph,MessagesState
from langgraph.prebuilt import ToolNode

from ..tools.explorer_tools import (get_directory_tree,get_directory_size,list_directory)
from ..tools.search_tools import(find_duplicate_files,find_files_by_extension,find_large_files,find_empty_folders,find_recent_files,search_files)



#loading model
GROQ_API_KEY = os.getenv('GROQ_API_KEY')
model_name="openai/gpt-oss-120b"
llm=ChatGroq(model=model_name,api_key=GROQ_API_KEY,streaming=True,temperature=0)
tools=[
    get_directory_size,
    get_directory_tree,
    list_directory,
    find_duplicate_files,
    find_files_by_extension,
    find_large_files,
    find_empty_folders,
    find_recent_files,
    search_files
]

llm_with_tools=llm.bind_tools(tools)





