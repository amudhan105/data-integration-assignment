import requests
import matplotlib.pyplot as plt

def get_scores():
  try:
    url = "https://jsonplaceholder.typicode.com/users"
    res = requests.get(url, timeout=5)

    students = [
      {"name": "Amudhan", "score": 88},
      {"name": "keerthana", "score": 92},
      {"name": "Atharva", "score": 76},
      {"name": "Guarav Kumar", "score": 84},
      {"name": "Mehlam Shakir", "score": 95},
    ]
    return students
  except Exception as e:
    print(f"API failed: {e}")
    return []
  
students = get_scores()
names = [s["name"] for s in students]
scores = [s["score"] for s in students]

average = sum(scores) / len(scores) if scores else 0
print(f"Average Score: {average:.2f}")

plt.figure(figsize=(10,6))
plt.bar(names, scores, color='skyblue')
plt.axhline(average, color='red', linestyle='--', label=f'Average: {average:.2f}')
plt.xlabel("\nStudents")
plt.ylabel("Test Scores")
plt.title("Students Test Scores vs Average")
plt.legend()
plt.tight_layout()
plt.savefig("scores_chart.png")
plt.show()