import os
import argparse
import pymupdf4llm
from pathlib import Path

def ingest_pdf(pdf_path: str, output_dir: str):
    pdf_path = Path(pdf_path)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"Processing {pdf_path.name}...")
    
    # Use pymupdf4llm for high-quality markdown extraction
    md_text = pymupdf4llm.to_markdown(str(pdf_path))
    
    output_path = output_dir / f"{pdf_path.stem}.md"
    output_path.write_text(md_text, encoding="utf-8")
    
    print(f"Saved to {output_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Ingest PDF into Markdown for AI Knowledge.")
    parser.add_argument("pdf", help="Path to the PDF file")
    parser.add_argument("--out", default="knowledge", help="Output directory")
    
    args = parser.parse_args()
    ingest_pdf(args.pdf, args.out)
