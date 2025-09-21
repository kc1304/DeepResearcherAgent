from transformers import pipeline

# Summarizer for synthesis
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def synthesize(docs):
    text = " ".join(docs)
    summary = summarizer(text, max_length=200, min_length=50, do_sample=False)
    return summary[0]['summary_text']
