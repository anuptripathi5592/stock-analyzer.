def add_indicators(data):
    data['MA50'] = data['Close'].rolling(50).mean()

    # MACD
    data['EMA12'] = data['Close'].ewm(span=12).mean()
    data['EMA26'] = data['Close'].ewm(span=26).mean()
    data['MACD'] = data['EMA12'] - data['EMA26']

    # Bollinger Bands
    data['MA20'] = data['Close'].rolling(20).mean()
    data['Upper'] = data['MA20'] + (data['Close'].rolling(20).std() * 2)
    data['Lower'] = data['MA20'] - (data['Close'].rolling(20).std() * 2)

    return data
