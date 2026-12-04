import qrcode

# Taking UPI ID as a input
upi_ID = input("Enter your UPI ID =")

# upi://pay?pa=UPI_ID&pn=NAME&AM=Amount&cu=CURRENCY&tn=MESSAGE

# Defining the payment URL basd on the UPI ID and the payment app

phonepe_url = f"upi://pay?pa={upi_ID}&pn=Recipient%20Name&mc=1234"
paytm_url = f"upi://pay?pa={upi_ID}&pn=Recipient%20Name&mc=1234"
google_pay_url = f"upi://pay?pa={upi_ID}&pn=Recipient%20Name&mc=1234"

# Create QR Codes for each payment app
phonepe_qr = qrcode.make(phonepe_url)
paytm_qr = qrcode.make(paytm_url)
google_pay_qr = qrcode.make(google_pay_url)

# Save the QR Code to image file
phonepe_qr.save("phonepr_qr.png")
paytm_qr.save("paytm_qr.png")
google_pay_qr.save("google_pay_qr.png")
