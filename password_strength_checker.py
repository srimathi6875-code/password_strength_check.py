import re


def check_password_strength(password):
  score = 0
  feedback = []

  # 1. Check length
  if len(password) >= 12:
    score += 2
  elif len(password) >= 8:
    score += 1
  else:
    feedback.append("Make the password at least 8 characters long (12+ recommended).")

  # 2. Check for uppercase letters
  if re.search(r"[A-Z]", password):
    score += 1
  else:
    feedback.append("Add at least one uppercase letter (A-Z).")

  # 3. Check for lowercase letters
  if re.search(r"[a-z]", password):
    score += 1
  else:
    feedback.append("Add at least one lowercase letter (a-z).")

  # 4. Check for numbers
  if re.search(r"\d", password):
    score += 1
  else:
    feedback.append("Include at least one number (0-9).")

  # 5. Check for special characters
  if re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=\[\]\\\/~`]", password):
    score += 1
  else:
    feedback.append("Include at least one special character (e.g., @, #, $, %, &).")

  # Classify password strength
  if score <= 2:
    strength = "Weak"
  elif score <= 4:
    strength = "Moderate"
  else:
    strength = "Strong"

  return strength, feedback


if __name__ == "__main__":
  user_password = input("Enter a password to evaluate: ")
  strength, suggestions = check_password_strength(user_password)

  print(f"\nPassword Strength: {strength}")

  if suggestions:
    print("Suggestions to improve security:")
    for tip in suggestions:
      print(f"- {tip}")
  else:
    print("Great job! Your password meets all security criteria.")
