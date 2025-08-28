# 📝 Text Summarizer using BART (`facebook/bart-large-cnn`)

This project is a **Text Summarization Web App** built using 🤗 Hugging Face Transformers and Gradio. It uses the `facebook/bart-large-cnn` model directly from the Hugging Face Hub to generate high-quality summaries from long-form text.

---

## 🚀 Features

- Summarizes long text into short, readable summaries
- Uses the powerful BART transformer model
- Interactive and easy-to-use web interface (via Gradio)
- Automatically downloads and caches the model (no manual setup needed)

---

## 🧠 Model Used

- **facebook/bart-large-cnn**: A pretrained transformer model fine-tuned for summarization, available on the [Hugging Face Hub](https://huggingface.co/facebook/bart-large-cnn)

---

## 📂 Project Structure

```bash
.
├── src/text_summary.py # Main application script
├── README.md           # Project documentation
├── requirements.txt    # Dependency list
```

🛠️ Installation
1. Clone the repository
```
git clone https://github.com/yourusername/text-summarizer.git
cd text-summarizer
```

2. (Optional) Create and activate a virtual environment
```
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

3. Install required packages
```
pip install -r requirements.txt
```

▶️ How to Run the App

Once dependencies are installed, run:
```
python src/text_summary.py
```

Gradio will launch the web app in your browser at: http://localhost:7860 (Check terminal for website url)
