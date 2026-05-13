from flask import Flask, render_template, request
from cryptography.fernet import Fernet

app = Flask(__name__)

# Permanent secret key
key = b'Q1J5cHRvU2hpZWxkU2VjdXJlS2V5MTIzNDU2Nzg5MDE='

cipher = Fernet(key)

@app.route("/", methods=["GET", "POST"])
def home():

    encrypted_text = ""
    decrypted_text = ""

    if request.method == "POST":

        # Encrypt section
        if "encrypt_text" in request.form:

            text = request.form["encrypt_text"]

            encrypted_text = cipher.encrypt(
                text.encode()
            ).decode()

        # Decrypt section
        if "decrypt_text" in request.form:

            encrypted_input = request.form["decrypt_text"]

            try:
                decrypted_text = cipher.decrypt(
                    encrypted_input.encode()
                ).decode()

            except:
                decrypted_text = "Invalid encrypted text or wrong key"

    return render_template(
        "index.html",
        encrypted=encrypted_text,
        decrypted=decrypted_text
    )

if __name__ == "__main__":
    app.run(debug=True)