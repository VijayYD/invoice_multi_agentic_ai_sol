from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger
import pytz
from config import settings
from orchestrator import Orchestrator

sched = BlockingScheduler(timezone=pytz.timezone(settings.tz))

@sched.scheduled_job(CronTrigger(hour=int(settings.invoice_time_hhmm[:2]),
                                 minute=int(settings.invoice_time_hhmm[2:]),
                                 jitter=60))
def daily_job():
    orch = Orchestrator()
    result = orch.run_once()
    print("Run result:", result)

if __name__ == "__main__":
    print("Scheduler started in", settings.tz)
    sched.start()
