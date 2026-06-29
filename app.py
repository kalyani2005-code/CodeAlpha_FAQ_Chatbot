from flask import Flask, render_template_string, request
from difflib import get_close_matches
import json

app = Flask(__name__)

with open("faq.json", "r") as file:
    faqs = json.load(file)

html = """
<!DOCTYPE html>
<html>
<head>
<title>FAQ Chatbot</title>
<style>
body{
font-family:Arial;
background:#f4f4f4;
text-align:center;
padding:30px;
}
.container{
background:white;
width:60%;
margin:auto;
padding:20px;
border-radius:10px;
box-shadow:0 0 10px gray;
}
input{
width:80%;
padding:10px;
}
button{
padding:10px 20px;
background:green;
color:white;
border:none;
cursor:pointer;
}
.answer{
margin-top:20px;
font-size:18px;
color:blue;
}
</style>
</head>
<body>

<div class="container">

<h2>🤖 FAQ Chatbot</h2>

<form method="POST">
<input type="text" name="question" placeholder="Ask your question..." required>
<br><br>
<button type="submit">Ask</button>
</form>

{% if question %}
<h3>Your Question:</h3>
<p>{{question}}</p>
{% endif %}

{% if answer %}
<div class="answer">
<b>Answer:</b>
<p>{{answer}}</p>
</div>
{% endif %}

</div>

</body>
</html>
"""

@app.route("/", methods=["GET","POST"])
def home():

    answer=""
    question=""

    if request.method=="POST":

        question=request.form["question"]

        questions=list(faqs.keys())

        match=get_close_matches(question,questions,n=1,cutoff=0.4)

        if match:
            answer=faqs[match[0]]
        else:
            answer="Sorry! I couldn't find an answer."

    return render_template_string(html,answer=answer,question=question)

if __name__=="__main__":
    app.run(debug=True)