from google.adk.agents import LlmAgent
from utils.file_loader import load_txt_file
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..")))

requirements_agent = LlmAgent(
    name= "requeriments_writer_agent",
    model="gemini-2.5-flash",
    description= load_txt_file("agents/requeriments_writer/description.txt"),
    instruction= load_txt_file("agents/requeriments_writer/instructions.txt"),
    output_key="requirements_writer_output"
)