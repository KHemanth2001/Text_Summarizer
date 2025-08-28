from transformers import pipeline
import gradio as gr

# Load summarizer directly from Hugging Face Hub
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def summary(input):
    response = summarizer(input)
    return response[0]['summary_text']

gr.close_all()
demo = gr.Interface(fn=summary,
                    inputs=gr.Textbox(label="Input text to summarize", lines=6),
                    outputs=gr.Textbox(label="Summarized Text", lines=6),
                    title="@GenAI Project: TEXT SUMMARIZER",
                    description="THIS APPLICATION WILL BE USED TO SUMMARIZE THE TEXT")
demo.launch()
