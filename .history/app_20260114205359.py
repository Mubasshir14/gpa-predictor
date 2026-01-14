import gradio as gr
import pandas as pd
import pickle
import numpy as np



# Main Logic
def my_logic(name):
    return "Hellow"

# Interface
app = gr.Interface(
    fn=my_logic,
    inputs="text",
    outputs="text", 
)

# Launching
app.launch()