import gradio as gr
import pandas as pd
import pickle
import numpy as np

# 1. Load the Model
with open("student_rf_pipeline.pkl", "rb") as f:
    model = pickle.load(f)

# 2. The Logic Function
def predict_gpa()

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