from flask import Flask, render_template, request, send_file
from openpyxl import Workbook
from io import BytesIO

app = Flask(__name__)

def generate_alphabet_series(limit):
    series = []
    for i in range(limit):
        s = ""
        n = i
        while True:
            s = chr(65 + (n % 26)) + s
            n = n // 26 - 1
            if n < 0:
                break
        series.append(s)
    return series

def generate_data(data):
    mode = data["mode"]
    start = data.get("start", "")
    count = int(data["count"])

    result = []

    if mode == "number":
        start = int(start)
        for i in range(start, start + count):
            result.append(str(i))

    elif mode == "alpha_only":
        series = generate_alphabet_series(count)
        result.extend(series)

    elif mode == "alpha_ref":
        ref = start
        series = generate_alphabet_series(count)
        for s in series:
            result.append(f"{s}-{ref}")

    return result

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        data = request.form.to_dict()
        values = generate_data(data)

        wb = Workbook()
        ws = wb.active
        ws.title = "Generated Data"

        for row, value in enumerate(values, start=1):
            ws.cell(row=row, column=1, value=value)

        file_stream = BytesIO()
        wb.save(file_stream)
        file_stream.seek(0)

        return send_file(
            file_stream,
            as_attachment=True,
            download_name="output.xlsx",
            mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
