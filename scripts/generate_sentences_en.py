# scripts/generate_sentences_en.py
import os

sentences = [
    "Artificial intelligence is transforming scientific research across many disciplines.",
    "Climate change poses significant challenges for coastal ecosystems.",
    "Machine learning models require large amounts of high-quality data to perform well.",
    "The European Commission promotes sustainable development through research initiatives.",
    "Deep neural networks can achieve remarkable accuracy on image recognition tasks.",
    "Renewable energy sources are critical to reducing greenhouse gas emissions.",
    "Natural language processing allows computers to understand human language.",
    "Data privacy regulations are increasingly important in the digital age.",
    "Open-source software fosters collaboration among scientists and developers.",
    "Genomic sequencing technologies have revolutionized the study of biology.",
    "Ocean currents play a key role in regulating global climate patterns.",
    "Neural networks learn to recognize complex patterns from raw data.",
    "The COVID-19 pandemic accelerated the adoption of digital technologies.",
    "Renewable energy investments continue to grow across the European Union.",
    "Robotics research aims to improve human safety and efficiency in workplaces.",
    "Quantum computing could transform encryption and data security practices.",
    "Sustainable agriculture supports both economic growth and environmental health.",
    "The solar system consists of eight planets orbiting the sun.",
    "Machine translation has improved dramatically with transformer architectures.",
    "Remote sensing satellites collect data about Earth's surface and atmosphere.",
]

# Repeat these 20 sentences 25 times (with small variations) to get ~500 sentences
output = []
for i in range(25):
    for s in sentences:
        output.append(f"{s} ({i+1})")

os.makedirs("data/raw", exist_ok=True)
with open("data/raw/sentences_en.txt", "w") as f:
    f.write("\n".join(output))

print("✅ Created data/raw/sentences_en.txt with 500 sentences.")
