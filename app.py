from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/api/companies/<int:company_id>/alerts/low-stock')
def low_stock_alerts(company_id):
    return jsonify({
        "alerts": [],
        "total_alerts": 0
    })
