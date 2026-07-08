from apscheduler.schedulers.blocking import BlockingScheduler


scheduler = BlockingScheduler()


def start():

    print("Scheduler Started")

    scheduler.start()