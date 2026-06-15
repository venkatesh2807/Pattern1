from flask import Flask, render_template, request
import time

app = Flask(__name__)

def pattern_search(txt, pat):

    n = len(txt)
    m = len(pat)

    for i in range(n - m + 1):

        if txt[i:i+m] == pat:
            return i

    return -1


@app.route("/", methods=["GET", "POST"])
def home():

    result = ""
    execution_time = ""

    if request.method == "POST":

        txt = request.form["text"]
        pat = request.form["pattern"]

        start = time.perf_counter_ns()

        index = pattern_search(txt, pat)

        end = time.perf_counter_ns()

        if index != -1:
            result = f"Pattern found at index {index}"
        else:
            result = "Pattern not found"

        execution_time = f"{end - start} nanoseconds"

    return render_template(
        "index.html",
        result=result,
        execution_time=execution_time
    )


if __name__ == "__main__":
    app.run(debug=True)