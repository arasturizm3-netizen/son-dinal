from flask import Flask, request, jsonify
import requests
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

API_URL = "https://api-coreprod-cluster6.obus.com.tr/api/web/getjourneyticketlist"
AUTHORIZATION_HEADER = "Basic MTIzNDU2MHg2NTUwR21STG5QYXJ5bnVt"
DATA_SESSION_ID = "oeXB5DnKVCV3WxskwiQEvCBUXh9gN4WAIwEXBxTjo1c="
DATA_DEVICE_ID = "YDt/oPgfxwvtbrl8XqaTUyJslo7ki+8i1BszFMVsg8Y="

@app.route('/')
def index():
    return 'GPT-Aras Proxy is running.'

@app.route('/getSalesAndRefunds', methods=['POST'])
def get_sales_and_refunds():
    data = request.get_json()
    start = data.get('startDate')
    end = data.get('endDate')

    payload = {
        "startDate": start,
        "endDate": end,
        "branchId": 37,
        "partnerId": 2006,
        "userId": 330
    }

    headers = {
        "Authorization": AUTHORIZATION_HEADER,
        "Data-Session-Id": DATA_SESSION_ID,
        "Data-Device-Id": DATA_DEVICE_ID,
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(API_URL, json=payload, headers=headers)
        api_data = response.json()
        return jsonify(api_data)
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    app.run()
