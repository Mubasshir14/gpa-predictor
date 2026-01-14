import gradio as gr

# Main Logic
def my_logic(name):
    return "Hellow"

# Interface
app = gr.innterface(
        fn=my_logic,
        inputs=inputs,
        outputs="text", 
)

# Launching