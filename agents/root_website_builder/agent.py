from google.adk.agents import SequentialAgent
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..")))
from utils.file_loader import load_txt_file
from agents.code_writer.agent import coder_agent
from agents.designer.agent import designer_agent
from agents.requeriments_writer.agent import requirements_agent
from agents.code_reviewer.agent import code_reviewer_agent
from agents.bug_fixer.agent import bug_fixer_agent

root_agent = SequentialAgent(
    name="root_agent",
    sub_agents= [
        requirements_agent,
        designer_agent,
        coder_agent,
        code_reviewer_agent,
        bug_fixer_agent
    ],
    description= load_txt_file("agents/root_website__builder/description.txt")
)