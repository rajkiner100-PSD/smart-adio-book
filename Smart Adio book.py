import pyttsx3
import PyPDF2

book = open("oop.pdf", "rb")
pdfReader = PyPDF2.PdfReader(book)  # Updated class name
pages = len(pdfReader.pages)
print(pages)

friend = pyttsx3.init()
page = pdfReader.pages[1]  # getPage() নয়
text = page.extract_text()  # Updated method name

friend.say(text)  # "text" না, ভেরিয়েবল text
friend.runAndWait()

