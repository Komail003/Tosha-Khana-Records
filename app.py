from flask import Flask, render_template, request
import pandas as pd
import plotly.express as px
import plotly.io as pio

app = Flask(__name__)

# Load your dataset (adjust the path)
DATA_PATH = "./Refined_TK_data ver 2.csv"

@app.route("/", methods=["GET", "POST"])
def index():
    # Read data
    df = pd.read_csv(DATA_PATH)

    # Dropdown options
    columns = df.columns.tolist()

    selected_column = request.form.get("column") or columns[0]

    # Create bar chart
    fig = px.histogram(df, x=selected_column, title=f"Distribution of {selected_column}")
    chart_html = pio.to_html(fig, full_html=False)

    return render_template(
        "index.html",
        chart_html=chart_html,
        columns=columns,
        selected_column=selected_column
    )

if __name__ == "__main__":
    app.run(debug=True)
