from google.adk.agents import LlmAgent
from utils.file_loader import load_txt_file
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..")))

designer_agent = LlmAgent(
    name= "designer_agent",
    model="gemini-2.5-flash",
    description= load_txt_file("agents/designer/description.txt"),
    instruction= load_txt_file("agents/designer/instructions.txt"),
    output_key="designer_output"
)