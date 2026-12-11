import statistics
def rt():
    a = [8.5, 4.0, 9.0, 5.5, 8.0, 3.5, 7.5, 9.5, 4.5, 8.0]
    for i in range(a):
    print('среднее время сна:', statistics.mean(a))
    print('медианное время сна:', statistics.median(a))
rt()
