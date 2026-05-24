def recommend_crop(df):
    n = df["n"].mean()
    p = df["p"].mean()
    k = df["k"].mean()

    if n > 50 and p > 40:
        return "Rice 🌾"
    elif k > 40:
        return "Maize 🌽"
    else:
        return "Groundnut 🌿"