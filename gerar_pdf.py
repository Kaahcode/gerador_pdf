from fpdf import FPDF

nomes = ["01.PDF.pdf", "02.Arquivo.pdf", "03.Ultimo Arquivo.pdf"]

for nome in nomes:
  pdf = FPDF()
  pdf.add_page()
  pdf.set_font("helvetica", size=14)
  pdf.cell(40, 10, f"Conteudo valido do {nome}")
  pdf.output(f"arquivos/{nome}")

print("PDFs gerados com sucesso!")