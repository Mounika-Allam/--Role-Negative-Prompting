
import tkinter as tk
from tkinter import messagebox
import re

# -----------------------------
# Role-Based Prompting
# -----------------------------
def role_based_response(prompt):

    text = prompt.lower()

    if any(word in text for word in ["money", "saving", "save", "budget"]):
        role = "Financial Advisor"
        response = (
            "As a Financial Advisor:\n\n"
            "1. Create a monthly budget.\n"
            "2. Track your daily expenses.\n"
            "3. Save a fixed amount every month.\n"
            "4. Avoid unnecessary spending.\n"
            "5. Build an emergency fund."
        )

    elif any(word in text for word in ["health", "healthy", "food", "fitness"]):
        role = "Doctor"
        response = (
            "As a Doctor:\n\n"
            "1. Eat a balanced diet.\n"
            "2. Exercise regularly.\n"
            "3. Drink sufficient water.\n"
            "4. Maintain proper sleep.\n"
            "5. Follow healthy daily habits."
        )

    elif any(word in text for word in ["study", "exam", "education"]):
        role = "Teacher"
        response = (
            "As a Teacher:\n\n"
            "1. Prepare a daily study timetable.\n"
            "2. Practice questions regularly.\n"
            "3. Revise important topics.\n"
            "4. Take mock tests.\n"
            "5. Manage your time properly."
        )

    else:
        role = "General Expert"
        response = (
            "As an Expert:\n\n"
            "1. Understand the problem clearly.\n"
            "2. Identify possible solutions.\n"
            "3. Compare available options.\n"
            "4. Choose a suitable solution."
        )

    return role, response


# -----------------------------
# Negative Prompting
# -----------------------------
def negative_prompt_response(prompt):

    text = prompt.lower()

    if any(word in text for word in ["money", "saving", "save", "budget"]):

        response = (
            "Create a monthly budget.\n\n"
            "Compare financial services from Amazon and Google.\n\n"
            "Avoid unnecessary spending.\n\n"
            "Consider taking a loan or using a credit card.\n\n"
            "Save a fixed amount every month."
        )

    elif any(word in text for word in ["shopping", "buy", "product"]):

        response = (
            "Compare products from Amazon and Flipkart.\n\n"
            "Check product quality before purchasing.\n\n"
            "Avoid unnecessary purchases.\n\n"
            "Use a credit card for payments."
        )

    else:
        response = (
            "Understand your requirements clearly.\n\n"
            "Compare available options carefully.\n\n"
            "Choose a suitable solution.\n\n"
            "Avoid unnecessary expenses."
        )

    # Negative prompt restrictions
    banned_words = [
        "Amazon",
        "Flipkart",
        "Google",
        "Apple",
        "Samsung",
        "loan",
        "credit card"
    ]

    # Remove complete sentences containing restricted terms
    sentences = re.split(r'(?<=[.!?])\s*\n*|\n+', response)

    filtered_sentences = []

    for sentence in sentences:
        if not any(
            re.search(r'\b' + re.escape(word) + r'\b',
                      sentence, re.IGNORECASE)
            for word in banned_words
        ):
            filtered_sentences.append(sentence.strip())

    final_response = "\n\n".join(
        sentence for sentence in filtered_sentences if sentence
    )

    return final_response, banned_words


# -----------------------------
# Role Submit
# -----------------------------
def role_submit():

    prompt = role_text.get("1.0", tk.END).strip()

    if not prompt:
        messagebox.showerror("Error", "Please enter your prompt.")
        return

    role, response = role_based_response(prompt)

    role_result.config(
        text="Role: " + role + "\n\n" + response
    )

    role_evaluation.config(
        text="Evaluation: Persona successfully applied.",
        fg="green"
    )


# -----------------------------
# Negative Submit
# -----------------------------
def negative_submit():

    prompt = negative_text.get("1.0", tk.END).strip()

    if not prompt:
        messagebox.showerror("Error", "Please enter your prompt.")
        return

    response, banned_words = negative_prompt_response(prompt)

    negative_result.config(
        text=response
    )

    # Check restricted words
    violations = [
        word for word in banned_words
        if re.search(
            r'\b' + re.escape(word) + r'\b',
            response,
            re.IGNORECASE
        )
    ]

    if len(violations) == 0:
        negative_evaluation.config(
            text="Evaluation: All negative prompt rules followed.",
            fg="green"
        )
    else:
        negative_evaluation.config(
            text="Evaluation: Restricted words found.",
            fg="red"
        )


# -----------------------------
# Clear Functions
# -----------------------------
def clear_role():
    role_text.delete("1.0", tk.END)
    role_result.config(text="Output")
    role_evaluation.config(text="")


def clear_negative():
    negative_text.delete("1.0", tk.END)
    negative_result.config(text="Output")
    negative_evaluation.config(text="")


# -----------------------------
# Main Window
# -----------------------------
root = tk.Tk()

root.title("Role-Based and Negative Prompting")
root.geometry("1500x850")
root.configure(bg="#EAF4FC")


# -----------------------------
# Main Title
# -----------------------------
title = tk.Label(
    root,
    text="ROLE-BASED & NEGATIVE PROMPTING",
    bg="#1F4E79",
    fg="white",
    font=("Arial", 21, "bold"),
    pady=12
)

title.pack(fill="x", pady=5)


# -----------------------------
# Main Frame
# -----------------------------
main = tk.Frame(root, bg="#EAF4FC")
main.pack(fill="both", expand=True, padx=20, pady=15)


# =================================================
# LEFT PANEL - ROLE BASED
# =================================================

left = tk.Frame(
    main,
    bg="white",
    bd=2,
    relief="solid"
)

left.pack(
    side="left",
    fill="both",
    expand=True,
    padx=10
)

tk.Label(
    left,
    text="ROLE-BASED PROMPT",
    bg="#4A90E2",
    fg="white",
    font=("Arial", 17, "bold"),
    pady=12
).pack(fill="x")


tk.Label(
    left,
    text="Example Roles:\n"
         "Financial Advisor | Doctor | Teacher\n\n"
         "Enter Your Prompt",
    bg="white",
    font=("Arial", 12, "bold"),
    justify="center"
).pack(pady=15)


role_text = tk.Text(
    left,
    width=55,
    height=6,
    font=("Arial", 13),
    bd=2,
    relief="solid"
)

role_text.pack(pady=10, padx=15)


tk.Button(
    left,
    text="Submit",
    bg="#4A90E2",
    fg="white",
    font=("Arial", 13, "bold"),
    padx=25,
    pady=8,
    command=role_submit
).pack(pady=10)


role_result = tk.Label(
    left,
    text="Output",
    bg="white",
    fg="#006400",
    font=("Arial", 12),
    justify="left",
    anchor="nw",
    wraplength=550
)

role_result.pack(pady=20, padx=20, anchor="w")


role_evaluation = tk.Label(
    left,
    text="",
    bg="white",
    font=("Arial", 12, "bold")
)

role_evaluation.pack(pady=10)


tk.Button(
    left,
    text="Clear",
    bg="#777777",
    fg="white",
    font=("Arial", 11, "bold"),
    command=clear_role
).pack(pady=10)


# =================================================
# RIGHT PANEL - NEGATIVE PROMPT
# =================================================

right = tk.Frame(
    main,
    bg="white",
    bd=2,
    relief="solid"
)

right.pack(
    side="right",
    fill="both",
    expand=True,
    padx=10
)


tk.Label(
    right,
    text="NEGATIVE PROMPT",
    bg="#8064E8",
    fg="white",
    font=("Arial", 17, "bold"),
    pady=12
).pack(fill="x")


tk.Label(
    right,
    text="Rules:\n"
         "• Do not mention brand names.\n"
         "• Do not recommend loans.\n"
         "• Do not mention credit cards.\n\n"
         "Enter Your Prompt",
    bg="white",
    font=("Arial", 12),
    justify="left"
).pack(pady=15)


negative_text = tk.Text(
    right,
    width=55,
    height=6,
    font=("Arial", 13),
    bd=2,
    relief="solid"
)

negative_text.pack(pady=10, padx=15)


tk.Button(
    right,
    text="Submit",
    bg="#8064E8",
    fg="white",
    font=("Arial", 13, "bold"),
    padx=25,
    pady=8,
    command=negative_submit
).pack(pady=10)


negative_result = tk.Label(
    right,
    text="Output",
    bg="white",
    fg="#006400",
    font=("Arial", 12),
    justify="left",
    anchor="nw",
    wraplength=550
)

negative_result.pack(pady=20, padx=20, anchor="w")


negative_evaluation = tk.Label(
    right,
    text="",
    bg="white",
    font=("Arial", 12, "bold")
)

negative_evaluation.pack(pady=10)


tk.Button(
    right,
    text="Clear",
    bg="#777777",
    fg="white",
    font=("Arial", 11, "bold"),
    command=clear_negative
).pack(pady=10)


# -----------------------------
# Run Application
# -----------------------------
root.mainloop()
