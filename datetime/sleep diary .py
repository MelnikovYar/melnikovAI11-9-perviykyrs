import datetime as dt
import statistics as stats
rec = []
while True:
    print('===SLEEP DIARY===')
    print('1. добавить запись')
    print('2. посмотреть историю')
    print('3. общая статистика')
    print('4. статистика за 7 дней')
    print('0. выход')
    choice = input('выберите действие: ')
    if choice == '1':
        date = input('дата (день.месяц.год): ')
        sleep = input('время отхода ко сну')
        wake = input('время когда вы проснулись (часы.минуты): ')
        sleep_dt = dt.strptime(date + " " + sleep, "%d.%m.%Y.%H:%M")
        wake_dt = dt.strptime(date + " " + wake, "%d.%m.%Y.%H:%M")
        if wake_dt <= sleep_dt:
            wake_dt = wake_dt + dt.timedelta(days=1)
        minutes = int((wake_dt - sleep_dt).ts() // 60)




    if choice == '0':
        break