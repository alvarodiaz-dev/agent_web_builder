from google.adk.agents import LlmAgent
from utils.file_loader import load_txt_file
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..")))

code_reviewer_agent = LlmAgent(
    name= "code_reviewer_agent",
    model="gemini-2.5-flash",
    description= load_txt_file("agents/code_reviewer/description.txt"),
    instruction= load_txt_file("agents/code_reviewer/instructions.txt"),
    output_key="code_reviewer_output"
)