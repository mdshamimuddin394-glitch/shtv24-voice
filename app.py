from flask import Flask, request, Response
from twilio.twiml.voice_response import VoiceResponse, Gather

app = Flask(__name__)

NEWS = {
    "1": "Bangladesh News. Dhaka te ajke notun unnoyon prokolpo udbodhon hoyeche. Desher orthoniti egiye jacche. SHTV24 sathe thakun.",
    "2": "Sylhet News. Sylhet e ajke brishti hote pare. Fenchuganj e notun rasta nirman cholche. Sylhet er cha bagan e porjotok bereche.",
    "3": "Weather Update. Ajke Sylhet e tapmatra 28 degree. Halka brishti hote pare. Dhaka te roddro thakbe."
}

@app.route("/voice", methods=["GET", "POST"])
def voice():
    response = VoiceResponse()
    gather = Gather(num_digits=1, action="/handle-key", method="POST", timeout=10)
    gather.say("Welcome to SHTV24 Voice. Ami AI Anchor Sara. Bangladesh News er jonno 1 chapin. Sylhet News er jonno 2 chapin. Weather er jonno 3 chapin.", voice="Polly.Aditi", language="bn-IN")
    response.append(gather)
    response.redirect("/voice")
    return Response(str(response), mimetype="text/xml")

@app.route("/handle-key", methods=["POST"])
def handle_key():
    digit = request.values.get("Digits", "")
    response = VoiceResponse()
    if digit in NEWS:
        response.say(NEWS[digit], voice="Polly.Aditi", language="bn-IN")
        response.say("Dhonnobad. SHTV24 sathe thakar jonno.", voice="Polly.Aditi", language="bn-IN")
    else:
        response.say("Dukkhito, bujhte parini. Abar chesta korun.", voice="Polly.Aditi", language="bn-IN")
        response.redirect("/voice")
    response.hangup()
    return Response(str(response), mimetype="text/xml")

@app.route("/", methods=["GET"])
def home():
    return "SHTV24 Voice is Running!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
@app.route("/")
def home():
    return open("index.html").read( from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return open("index.html").read()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000))