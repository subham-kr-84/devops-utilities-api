import psutil


def get_system_metrics():
  """
  This API gets the system metrics(CPU, Disk, Memory, System status) based on CPU Threshold (configurable).
  """
  
  current_cpu_usage = psutil.cpu_percent(interval=1)
  current_disk_usage = psutil.disk_usage('/').percent
  current_memory_usage = psutil.virtual_memory().percent

  cpu_threshold = 20
  status = "High CPU" if current_cpu_usage > cpu_threshold else "Healthy"

  return {
  "cpu_percentage":current_cpu_usage,
  "memory_percentage":current_memory_usage,
  "disk_percentage":current_disk_usage,
  "cpu_threshold":cpu_threshold,
  "system_status":status
  }
