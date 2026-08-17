import re
from nltk.tokenize import word_tokenize, sent_tokenize
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer

def extract_entities(text):
    # Procurar datas (formato dd/mm/aaaa ou dd-mm-aaaa)
    dates = re.findall(r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b', text)
    
    # Procurar valores monetários (R$, $, €)
    money = re.findall(r'(R\$ ?\d+[.,]?\d*|\$\d+[.,]?\d*|€\d+[.,]?\d*)', text)
    
    # Procurar palavras-chave (exemplo: "Contrato", "Parte", "Cláusula")
    keywords = [w for w in word_tokenize(text) if w.lower() in ["contrato", "parte", "cláusula"]]
    
    return {
        "datas": dates,
        "valores": money,
        "palavras_chave": keywords
    }

def summarize_text(text, sentences_count=3):
    parser = PlaintextParser.from_string(text, Tokenizer("portuguese"))
    summarizer = LsaSummarizer()
    summary = summarizer(parser.document, sentences_count)
    return " ".join([str(sentence) for sentence in summary])

if __name__ == "__main__":
    with open("examples/sample_contract.txt", "r", encoding="utf-8") as f:
        text = f.read()
    
    entities = extract_entities(text)
    summary = summarize_text(text)
    
    print("📌 Informações extraídas:")
    print(entities)
    print("\n📄 Resumo do documento:")
    print(summary)
