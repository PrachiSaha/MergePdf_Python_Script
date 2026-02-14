from PyPDF2 import PdfMerger

# List of PDF file paths to merge
allpdf = ["pdf1.pdf", "pdf2.pdf"]

# Create a PdfMerger object
ourmerger = PdfMerger()

# Iterate through each PDF file and append it to the merger
for newpdf in allpdf:
    ourmerger.append(open(newpdf, 'rb'))

with open('prachi.pdf', 'wb') as merged_pdf:
    ourmerger.write(merged_pdf)

# Close the PdfMerger object
ourmerger.close()
