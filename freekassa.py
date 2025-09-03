import hashlib

FK_SHOP_ID = "65384"           # ID магазина
FK_SECRET_1 = "A[L{@1UO0FvKN=g"   # Секретное слово №1

def create_payment_link(order_id: int, amount: float) -> str:
    amount_str = f"{amount:.2f}"
    sign_str = f"{FK_SHOP_ID}:{amount_str}:{FK_SECRET_1}:{order_id}"
    sign = hashlib.md5(sign_str.encode("utf-8")).hexdigest()

    url = (
        f"https://pay.freekassa.ru/?"
        f"m={FK_SHOP_ID}&oa={amount_str}&o={order_id}&s={sign}"
    )
    return url
