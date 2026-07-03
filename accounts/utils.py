from io import BytesIO
from reportlab.pdfgen import canvas
import smtplib
from email.message import EmailMessage

SENDER_EMAIL = "er.himanimehta125@gmail.com"
APP_PASSWORD = "eugqfkuuyqjpvzzw"   # Yahan apna Gmail App Password likho


def generate_statement_pdf(account, transactions):
    buffer = BytesIO()
    p = canvas.Canvas(buffer)

    y = 800

    p.drawString(50, y, "BANK ACCOUNT STATEMENT")
    y -= 30

    p.drawString(50, y, f"Name: {account.user.username}")
    y -= 20

    p.drawString(50, y, f"Account No: {account.account_number}")
    y -= 20

    p.drawString(50, y, f"Balance: ₹{account.balance}")
    y -= 40

    p.drawString(50, y, "Transactions")
    y -= 20

    for tx in transactions:
        line = (
            f"{tx.date.strftime('%d-%m-%Y')} | "
            f"{tx.transaction_type} | ₹{tx.amount}"
        )

        p.drawString(50, y, line)
        y -= 20

        if y < 50:
            p.showPage()
            y = 800

    p.save()
    pdf = buffer.getvalue()
    buffer.close()

    return pdf


def send_statement_email(account):
    transactions = account.transactions.all().order_by('-date')

    pdf = generate_statement_pdf(
        account,
        transactions
    )

    msg = EmailMessage()

    msg["Subject"] = "Your Bank Statement"
    msg["From"] = SENDER_EMAIL
    msg["To"] = account.user.email

    msg.set_content(
        "Please find your bank statement attached."
    )

    filename = f"statement_{account.account_number}.pdf"

    msg.add_attachment(
        pdf,
        maintype='application',
        subtype='pdf',
        filename=filename
    )

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(SENDER_EMAIL, APP_PASSWORD)

    server.send_message(msg)
    server.quit()