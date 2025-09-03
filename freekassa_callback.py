from flask import Flask, request
import hashlib
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

# ⚠️ ВСТАВЬ СВОИ ДАННЫЕ
FK_SHOP_ID = "65384"                 # ID магазина
FK_SECRET_2 = "-Ga(NkC@[zJ&wkL"        # Секретное слово №2 (для callback уведомлений)

@app.route("/", methods=["GET"])
def root():
    return "OK", 200

@app.route("/freekassa_callback", methods=["POST", "GET"])
def freekassa_callback():
    data = request.form.to_dict() if request.method == "POST" else request.args.to_dict()
    app.logger.info("Callback payload: %s", data)

    order_id = data.get("MERCHANT_ORDER_ID") or data.get("o")
    amount   = data.get("AMOUNT") or data.get("oa")
    sign     = data.get("SIGN") or data.get("s")

    if not (order_id and amount and sign):
        app.logger.error("❌ Нет нужных полей! Получено: %s", data)
        return "bad request", 400

    # Проверка подписи по Secret Word №2
    check_str = f"{FK_SHOP_ID}:{amount}:{FK_SECRET_2}:{order_id}"
    check_sign = hashlib.md5(check_str.encode("utf-8")).hexdigest()

    if sign != check_sign:
        app.logger.error("❌ Подпись не совпала! Ожидалось: %s, пришло: %s", check_sign, sign)
        return "wrong sign", 403

    app.logger.info("✅ Оплата подтверждена! order_id=%s amount=%s", order_id, amount)
    return "YES", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
