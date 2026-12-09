# Import libraries
import speech_recognition as sr
from reportlab.pdfgen import canvas

# Create Recognizer and Item Storage
r = sr.Recognizer()
items = []

# Define listen function

# with sr.microphone() opens the microphone to listen.

#r.listen(source) records the audio.

# Then we pass it Google's speech recognizer which converts it into text.

def listen():
        with sr.Microphone() as source:
            print("Speak (say 'exit' to finish)")
            audio = r.listen(source)

        try:
            return r.recognize_google(audio).strip()
        except:
            return ""

 # Keep listening until user says Exit
while True:
    text = listen()
    if not text:
        continue
    if text.lower() == "exit":
        break

    # Extract item name and price
    words = text.split()
    price = ""

    for w in words:
        if w.replace('.','').isdigit():
            price = w
            break

    # Clean item name
    item_name = " ".join(w for w in words if not w.replace(".",'').isdigit() and w.lower() != "rs".capitalize())

    # Store item in list
    if price:
        items.append((item_name , price))
        print(f"Added: {item_name}    Rs: {price}")
    else:
        print("Please repeat and say item with price")

    # Generate PDF report
    c = canvas.Canvas("Item_Report.pdf")
    c.setFont("Helvetica-Bold", 16)
    c.drawString(200 , 800, "Item-Report")
    c.setFont("Helvatica-Bold", 12)
    y = 770
    for i, (name, price) in enumerate(items,1):
        c.drawString(50, y, f"{i}.  {name}  ------------  Rs {price}")
        y -= 20
        c.save()
        print("Report PDF Saves: Item_Report.pdf")