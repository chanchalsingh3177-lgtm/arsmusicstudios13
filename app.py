from flask import Flask, render_template, request, redirect, session
import google.generativeai as genai
import urllib.parse
import os

app = Flask(__name__)
app.secret_key = "arsmusic_secret"

# Gemini API
genai.configure(api_key=os.environ.get("GEMINIAPIKEY"))

model = genai.GenerativeModel("gemini-1.5-flash")

PASSWORD = "gungun"

@app.route("/", methods=["GET","POST"])
def login():
    if request.method == "POST":
        password = request.form["password"]
        if password == PASSWORD:
            session["logged_in"] = True
            return redirect("/arsmusic14")
    return render_template("login.html")

@app.route("/arsmusic14", methods=["GET","POST"])
def music():
    if not session.get("logged_in"):
        return redirect("/")
    if request.method == "POST":
        incident = request.form["incident"]
        prompt = f"""
        Convert this incident into a Hindi emotional song
        with verse and chorus.

        Incident:
        {incident}
        """
        response = model.generate_content(prompt)
        lyrics = response.text
        encoded = urllib.parse.quote(lyrics)
        suno_link = f"https://suno.ai/create?prompt={encoded}"
        return redirect(suno_link)
    return render_template("arsmusic_page.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)