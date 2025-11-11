import csv

def record_feedback(question, answer, references, rating, comments):
    with open("feedback.csv", "a", newline='', encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([question, answer, references, rating, comments])

if __name__ == "__main__":
    # Demo
    q = "What is IPC Section 378?"
    a = "IPC Section 378 defines theft and prescribes punishment."
    refs = "IPC Section 378"
    rating = input("Rate this answer (1-5): ")
    comments = input("Any comments for improvement? ")
    record_feedback(q, a, refs, rating, comments)
