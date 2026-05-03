from flask import Flask, jsonify, request, send_file
from flask_cors import CORS
import pandas as pd
from fpdf import FPDF

app = Flask(__name__)
CORS(app)

# load dataset
df = pd.read_csv("backend/data.csv")

# convert date column
df["order_date"] = pd.to_datetime(df["order_date"])


# ---------------- KPI API ----------------
@app.route("/api/kpis")
def get_kpis():

    total_sales = df["total_price"].sum()
    total_orders = df["order_id"].nunique()
    avg_order_value = total_sales / total_orders

    return jsonify({
    "total_sales": float(total_sales),
    "total_orders": int(total_orders),
    "avg_order_value": float(avg_order_value)
})


# ---------------- Sales by Month ----------------
@app.route("/api/sales_by_month")
def sales_by_month():

    df["month"] = df["order_date"].dt.to_period("M").astype(str)

    result = df.groupby("month")["total_price"].sum().reset_index()

    return jsonify(result.astype({
    "total_price": float
}).to_dict(orient="records"))


# ---------------- Top Products ----------------
@app.route("/api/top_products")
def top_products():

    result = df.groupby("product_name")["total_price"].sum().sort_values(ascending=False).head(5)

    result = result.reset_index()

    return jsonify(result.astype({
    "total_price": float
}).to_dict(orient="records"))


# ---------------- Generate Report ----------------
@app.route("/api/generate_report")
def generate_report():

    start_date = request.args.get("start_date")
    end_date = request.args.get("end_date")

    filtered = df[
        (df["order_date"] >= start_date) &
        (df["order_date"] <= end_date)
    ]

    total_sales = filtered["total_price"].sum()

    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Arial", size=12)

    pdf.cell(200,10,txt="Ecommerce Sales Report", ln=True)

    pdf.cell(200,10,txt=f"From {start_date} to {end_date}", ln=True)

    pdf.cell(200,10,txt=f"Total Sales: {total_sales}", ln=True)

    file_path = "backend/report.pdf"

    pdf.output(file_path)

    return send_file(file_path, as_attachment=True)


# run server
if __name__ == "__main__":
    app.run(debug=True)

@app.route("/api/generate_csv")

def generate_csv():

    start_date = request.args.get("start_date")

    end_date = request.args.get("end_date")


    filtered = df[
        (df["order_date"] >= start_date) &
        (df["order_date"] <= end_date)
    ]


    file_path = "backend/report.csv"

    filtered.to_csv(file_path, index=False)


    return send_file(file_path, as_attachment=True)