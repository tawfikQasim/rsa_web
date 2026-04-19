from flask import Flask, render_template, request
import math

app = Flask(__name__)
#install environment "py -m venv .venv"
#run the environment 
#.\.venv\Scripts\Activate.ps1
# --------- 1) Check prime (simple way) ----------
def is_prime(n):
    # prime numbers are >= 2
    if n < 2:
        return False

    # check if n can be divided by any number from 2 to sqrt(n)
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


# --------- 2) Find d (modular inverse) in a beginner way ----------
# We want d such that: (e * d) % phi == 1
# This brute-force loop is easy to understand.
def find_d(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d
    return None  # means not found


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if request.method == "POST":
        try:
            # --------- Read user input from the form ----------
            p = int(request.form.get("p", "0"))
            q = int(request.form.get("q", "0"))
            message = request.form.get("msg", "")

            # --------- Check p and q rules ----------
            if not is_prime(p) or not is_prime(q):
                raise ValueError("Please enter TWO prime numbers for p and q.")
            if p == q:
                raise ValueError("p and q must be different prime numbers.")

            # --------- RSA Step 1: calculate n ----------
            n = p * q

            # --------- RSA Step 2: calculate phi ----------
            phi = (p - 1) * (q - 1)

            # --------- RSA Step 3: choose e ----------
            # e must be coprime with phi (gcd(e, phi) = 1)
            e = 3
            while math.gcd(e, phi) != 1:
                e += 2  # try next odd number

            # --------- RSA Step 4: calculate d ----------
            d = find_d(e, phi)
            if d is None:
                raise ValueError("Could not find d. Try different primes.")

            # --------- Important note for this simple text demo ----------
            # Each character becomes a number using ord(ch).
            # RSA needs ord(ch) < n for every character.
            for ch in message:
                # print(ord(ch))
                if ord(ch) >= n:
                    raise ValueError(
                        f"n = {n} is too small for your message characters. "
                        f"Use bigger primes so n > 255."
                    )
                
            # --------- Encrypt ----------
            # Encryption formula: C = (M^e) % n
            cipher = []
            for ch in message:
                M = ord(ch)             # char -> number
                C = pow(M, e, n)        # (M^e) mod n
                cipher.append(C)
            # --------- Decrypt ----------
            # Decryption formula: M = (C^d) % n
            decrypted = ""
            for C in cipher:
                M = pow(C, d, n)        # (C^d) mod n
                decrypted += chr(M)     # number -> char

            # --------- Send results to HTML ----------
            result = {
                "p": p, "q": q,
                "n": n, "phi": phi,
                "e": e, "d": d,
                "cipher": cipher,
                "recovered": decrypted
            }

        except Exception as ex:
            error = str(ex)

    return render_template("index.html", result=result, error=error)




if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
