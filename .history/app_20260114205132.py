import gradio as gr

# Main Logic
def my_logic(name):
    return "Hellow" + name

# Interface
app = gr.Interface(
    fn=my_logic,
    inputs="text",
    outputs="text", 
)

# Launching
app.launch()