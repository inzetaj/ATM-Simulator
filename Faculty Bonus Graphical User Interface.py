import tkinter as tk
from tkinter import messagebox

#Window
window = tk.Tk()
window.title("Faculty Bonus Calculator")
window.geometry("1000x450")
window.configure(bg="red")



#Label/Entry Window
faculty_name_label = tk.Label(window, text="Faculty Name", bg="red", font=("Courier", 13, "bold")).pack(pady=10)
name_entry = tk.Entry(window, font=("Courier", 10, "bold"))
name_entry.pack()

years_of_service_label = tk.Label(window, text="Years of Service", bg="red", font=("Courier", 13, "bold")).pack(pady=10)
years_entry = tk.Entry(window, font=("Courier", 10, "bold"))
years_entry.pack()

permance_rating_label = tk.Label(window, text="Performance Rating (1-3)", bg="red", font=("Courier", 13, "bold")).pack(pady=10)
rating_entry = tk.Entry(window, font=("Courier", 10, "bold"))
rating_entry.pack(pady=10)

result_label = tk.Label(window, text="Bonus: ", bg="red", font=("Courier", 13, "bold"))
result_label.pack(pady=5)

future_bonus_label = tk.Label(window, text=" ", bg="red", font=("Courier", 13, "bold"))
future_bonus_label.pack(pady=5)

#Calcukate Bonus function
def calculate_bonus():
    while True:
        try:
            name = name_entry.get()
            years = int(years_entry.get())
            rating = int(rating_entry.get())

            # Nested if-else logic
            if years >= 10:
                if rating == 3:
                    bonus = 5000
                elif rating == 2:
                    bonus = 3000
                else:
                    bonus = 1000
            else:
                if rating == 3:
                    bonus = 2000
                elif rating == 2:
                    bonus = 1000
                else:
                    bonus = 500

            result_label.config(text=f"{name}, your bonus is ${bonus}")

            #Tells you what you can improve to get a better bonus
            if years >= 10:
                if rating == 3:
                    future_bonus = "You have reached the maximum bonus. Keep your current rating to have this same bonus again."
                elif rating == 2:
                    future_bonus = "If you improve your rating by 1 your next bonus will be $5000."
                else:
                    future_bonus = "If you improve your rating by 1 your next bonus will be $3000."


            
            else:
                if rating == 3:
                    future_bonus = "If you stay for 10 years and keep your current rating your next bonus will be $5000."
                elif rating == 2:
                    future_bonus = "If you stay for 10 years and improve your rating by 1 your next bonus will be $3000."
                else:
                    future_bonus = "If you stay for 10 years and improve your rating by 1 your next bonus will be $2500."

            future_bonus_label.config(text=future_bonus)
            break

        except ValueError:
            messagebox.showerror("Error", "Enter valid numbers")
            break

#Calculate Button

tk.Button(window, text="Calculate Bonus", bg="black", fg="red", font=("Courier", 12, "bold"), command=calculate_bonus).pack()

window.mainloop()

