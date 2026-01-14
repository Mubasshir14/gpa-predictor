import gradio as gr

# Main Logic
def my_logic(name):
    return "Hellow"

# Interface
app = gr.innterface(
        fn=predict_gpa,
        inputs=inputs,
        outputs="text", 
)

# Launching