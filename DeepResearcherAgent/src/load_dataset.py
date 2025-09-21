from datasets import load_dataset

# Load a text dataset (AG News = news on world, sports, business, sci/tech)
dataset = load_dataset("ag_news", split="train[:20]")

for i, item in enumerate(dataset):
    with open(f"data/doc{i}.txt", "w", encoding="utf-8") as f:
        f.write(item["text"])

print("✅ 20 documents saved into /data folder")
