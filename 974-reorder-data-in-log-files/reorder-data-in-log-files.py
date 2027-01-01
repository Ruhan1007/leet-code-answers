class Solution:
    def reorderLogFiles(self, logs: list[str]) -> list[str]:
        letter_logs = []
        digit_logs = []

        for log in logs:
            identifier, content = log.split(" ", 1)
            if content[0].isalpha():
                letter_logs.append((content, identifier, log))
            else:
                digit_logs.append(log)

        letter_logs.sort(key=lambda x: (x[0], x[1]))
        return [log for _, _, log in letter_logs] + digit_logs