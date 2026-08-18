def create_logger(prefix):
    def log(message):
        print(f"[{prefix}] - {message}")

    return log


info_logger = create_logger("INFO")
error_logger = create_logger("ERROR")

info_logger("Програма успішно запустилася")
info_logger("Підключення до бази даних встановлено")
error_logger("Не вдалося завантажити конфігураційний файл")