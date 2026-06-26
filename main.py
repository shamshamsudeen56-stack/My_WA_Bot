from flask import Flask, request

app = Flask(__name__)

@app.route("/webhook", methods=["GET", "POST"])
def webhook():
    if request.method == "GET":
        # Facebook വാലിഡേഷൻ
        verify_token = request.args.get("hub.verify_token")
        if verify_token == "MY_VERIFY_TOKEN":
            return request.args.get("hub.challenge")
        return "Invalid token"
    
    elif request.method == "POST":
        # ഇവിടെയാണ് മെസേജുകൾ വരുന്നത്
        return "Message received", 200

if __name__ == "__main__":
    app.run(port=5000)
