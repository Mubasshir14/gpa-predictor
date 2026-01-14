import gradio as gr

# Main Logic
def my_logic(name):
    return "Hellow"

# Interface
app = gr.innterface(
    fn=my_logic,
    inputs="text",
    outputs="text", 
)

# Launching
app.launch()