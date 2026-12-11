import statistics
def rt():
    a = []
    for i in range(14):
        time = float(input(f'Время за день {i + i}; '))
        a.append(time)
    print('среднее время дороги:', statistics.mean(a))
    print('медианное время дороги:', statistics.median(a))
rt()