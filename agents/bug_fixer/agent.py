from google.adk.agents import LlmAgent
from utils.file_loader import load_txt_file
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..")))
from tools.file_writer_tool import write_to_file

bug_fixer_agent = LlmAgent(
    name= "bug_fixer_agent",
    model="gemini-2.5-flash",
    description= load_txt_file("agents/bug_fixer/description.txt"),
    instruction= load_txt_file("agents/bug_fixer/instructions.txt"),
    output_key="bug_fixer_output",
    tools=[
        write_to_file
    ]
)