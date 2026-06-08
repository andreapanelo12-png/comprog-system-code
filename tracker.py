class DailyStudySleepTracker:
    def __init__(self):
        self.history = []
        self.day = 1

        self.reminders = [
            "Take a 5–10 minute break every 50 minutes of studying.",
            "Drink enough water while studying.",
            "Do light stretching to relax your body.",
            "Practice deep breathing to reduce stress.",
            "Take a short walk to refresh your mind.",
            "Avoid distractions like social media while studying.",
            "Sleep early so your brain can recover."
        ]

    def record_day(self):
        print("\n" + "="*40)
        print(f"DAY {self.day} STUDY & SLEEP TRACKER")

        study = float(input("Enter study hours: "))
        sleep = float(input("Enter sleep hours: "))

        status = self.compute_balance(study, sleep)

        self.history.append((self.day, study, sleep, status))

        print("\nRESULT:", status)
        self.show_reminder()
        self.activity_during_rest()

        self.day += 1

    def compute_balance(self, study, sleep):
        study_ok = 6 <= study <= 8
        sleep_ok = 7 <= sleep <= 9

        if study_ok and sleep_ok:
            return "Balanced"
        elif study_ok:
            return "Sleep Unbalanced"
        elif sleep_ok:
            return "Study Unbalanced"
        else:
            return "Both Unbalanced"

    def show_reminder(self):
        reminder = self.reminders[(self.day - 1) % len(self.reminders)]
        print("\nREMINDER:")
        print(reminder)

    def activity_during_rest(self):
        print("\nDuring your break you can:")
        print("• Stretch")
        print("• Drink water")
        print("• Breathing exercises")
        print("• Take a short power nap")
        print("• Relax your mind")

    def show_history(self):
        if not self.history:
            print("\nNo records yet.")
            return

        print("\n" + "="*40)
        print("STUDY & SLEEP HISTORY")
        print("="*40)

        for day, study, sleep, status in self.history:
            print(f"Day {day}: Study = {study}h | Sleep = {sleep}h | Status = {status}")

        print("="*40)

    def show_average(self):
        if not self.history:
            print("\nNo data to compute averages.")
            return

        total_study = sum(record[1] for record in self.history)
        total_sleep = sum(record[2] for record in self.history)

        avg_study = total_study / len(self.history)
        avg_sleep = total_sleep / len(self.history)

        print("\n" + "="*40)
        print("AVERAGE REPORT")
        print("="*40)
        print(f"Average Study Hours: {avg_study:.2f}")
        print(f"Average Sleep Hours: {avg_sleep:.2f}")
        print("="*40)

    def menu(self):
        while True:
            print("\n" + "="*40)
            print("DAILY STUDY & SLEEP TRACKER")
            print("="*40)
            print("1. Record today's study & sleep")
            print("2. View history")
            print("3. View average hours")
            print("4. Exit")

            choice = input("Choose an option: ")

            if choice == "1":
                self.record_day()
            elif choice == "2":
                self.show_history()
            elif choice == "3":
                self.show_average()
            elif choice == "4":
                print("\nThank you for using the tracker. Happy studying!")
                break
            else:
                print("Invalid choice. Try again.")