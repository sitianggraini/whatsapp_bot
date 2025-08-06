from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

@app.route("/whatsapp", methods=['POST'])
def whatsapp():
    incoming_msg = request.values.get('Body', '').lower()
    response = MessagingResponse()
    msg = response.message()

    if "hitung" in incoming_msg:
        msg.body("Masukkan nilai transaksi (Rp):")
    elif incoming_msg.isdigit():
        nilai = int(incoming_msg)
        pajak = 0.05 * max(0, nilai - 60000000)
        msg.body(f"Pajak BPHTB Anda sekitar: Rp{int(pajak):,}")
    else:
        msg.body("Ketik 'hitung' untuk mulai kalkulasi BPHTB.")

    return str(response)

if __name__ == "__main__":
    app.run(debug=True)
