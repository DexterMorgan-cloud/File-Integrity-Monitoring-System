from watchdog.events import FileSystemEventHandler

from hashing import calculate_hash

from baseline import get_baseline_hash

from logger import log_alert


class MyHandler(FileSystemEventHandler):

    def on_modified(self, event):
        if event.is_directory:

         return

        file_hash = calculate_hash(event.src_path)

        baseline_hash = get_baseline_hash(event.src_path)

        if file_hash != baseline_hash:

            log_alert(
                "File Modified",
                event.src_path,
                "MEDIUM"
            )

    def on_deleted(self, event):
        if event.is_directory:

           return

        log_alert(
          "File Deleted",
          event.src_path,
         "HIGH"
            )

    def on_created(self, event):
        if event.is_directory:

          return

        log_alert(
            "File Created",
            event.src_path,
            "LOW"
        )