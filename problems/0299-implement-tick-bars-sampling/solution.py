def tick_bars(ticks: list, bar_size: int) -> list:
    if not ticks or bar_size <= 0:
        return []

    bars = []
    n = len(ticks)

    for i in range(0, n - bar_size + 1, bar_size):
        chunk = ticks[i : i + bar_size]
        prices = [t[1] for t in chunk]
        qtys = [t[2] for t in chunk]

        bars.append({
            'timestamp': chunk[-1][0],
            'open': round(float(prices[0]), 2),
            'high': round(float(max(prices)), 2),
            'low': round(float(min(prices)), 2),
            'close': round(float(prices[-1]), 2),
            'volume': round(float(sum(qtys)), 2),
        })
    
    return bars