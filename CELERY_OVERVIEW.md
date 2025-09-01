# CELERY for Tasks

Here are the general steps to use Celery within a Django project.

### 1\. Installation and Dependencies

First, install Celery and a message broker. Redis is a popular and recommended choice for the broker. The `[redis]` part in the command installs the necessary Python client for Redis.

`pip install celery[redis]`

You also need a running Redis server. You can install it locally or run it via Docker.

### 2\. Configure Celery in Django

Create a `celery.py` file inside your Django project's main directory, next to `settings.py`. This file will serve as the entry point for your Celery application.

In your `myproject/celery.py` file, add the following code:

```python
import os
from celery import Celery

# Set the default Django settings module for the 'celery' program.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')

app = Celery('myproject')

# Using a string here means the worker doesn't have to serialize
# the configuration object to child processes.
# - namespace='CELERY' means all celery-related configuration keys
#   should have a `CELERY_` prefix.
app.config_from_object('django.conf:settings', namespace='CELERY')

# Load task modules from all registered Django apps.
app.autodiscover_tasks()
```

Then, in your project's `__init__.py` file (the same directory), add the following to ensure Celery is loaded when Django starts:

```python
from .celery import app as celery_app

__all__ = ('celery_app',)
```

Finally, configure the broker URL in your `settings.py` file. This tells Celery where to find your message broker.

```python
# settings.py

CELERY_BROKER_URL = 'redis://localhost:6379/0'
CELERY_RESULT_BACKEND = 'redis://localhost:6379/0'
CELERY_ACCEPT_CONTENT = ['application/json']
CELERY_TASK_SERIALIZER = 'json'
CELERY_RESULT_SERIALIZER = 'json'
CELERY_TIMEZONE = 'UTC'
```

-----

### 3\. Create Celery Tasks

Tasks are the functions that will be executed by Celery workers. It's a best practice to create a `tasks.py` file within each of your Django apps.

In `myapp/tasks.py`, define your tasks using the `@shared_task` decorator. This decorator allows the task to be used by any Celery app instance without needing to import a specific one.

```python
# myapp/tasks.py

from celery import shared_task

@shared_task
def my_long_running_task(arg1, arg2):
    # Your time-consuming logic here
    print(f"Executing task with args: {arg1}, {arg2}")
    return arg1 + arg2
```

-----

### 4\. Call the Task

To run your task asynchronously, you call the function with the **`.delay()`** method from your Django code (e.g., in a view, signal, or management command).

```python
# myapp/views.py

from .tasks import my_long_running_task

def my_view(request):
    # The task is sent to the message broker, and the view can
    # return a response immediately.
    task_result = my_long_running_task.delay(10, 20)
    
    # You can get the task ID for later use
    return JsonResponse({'task_id': task_result.id})
```

-----

### 5\. Run the Celery Worker

Open a new terminal and navigate to your project's root directory (the one with `manage.py`). Start the Celery worker to listen for and execute tasks.

`celery -A myproject worker --loglevel=info`

This command tells Celery to look for tasks in your `myproject` and start a worker with informational logging.

-----

### Optional: Celery Beat for Periodic Tasks

If you need to schedule tasks to run at regular intervals, you can use **Celery Beat**. You'll also need to install the `django-celery-beat` package.

1.  **Install the package:** `pip install django-celery-beat`

2.  **Add to `INSTALLED_APPS`** in `settings.py`:

    ```python
    INSTALLED_APPS = [
        # ... other apps
        'django_celery_beat',
    ]
    ```

3.  **Run migrations:** `python manage.py migrate`

4.  **Define periodic schedules** in `settings.py` or within the Django Admin if you set up the database scheduler.

5.  **Start the Celery Beat scheduler** in a separate terminal:

    `celery -A myproject beat --loglevel=info`
