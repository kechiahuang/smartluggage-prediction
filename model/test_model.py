from model import predict_luggage

prediction = predict_luggage(
    country="日本",
    season="冬天",
    days=7,
    size=28,
    shopping_level="少量購物",
    weight_limit=23
)

print(prediction["departure_mean"])
print(prediction["return_mean"])
