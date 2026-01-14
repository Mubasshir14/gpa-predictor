import gradio as gr
import pandas as pd
import pickle
import numpy as np

# 1. Load the Model
with open("student_rf_pipeline.pkl", "rb") as f:
    model = pickle.load(f)

# 2. The Logic Function
def predict_gpa(gender, age, address, famsize, 
                Pstatus, M_Edu, F_Edu, M_Job, F_Job, 
                relationship, smoker, tuition_fee, time_friends,
                  ssc_result):
    
    # Pack inputs into a DataFrame
    # The column names must match your CSV file exactly
    input_df = pd.DataFrame([[
        gender, age, address, famsize, Pstatus, 
        M_Edu, F_Edu, M_Job, F_Job, relationship, 
        smoker, tuition_fee, time_friends, ssc_result
    ]],
      columns=[
          'gender', 'age', 'address', 'famsize', 'Pstatus', 'M_Edu', 'F_Edu', 'M_Job', 'F_Job', 'relationship', 'smoker', 'tuition_fee', 'time_friends', 'ssc_result'
      ]
    )

    # Predict
    prediction = model.predict(input_df)[0]

    # Return formatted result (Clipped 0-5)
    return f"Predicted HSC Result: {np.clip(prediction, 0, 5):.2f}"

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